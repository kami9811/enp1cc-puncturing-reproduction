"""Replay the finite checks and compare their output with the archived transcript."""
from difflib import unified_diff
from hashlib import sha256
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
CHECKS = (
    "small_lengths.py",
    "profiles.py",
    "check-switch.py",
    "coset_ranks.py",
    "ranks.py",
    "fiber17.py",
    "allc17.py",
)


def main():
    if sys.version_info < (3, 10) or not __debug__:
        raise SystemExit("Use Python 3.10 or later with assertions enabled.")
    for entry in (ROOT / "SHA256SUMS").read_text().splitlines():
        expected, name = entry.split("  ", 1)
        if sha256((ROOT / name).read_bytes()).hexdigest() != expected:
            raise SystemExit(f"Checksum mismatch: {name}")
    parts = []
    for name in CHECKS:
        completed = subprocess.run([sys.executable, "-I", "-B", str(ROOT / "checks" / name)],
                                   check=True, stdout=subprocess.PIPE, text=True)
        parts.extend([f"=== {name} ===\n", completed.stdout])
    actual = "".join(parts)
    expected = (ROOT / "expected.log").read_text()
    if actual != expected:
        sys.stderr.writelines(unified_diff(expected.splitlines(True), actual.splitlines(True),
                                           fromfile="expected.log", tofile="current run"))
        raise SystemExit(1)
    sys.stdout.write(actual)


if __name__ == "__main__":
    main()
