"""Verify the frozen release and optionally compile each paper in isolation."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
PAPERS = ROOT / "papers"
LOG_FAILURE = re.compile(
    r"Overfull \\[hv]box|undefined (?:citations|references)|(?:Citation|Reference).*undefined",
    re.IGNORECASE,
)


def check_manifest():
    manifest = ROOT / "SHA256SUMS.txt"
    entries = manifest.read_text(encoding="utf-8").splitlines()
    for entry in entries:
        expected, name = entry.split("  ", 1)
        path = (ROOT / name).resolve()
        if not path.is_relative_to(ROOT):
            raise SystemExit(f"Invalid manifest path: {name}")
        if sha256(path.read_bytes()).hexdigest() != expected:
            raise SystemExit(f"SHA-256 mismatch: {name}")
    print(f"Verified {len(entries)} frozen SHA-256 entries.", flush=True)


def check_computations():
    paper1 = PAPERS / "paper1"
    recorded = json.loads((paper1 / "computational-certificates.json").read_text("utf-8"))
    computed = json.loads(subprocess.check_output([sys.executable, str(paper1 / "audit.py")]))
    if recorded != computed:
        raise SystemExit("Paper 1 arithmetic certificate differs from the recorded output.")
    print("Paper 1 arithmetic certificate reproduced.", flush=True)
    script = ROOT / "computation" / "scripts" / "audit_papers23.py"
    subprocess.run([sys.executable, str(script), "--check"], check=True)


def clean_builds():
    for number in range(1, 4):
        name = f"paper{number}"
        source = PAPERS / name
        with tempfile.TemporaryDirectory(prefix=f"a006318-{name}-") as temporary:
            workspace = Path(temporary)
            for file in sorted((*source.glob("*.tex"), source / "references.bib")):
                shutil.copyfile(file, workspace / file.name)
            subprocess.run(["tectonic", f"{name}.tex", "--keep-logs"], cwd=workspace, check=True)
            log = (workspace / f"{name}.log").read_text(encoding="utf-8", errors="replace")
            issues = LOG_FAILURE.findall(log)
            if issues:
                raise SystemExit(f"{name} has unresolved TeX warnings: {issues}")
            if not (workspace / f"{name}.pdf").is_file():
                raise SystemExit(f"Clean build for {name} produced no PDF.")
            print(f"{name}: isolated build and TeX log verified.", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="also run isolated Tectonic builds")
    parser.add_argument("--checks-before-freeze", action="store_true",
                        help="skip checksums while preparing a new freeze")
    args = parser.parse_args()
    if not args.checks_before_freeze:
        check_manifest()
    check_computations()
    if args.build:
        clean_builds()


if __name__ == "__main__":
    main()
