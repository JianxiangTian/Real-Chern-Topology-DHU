"""Run the archived verification scripts without altering the deposited inputs."""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
BUNDLE = ROOT / "Verification_R1_v3.zip"
EXPECTED = "7bf59f6040888dc0e2e2a75585f39fb38911ace7327d9bc4fffd28080a6e154b"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", nargs="?", default="quick",
                        choices=["quick", "sweep", "parity", "cell", "all"])
    parser.add_argument("--size", type=int, choices=[64, 128, 256, 512, 768])
    parser.add_argument("--row", type=int, help="Zero-based data row, excluding header")
    args = parser.parse_args()
    if (args.mode in ("cell", "parity", "all")) != (args.size is not None):
        parser.error("Supply --size only for cell, parity or all; it is required in those modes.")
    if (args.mode == "cell") != (args.row is not None):
        parser.error("Only cell requires --row.")
    if not __debug__ or sys.flags.optimize:
        parser.error("Assertions must be enabled. Remove -O and PYTHONOPTIMIZE.")
    if sha256(BUNDLE.read_bytes()).hexdigest() != EXPECTED:
        raise SystemExit("ZIP checksum mismatch. Download the original verification archive.")
    with TemporaryDirectory() as td:
        folder = Path(td)
        with ZipFile(BUNDLE) as z:
            z.extractall(folder)
        for line in (folder / "SHA256.txt").read_text().splitlines():
            digest, name = line.split("  ")
            if sha256((folder / name).read_bytes()).hexdigest() != digest:
                raise SystemExit("Checksum mismatch: " + name)
        for name in ("kernel.py", "check.py", "sweep_indices.py"):
            if (ROOT / "source" / name).read_text() != (folder / name).read_text():
                raise SystemExit("Source differs from archive: " + name)
        print("Archive, file checksums and source copies: PASS", flush=True)
        script = "sweep_indices.py" if args.mode == "sweep" else "check.py"
        cmd = [sys.executable, "-B", str(folder / script)]
        if args.size is not None:
            if args.mode == "cell":
                with (folder / f"certified{args.size}.csv").open() as f:
                    count = sum(1 for _ in f) - 1
                if not 0 <= args.row < count:
                    parser.error(f"--row must be between 0 and {count-1}")
            cmd += [str(args.size), str(args.row) if args.mode == "cell" else args.mode]
        subprocess.run(cmd, cwd=folder, check=True)
    print(f"{args.mode}: PASS")


if __name__ == "__main__":
    main()
