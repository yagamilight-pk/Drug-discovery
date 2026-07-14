"""
Hardware Constraints — Centralized resource boundary enforcement.

Frozen dataclass encoding our Intel Core i5 8th Gen (4 physical cores,
UHD 620 iGPU, 16 GB RAM) execution envelope. Every simulation module
reads limits from here — never from magic constants scattered in code.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class HardwareConstraints:
    """Immutable hardware resource boundaries for local execution."""

    # GROMACS Energy Minimization
    GROMACS_MPI_RANKS: int = 1
    GROMACS_NT: int = 4
    GROMACS_MAX_ATOMS: int = 50_000
    GROMACS_IMPLICIT_SOLVENT: bool = True

    # AutoDock Vina Docking
    VINA_CPU: int = 4
    VINA_MAX_FLEX_RESIDUES: int = 4
    VINA_MAX_ROTATABLE_BONDS: int = 25
    VINA_MAX_GRID_SIZE: float = 25.0  # Angstroms per axis

    # System Memory
    RAM_LIMIT_GB: int = 16
    WSL_AUTO_RECLAIM: str = "dropcache"

    def vina_cpu_args(self) -> list[str]:
        """Return Vina CPU argument tokens."""
        return ["--cpu", str(self.VINA_CPU)]

    def gromacs_thread_args(self) -> list[str]:
        """Return GROMACS thread-pinning argument tokens."""
        return ["-nt", str(self.GROMACS_NT), "-ntomp", str(self.GROMACS_NT)]


# Singleton instance used across the pipeline
CONSTRAINTS = HardwareConstraints()
