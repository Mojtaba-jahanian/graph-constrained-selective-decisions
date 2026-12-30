"""Check the study archive without modifying it or downloading data."""
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

archive = Path(__file__).resolve().parent / "data" / "Anonymous_evidence.zip"
digest = "a2177431c8b7b4aa7212d7f4aad7447b5cda576f5bab2e8e434fdead605d31fb"
if hashlib.sha256(archive.read_bytes()).hexdigest() != digest:
    raise SystemExit("Archive differs from version 1.0.0")
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    with zipfile.ZipFile(archive) as z:
        z.extractall(root)
    lines = (root / "SHA256SUMS").read_text().splitlines()
    for line in lines:
        expected, name = line.split(maxsplit=1)
        if hashlib.sha256((root/name).read_bytes()).hexdigest() != expected:
            raise SystemExit("Checksum mismatch in " + name)
    print(len(lines), "files verified", flush=True)
    for cmd in (["audit/verify53.py", "."], ["audit/table_checks.py"],
                ["audit/verify_transfer.py"], ["power/check_power.py"]):
        result = subprocess.run([sys.executable, "-B", *cmd], cwd=root,
                                check=True, stdout=subprocess.PIPE, text=True)
        print(result.stdout, flush=True)
        if cmd[0].startswith("power/"):
            if result.stdout.split() != (root/"power/results.txt").read_text().split():
                raise SystemExit("S19 output differs. Check versions and precision.")
print("All checks passed.")
