"""
Prompt Adapter — Context compression and quota-aware model failover.

Intercepts active system state on model switch at 80% token threshold,
applies sliding-window context trimming to compress historical summaries
while preserving system prompts and latest trial results. Implements
AbstractLLMProvider token estimation interface.
"""

import logging
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)


# ── Token Estimation Constants ──────────────────────────────────────

_MODEL_CHARS_PER_TOKEN: Dict[str, float] = {
    "gemini": 4.0,
    "claude": 3.5,
    "gpt": 4.0,
    "ollama": 4.0,
}


class PromptAdapter:
    """Context-aware prompt compressor with sliding-window trimming."""

    def __init__(self, model_family: str = "gemini"):
        self.model_family = model_family.lower()

    def estimate_tokens(self, text: str) -> int:
        """Estimate token count for the given text based on model family."""
        chars_per_token = _MODEL_CHARS_PER_TOKEN.get(self.model_family, 4.0)
        return max(1, int(len(text) / chars_per_token))

    def estimate_messages_tokens(self, messages: List[Dict[str, str]]) -> int:
        """Estimate total tokens across a list of messages."""
        total = 0
        for msg in messages:
            content = msg.get("content", "")
            total += self.estimate_tokens(content)
            # Add overhead for role/structure tokens
            total += 4
        return total

    def should_compress(self, messages: List[Dict[str, str]], max_tokens: int) -> bool:
        """Return True if the messages exceed 80% of the token budget."""
        current = self.estimate_messages_tokens(messages)
        threshold = int(max_tokens * 0.8)
        return current > threshold

    def compress_context(
        self,
        messages: List[Dict[str, str]],
        max_tokens: int,
    ) -> List[Dict[str, str]]:
        """Apply sliding-window context trimming to fit within token budget.

        Preservation hierarchy (highest priority first):
        1. System prompts (role=system) — always retained
        2. Latest N messages (tail of conversation) — always retained
        3. Historical messages — aggressively summarized or dropped

        Args:
            messages: List of message dicts with 'role' and 'content'.
            max_tokens: Maximum allowed token count.

        Returns:
            Compressed list of messages fitting within budget.
        """
        if not messages:
            return messages

        if not self.should_compress(messages, max_tokens):
            return messages

        # Partition messages
        system_msgs = [m for m in messages if m.get("role") == "system"]
        non_system = [m for m in messages if m.get("role") != "system"]

        if not non_system:
            return system_msgs

        # Reserve tokens for system prompts
        system_tokens = self.estimate_messages_tokens(system_msgs)
        remaining_budget = max_tokens - system_tokens

        # Ensure at least the last 4 messages are preserved
        min_tail = min(4, len(non_system))
        tail_msgs = non_system[-min_tail:]
        tail_tokens = self.estimate_messages_tokens(tail_msgs)

        if tail_tokens >= remaining_budget:
            # Even the tail exceeds budget — truncate tail messages
            compressed_tail = self._truncate_messages(tail_msgs, remaining_budget)
            return system_msgs + compressed_tail

        # Fill remaining budget from middle messages (most recent first)
        middle_budget = remaining_budget - tail_tokens
        middle_msgs = non_system[:-min_tail]
        selected_middle: List[Dict[str, str]] = []
        middle_used = 0

        for msg in reversed(middle_msgs):
            msg_tokens = self.estimate_tokens(msg.get("content", "")) + 4
            if middle_used + msg_tokens <= middle_budget:
                selected_middle.insert(0, msg)
                middle_used += msg_tokens
            else:
                # Inject a summary placeholder for dropped messages
                dropped_count = len(middle_msgs) - len(selected_middle)
                if dropped_count > 0:
                    summary = {
                        "role": "assistant",
                        "content": f"[Context compressed: {dropped_count} earlier messages summarized for token efficiency]",
                    }
                    selected_middle.insert(0, summary)
                break

        result = system_msgs + selected_middle + tail_msgs
        logger.info(
            "Context compressed: %d → %d messages (est. %d → %d tokens)",
            len(messages), len(result),
            self.estimate_messages_tokens(messages),
            self.estimate_messages_tokens(result),
        )
        return result

    def _truncate_messages(self, messages: List[Dict[str, str]], budget: int) -> List[Dict[str, str]]:
        """Truncate individual message content to fit within token budget."""
        result = []
        used = 0
        for msg in messages:
            content = msg.get("content", "")
            msg_tokens = self.estimate_tokens(content) + 4
            if used + msg_tokens <= budget:
                result.append(msg)
                used += msg_tokens
            else:
                # Truncate this message's content
                chars_remaining = int((budget - used - 4) * _MODEL_CHARS_PER_TOKEN.get(self.model_family, 4.0))
                if chars_remaining > 20:
                    truncated = {
                        "role": msg.get("role", "user"),
                        "content": content[:chars_remaining] + " [truncated]",
                    }
                    result.append(truncated)
                break
        return result

    def adapt_for_model(self, model_family: str) -> None:
        """Switch the token estimation model (on provider failover)."""
        self.model_family = model_family.lower()
        logger.info("PromptAdapter model switched to: %s", self.model_family)
