"""
Workspace Garbage Collector — Automated temp file purge on pipeline exit.

Registers atexit and signal handlers to clean up transient simulation
artifacts (GROMACS backups, Vina intermediates) on both clean exits
and crash termination. All deletions are logged to telemetry.
"""

import atexit
import glob
import logging
import os
import signal
import sys
from pathlib import Path
from typing import Callable, List, Optional

logger = logging.getLogger(__name__)

# File patterns to purge on pipeline exit
_GROMACS_TEMP_PATTERNS = [
    "mdout.mdp",
    "em.tpr",
    "em.log",
    "em.trr",
    "em.edr",
    "minim.mdp",
    "energy.xvg",
    "#*#",           # GROMACS backup files
    "*.trr",         # Trajectory files
]

_VINA_TEMP_PATTERNS = [
    "*.pdbqt",       # Vina intermediate structures
]

_ALL_PATTERNS = _GROMACS_TEMP_PATTERNS + _VINA_TEMP_PATTERNS


class WorkspaceGarbageCollector:
    """Purges transient simulation artifacts on pipeline shutdown."""

    def __init__(
        self,
        workspace_dir: str = ".",
        patterns: Optional[List[str]] = None,
        telemetry_callback: Optional[Callable[[List[str]], None]] = None,
    ):
        self._workspace = Path(workspace_dir).resolve()
        self._patterns = patterns or _ALL_PATTERNS
        self._telemetry_callback = telemetry_callback
        self._registered = False
        self._deleted_files: List[str] = []

    def register(self) -> None:
        """Register atexit and SIGTERM handlers for cleanup."""
        if self._registered:
            return

        atexit.register(self._cleanup)

        # Register signal handler for graceful termination
        if sys.platform != "win32":
            signal.signal(signal.SIGTERM, self._signal_handler)
        else:
            # On Windows, handle CTRL+C via SIGINT
            try:
                signal.signal(signal.SIGINT, self._signal_handler)
            except (OSError, ValueError):
                pass  # May fail in non-main thread

        self._registered = True
        logger.info("GarbageCollector registered for workspace: %s", self._workspace)

    def _signal_handler(self, signum: int, frame: object) -> None:
        """Handle termination signals."""
        logger.info("GarbageCollector received signal %d — running cleanup...", signum)
        self._cleanup()
        sys.exit(0)

    def _cleanup(self) -> None:
        """Execute the garbage collection sweep."""
        logger.info("GarbageCollector: scanning for transient simulation artifacts...")
        deleted: List[str] = []

        for pattern in self._patterns:
            # Search workspace directory for matching files
            matches = list(self._workspace.glob(f"**/{pattern}"))
            for filepath in matches:
                try:
                    if filepath.is_file():
                        size_bytes = filepath.stat().st_size
                        filepath.unlink()
                        deleted.append(str(filepath))
                        logger.debug("  Deleted: %s (%d bytes)", filepath.name, size_bytes)
                except (PermissionError, OSError) as e:
                    logger.warning("  Could not delete %s: %s", filepath, e)

        self._deleted_files.extend(deleted)

        if deleted:
            logger.info("GarbageCollector: purged %d transient files.", len(deleted))
            # Log to telemetry if callback is provided
            if self._telemetry_callback:
                try:
                    self._telemetry_callback(deleted)
                except Exception as e:
                    logger.warning("Telemetry callback failed: %s", e)
        else:
            logger.info("GarbageCollector: no transient files found.")

    def collect_now(self) -> List[str]:
        """Manually trigger garbage collection and return list of deleted files."""
        self._cleanup()
        return list(self._deleted_files)

    @property
    def deleted_files(self) -> List[str]:
        """Return list of all files deleted across all collection runs."""
        return list(self._deleted_files)
