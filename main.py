#!/usr/bin/env python3
"""One-line, deterministic codebase roast for make.fun."""
from pathlib import Path


def roast(root: Path = Path(".")) -> str:
    files = [p for p in root.rglob("*") if p.is_file() and ".git" not in p.parts]
    python_files = [p for p in files if p.suffix == ".py"]
    if len(files) > 12:
        return "Your codebase has more files than features, but somehow still fewer tests than excuses."
    if len(python_files) >= 3:
        return "Your codebase has enough Python files to migrate, but not enough tests to land safely."
    return "Your codebase is small, fast, and one TODO away from becoming legacy software."


if __name__ == "__main__":
    print(roast())
