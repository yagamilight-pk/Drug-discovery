#!/usr/bin/env python3
"""
Setup — Verify environment and install dependencies.

Usage:
    python scripts/setup.py
"""

import importlib
import shutil
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def check_python():
    v = sys.version_info
    print(f"Python: {v.major}.{v.minor}.{v.micro}", end="  ")
    if v >= (3, 11):
        print("[OK]")
    elif v >= (3, 9):
        print("[WARN] (3.11+ recommended)")
    else:
        print("[ERROR] (3.9+ required)")
        return False
    return True


def check_package(name, import_name=None):
    import_name = import_name or name
    try:
        mod = importlib.import_module(import_name)
        version = getattr(mod, "__version__", "?")
        print(f"  {name}: {version} [OK]")
        return True
    except ImportError:
        print(f"  {name}: not installed [WARN]")
        return False


def check_command(name, cmd):
    path = shutil.which(cmd)
    if path:
        print(f"  {name}: {path} [OK]")
        return True
    else:
        print(f"  {name}: not found [WARN] (optional)")
        return False


def main():
    print("=" * 50)
    print("MDR Drug Discovery - Environment Check")
    print("=" * 50)

    check_python()

    print("\nPython packages:")
    check_package("requests")
    check_package("python-dotenv", "dotenv")
    check_package("biopython", "Bio")
    check_package("python-docx", "docx")
    check_package("pytest")

    print("\nOptional packages:")
    check_package("rdkit", "rdkit")

    print("\nExternal tools (optional):")
    check_command("AutoDock Vina", "vina")
    check_command("GROMACS", "gmx")
    check_command("Git", "git")

    print("\nDirectories:")
    for d in ["data", "mdr_results", "research-vault"]:
        p = PROJECT_ROOT / d
        p.mkdir(parents=True, exist_ok=True)
        print(f"  {d}/: [OK]")

    env_local = PROJECT_ROOT / ".env.local"
    env_example = PROJECT_ROOT / ".env.example"
    if env_local.exists():
        print(f"\n.env.local: [OK] exists")
    elif env_example.exists():
        print(f"\n.env.local: [WARN] missing - copy from .env.example")
    else:
        print(f"\n.env.local: [ERROR] missing")

    print("\n" + "=" * 50)
    print("Setup complete! Run: python scripts/run_pipeline.py")
    print("=" * 50)


if __name__ == "__main__":
    main()
