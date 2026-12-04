"""Check the local package manifest and reproduce the arithmetic certificate."""

from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys


def verify(folder):
    lines = (folder / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines()
    for entry in lines:
        expected, name = entry.split("  ", 1)
        actual = sha256((folder / name).read_bytes()).hexdigest()
        if expected != actual:
            raise SystemExit(f"Checksum mismatch: {name}")
    recorded = json.loads((folder / "computational-certificates.json").read_text("utf-8"))
    computed = json.loads(subprocess.check_output([sys.executable, str(folder / "audit.py")]))
    if recorded != computed:
        raise SystemExit("Arithmetic certificate differs from the reproduced output.")
    print(f"Verified {len(lines)} checksums and the reproduced arithmetic certificate.")


if __name__ == "__main__":
    verify(Path(__file__).resolve().parent)
