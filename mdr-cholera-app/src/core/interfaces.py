"""
Abstract Interfaces — Dependency Injection contracts.

All agents and orchestrators program against these ABCs. Concrete
implementations (DuckDB, HTTP clients, LLM providers) are injected
at construction time, making upstream tool swaps a config change.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional


class AbstractStorageBackend(ABC):
    """Contract for pipeline run persistence (SQLite, Postgres, etc.)."""

    @abstractmethod
    def initialize(self) -> None:
        """Create tables / schemas if not present."""

    @abstractmethod
    def create_run(self, run_id: str, disease: str, target: str, num_peptides: int) -> None:
        """Register a new pipeline execution run."""

    @abstractmethod
    def save_step(self, run_id: str, step_name: str, data: Any) -> None:
        """Persist a single step's result payload."""

    @abstractmethod
    def complete_run(self, run_id: str, results_path: str, meta: Optional[Dict] = None) -> None:
        """Mark a run as successfully completed."""

    @abstractmethod
    def fail_run(self, run_id: str, error: str) -> None:
        """Mark a run as failed with error detail."""


class AbstractTelemetryDB(ABC):
    """Contract for analytical DuckDB telemetry lake (single-writer)."""

    @abstractmethod
    def write(self, table: str, rows: List[Dict[str, Any]]) -> None:
        """Enqueue rows for insertion into the named table."""

    @abstractmethod
    def read_query(self, sql: str, params: Optional[tuple] = None) -> List[Any]:
        """Execute a read-only SQL query and return results."""

    @abstractmethod
    def shutdown(self) -> None:
        """Flush pending writes and close all connections."""


class AbstractNetworkClient(ABC):
    """Contract for resilient HTTP API clients."""

    @abstractmethod
    def get(self, url: str, params: Optional[Dict] = None, timeout: int = 30) -> Dict[str, Any]:
        """Perform a GET request with retry/circuit-breaker semantics."""

    @abstractmethod
    def post(self, url: str, payload: Any, headers: Optional[Dict] = None, timeout: int = 30) -> Dict[str, Any]:
        """Perform a POST request with retry/circuit-breaker semantics."""


class AbstractLLMProvider(ABC):
    """Contract for LLM generation with quota-aware model failover."""

    @abstractmethod
    def generate(self, prompt: str, max_tokens: int = 1024) -> str:
        """Send a prompt and return generated text."""

    @abstractmethod
    def estimate_tokens(self, text: str) -> int:
        """Estimate token count for the given text."""

    @abstractmethod
    def compress_context(self, messages: List[Dict], max_tokens: int) -> List[Dict]:
        """Apply sliding-window context trimming to fit within token budget."""
