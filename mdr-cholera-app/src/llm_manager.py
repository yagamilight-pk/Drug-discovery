"""
LLM Manager — Multi-model orchestration with automatic fallback.

Manages quota tracking, model selection, and failover across:
  1. Gemini 1.5 Flash (primary — free tier)
  2. Claude 3.5 Haiku (secondary — free tier)
  3. ChatGPT 3.5 (tertiary — free tier)
  4. Local LLMs via Ollama (offline fallback)

Quota is tracked per-session in memory and optionally persisted.
"""

import json
import logging
import os
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional

from src.core.prompt_adapter import PromptAdapter

logger = logging.getLogger(__name__)


@dataclass
class ModelConfig:
    """Configuration for a single LLM model."""

    name: str
    provider: str
    api_key_env: str  # environment variable name
    endpoint: str
    max_tokens_per_minute: int
    max_requests_per_minute: int
    context_window: int
    priority: int  # lower = preferred
    is_local: bool = False
    tokens_used: int = field(default=0, repr=False)
    requests_made: int = field(default=0, repr=False)

    @property
    def quota_fraction(self) -> float:
        if self.max_tokens_per_minute == 0:
            return 0.0
        return self.tokens_used / self.max_tokens_per_minute

    @property
    def available(self) -> bool:
        if self.is_local:
            return True  # local models are always "available"
        key = os.getenv(self.api_key_env, "")
        return bool(key)


# ---------------------------------------------------------------------------
# Default model catalogue
# ---------------------------------------------------------------------------

DEFAULT_MODELS: List[ModelConfig] = [
    ModelConfig(
        name="gemini-1.5-flash",
        provider="google",
        api_key_env="GEMINI_API_KEY",
        endpoint="https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent",
        max_tokens_per_minute=400_000,
        max_requests_per_minute=60,
        context_window=1_000_000,
        priority=1,
    ),
    ModelConfig(
        name="claude-3.5-haiku",
        provider="anthropic",
        api_key_env="CLAUDE_API_KEY",
        endpoint="https://api.anthropic.com/v1/messages",
        max_tokens_per_minute=10_000,
        max_requests_per_minute=5,
        context_window=200_000,
        priority=2,
    ),
    ModelConfig(
        name="gpt-3.5-turbo",
        provider="openai",
        api_key_env="OPENAI_API_KEY",
        endpoint="https://api.openai.com/v1/chat/completions",
        max_tokens_per_minute=5_000,
        max_requests_per_minute=3,
        context_window=4_096,
        priority=3,
    ),
    ModelConfig(
        name="llama2-70b",
        provider="ollama",
        api_key_env="",
        endpoint="http://localhost:11434/api/generate",
        max_tokens_per_minute=0,  # unlimited local
        max_requests_per_minute=0,
        context_window=4_096,
        priority=4,
        is_local=True,
    ),
]

QUOTA_THRESHOLD = 0.80  # switch model at 80% usage


class LLMManager:
    """Manages model selection, quota tracking, and request routing."""

    def __init__(
        self,
        models: Optional[List[ModelConfig]] = None,
        quota_threshold: float = QUOTA_THRESHOLD,
        log_path: Optional[Path] = None,
    ):
        self.models = sorted(models or DEFAULT_MODELS, key=lambda m: m.priority)
        self.quota_threshold = quota_threshold
        self._current: Optional[ModelConfig] = None
        self._request_log: List[Dict[str, Any]] = []
        self._log_path = log_path
        self._prompt_adapter = PromptAdapter(model_family="gemini")

    # -- Model selection ---------------------------------------------------

    def select_model(self) -> ModelConfig:
        """Pick the highest-priority model that is under quota and available."""
        for model in self.models:
            if not model.available and not model.is_local:
                continue
            if model.quota_fraction < self.quota_threshold:
                if self._current != model:
                    logger.info(
                        "LLM selected: %s (quota %.0f%%)",
                        model.name,
                        model.quota_fraction * 100,
                    )
                self._current = model
                return model

        # All over quota — fall back to first local model
        for model in self.models:
            if model.is_local:
                logger.warning("All cloud LLMs over quota — falling back to %s", model.name)
                self._current = model
                return model

        # Absolute last resort — use first model regardless
        self._current = self.models[0]
        logger.error("No suitable model found — defaulting to %s", self._current.name)
        return self._current

    @property
    def current_model(self) -> Optional[ModelConfig]:
        return self._current

    # -- Request handling --------------------------------------------------

    def generate(self, prompt: str, max_tokens: int = 1024) -> str:
        """Send a prompt to the selected LLM and return the response text.

        Currently returns a mock response — plug in real API calls as
        API keys become available.
        """
        previous_model = self._current
        model = self.select_model()

        # On model switch, update adapter and compress context
        if previous_model and previous_model != model:
            self._prompt_adapter.adapt_for_model(model.provider)
            logger.info(
                "Model failover %s → %s — applying context compression",
                previous_model.name, model.name,
            )

        # Compress prompt if approaching context window limit
        prompt_tokens = self._prompt_adapter.estimate_tokens(prompt)
        if prompt_tokens > int(model.context_window * 0.8):
            # Wrap prompt in message format for compression
            messages = [{"role": "user", "content": prompt}]
            compressed = self._prompt_adapter.compress_context(messages, model.context_window)
            prompt = compressed[0].get("content", prompt) if compressed else prompt
            logger.info("Prompt compressed: %d → %d estimated tokens", prompt_tokens, self._prompt_adapter.estimate_tokens(prompt))

        entry = {
            "timestamp": time.time(),
            "model": model.name,
            "prompt_chars": len(prompt),
            "max_tokens": max_tokens,
        }

        # --- Mock response (replace with real API calls) ---
        response_text = (
            f"[{model.name} mock response] Received {len(prompt)} chars. "
            f"This is a placeholder — configure {model.api_key_env} for real responses."
        )

        # Track usage
        estimated_tokens = len(prompt.split()) + max_tokens
        model.tokens_used += estimated_tokens
        model.requests_made += 1
        entry["response_chars"] = len(response_text)
        entry["estimated_tokens"] = estimated_tokens
        self._request_log.append(entry)

        return response_text

    # -- Status & reporting ------------------------------------------------

    def status(self) -> Dict[str, Any]:
        """Return current quota status for all models."""
        return {
            "models": [
                {
                    "name": m.name,
                    "provider": m.provider,
                    "available": m.available or m.is_local,
                    "quota_pct": round(m.quota_fraction * 100, 1),
                    "tokens_used": m.tokens_used,
                    "requests_made": m.requests_made,
                }
                for m in self.models
            ],
            "current_model": self._current.name if self._current else None,
            "total_requests": len(self._request_log),
        }

    def save_log(self, path: Optional[Path] = None) -> None:
        """Persist request log to JSON."""
        path = path or self._log_path
        if path is None:
            return
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w") as f:
            json.dump(self._request_log, f, indent=2)
        logger.info("LLM request log saved → %s (%d entries)", path, len(self._request_log))
