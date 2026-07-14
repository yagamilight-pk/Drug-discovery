"""
Circuit Breaker — SRE-grade fault isolation for remote API calls.

Implements the three-state circuit breaker pattern (CLOSED → OPEN → HALF_OPEN)
with configurable failure threshold, recovery timeout, and exponential backoff.
Decorates all remote API calls to prevent cascade failures from upstream outages.
"""

import functools
import logging
import threading
import time
from enum import Enum
from typing import Any, Callable, Optional

logger = logging.getLogger(__name__)


class CircuitState(Enum):
    CLOSED = "CLOSED"
    OPEN = "OPEN"
    HALF_OPEN = "HALF_OPEN"


class CircuitBreakerError(Exception):
    """Raised when a call is rejected by an open circuit breaker."""
    pass


class CircuitBreaker:
    """Thread-safe circuit breaker with exponential backoff recovery."""

    def __init__(
        self,
        name: str = "default",
        failure_threshold: int = 5,
        recovery_timeout: float = 60.0,
        backoff_factor: float = 2.0,
        max_backoff: float = 300.0,
    ):
        self.name = name
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.backoff_factor = backoff_factor
        self.max_backoff = max_backoff

        self._state = CircuitState.CLOSED
        self._failure_count = 0
        self._last_failure_time: float = 0.0
        self._consecutive_successes: int = 0
        self._current_timeout = recovery_timeout
        self._lock = threading.Lock()

    @property
    def state(self) -> CircuitState:
        with self._lock:
            if self._state == CircuitState.OPEN:
                elapsed = time.time() - self._last_failure_time
                if elapsed >= self._current_timeout:
                    self._state = CircuitState.HALF_OPEN
                    logger.info(
                        "[CircuitBreaker:%s] Transitioning OPEN → HALF_OPEN (%.1fs elapsed)",
                        self.name, elapsed,
                    )
            return self._state

    def record_success(self) -> None:
        with self._lock:
            if self._state == CircuitState.HALF_OPEN:
                self._consecutive_successes += 1
                if self._consecutive_successes >= 2:
                    self._state = CircuitState.CLOSED
                    self._failure_count = 0
                    self._consecutive_successes = 0
                    self._current_timeout = self.recovery_timeout
                    logger.info("[CircuitBreaker:%s] HALF_OPEN → CLOSED (recovered)", self.name)
            else:
                self._failure_count = max(0, self._failure_count - 1)

    def record_failure(self) -> None:
        with self._lock:
            self._failure_count += 1
            self._last_failure_time = time.time()
            self._consecutive_successes = 0

            if self._state == CircuitState.HALF_OPEN:
                self._state = CircuitState.OPEN
                self._current_timeout = min(
                    self._current_timeout * self.backoff_factor, self.max_backoff
                )
                logger.warning(
                    "[CircuitBreaker:%s] HALF_OPEN → OPEN (probe failed, backoff %.1fs)",
                    self.name, self._current_timeout,
                )
            elif self._failure_count >= self.failure_threshold:
                self._state = CircuitState.OPEN
                logger.warning(
                    "[CircuitBreaker:%s] CLOSED → OPEN (%d failures hit threshold %d)",
                    self.name, self._failure_count, self.failure_threshold,
                )

    def call(self, func: Callable, *args: Any, **kwargs: Any) -> Any:
        """Execute func through the circuit breaker."""
        current = self.state
        if current == CircuitState.OPEN:
            raise CircuitBreakerError(
                f"Circuit '{self.name}' is OPEN — call rejected. "
                f"Recovery in {self._current_timeout - (time.time() - self._last_failure_time):.0f}s"
            )

        try:
            result = func(*args, **kwargs)
            self.record_success()
            return result
        except Exception as exc:
            self.record_failure()
            raise


# ── Decorator Factory ───────────────────────────────────────────────

# Registry of named circuit breakers
_BREAKERS: dict[str, CircuitBreaker] = {}
_BREAKERS_LOCK = threading.Lock()


def circuit_protected(
    name: str = "default",
    failure_threshold: int = 5,
    recovery_timeout: float = 60.0,
    backoff_factor: float = 2.0,
) -> Callable:
    """Decorator that wraps a function in a named circuit breaker."""

    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            with _BREAKERS_LOCK:
                if name not in _BREAKERS:
                    _BREAKERS[name] = CircuitBreaker(
                        name=name,
                        failure_threshold=failure_threshold,
                        recovery_timeout=recovery_timeout,
                        backoff_factor=backoff_factor,
                    )
                breaker = _BREAKERS[name]
            return breaker.call(func, *args, **kwargs)

        wrapper._circuit_breaker_name = name  # type: ignore
        return wrapper

    return decorator
