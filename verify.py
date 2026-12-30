"""Replay the published finite checks and compare their exact outputs."""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent / "checks"
NAMES = ("limits", "weights", "budgets", "steiner", "cones")


def main():
    for ext in ("py", "txt"):
        if {p.stem for p in HERE.glob(f"*.{ext}")} != set(NAMES):
            raise SystemExit(f"unexpected .{ext} inventory in {HERE}")
    for name in NAMES:
        expected = (HERE / f"{name}.txt").read_bytes()
        for flags in ("-B", "-BO"):
            result = subprocess.run(
                [sys.executable, "-I", flags, str(HERE / f"{name}.py")],
                stdout=subprocess.PIPE, check=True, timeout=90,
            )
            if result.stdout != expected:
                raise SystemExit(f"{name} {flags} output differs from the reference file")
        print(f"PASS {name} (-B and -BO)")


if __name__ == "__main__":
    main()
