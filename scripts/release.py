"""Build or verify Mauboussin Investing. Python 3.9+, Node.js 18+ for source checks."""
import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "platforms" / "build"
SKILL = ROOT / "skills" / "mauboussin-investing"
KIT = "Mauboussin-Cross-Platform.zip"
GUIDE = "Mauboussin-Setup-Guide.html"
SUMS = "SHA256SUMS.txt"
TARGETS = {f"Mauboussin-{host}.zip": f"Mauboussin/Native/{host}/mauboussin-investing.zip"
           for host in ("ChatGPT", "Claude", "Gemini", "Perplexity")}
ASSETS = sorted([KIT, GUIDE, *TARGETS])
PY = sys.executable
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1")


def run(*args, quiet=False):
    subprocess.run(args, check=True, env=ENV, cwd=ROOT,
                   stdout=subprocess.DEVNULL if quiet else None)


def sums(folder):
    return "".join(f"{hashlib.sha256((folder / name).read_bytes()).hexdigest()}  {name}\n" for name in ASSETS)


def verify(folder):
    # Use only with trusted assets. Checksums detect copy errors.
    assert (folder / SUMS).read_text(encoding="ascii") == sums(folder), "Digest mismatch"
    with ZipFile(folder / KIT) as kit:
        assert kit.testzip() is None
        assert kit.read("Mauboussin/" + GUIDE) == (folder / GUIDE).read_bytes()
        for name, member in TARGETS.items():
            assert kit.read(member) == (folder / name).read_bytes(), name
    with ZipFile(folder / "Mauboussin-Gemini.zip") as z:
        expected = {p.relative_to(SKILL).as_posix(): p.read_bytes() for p in SKILL.rglob("*")
                    if p.is_file() and "__pycache__" not in p.parts and p.name != ".DS_Store"}
        expected['LICENSE-MIT.txt']=(ROOT/'LICENSE').read_bytes()
        expected['LICENSE-CC-BY-4.0.txt']=(ROOT/'LICENSE-CC-BY-4.0.txt').read_bytes()
        assert {k:z.read(k) for k in z.namelist()} == expected, "Release and source differ"
    run(PY, BUILD / "verify.py", folder / KIT)
    print("Verified six assets and SHA256SUMS.txt against the source tree.", flush=True)


def build(folder):
    if folder.exists() and any(folder.iterdir()):
        raise SystemExit("Choose a new or empty output directory.")
    run(PY, BUILD / "build.py", "--source", SKILL, "--output", folder)
    with ZipFile(folder / KIT) as kit:
        for name, member in TARGETS.items():
            (folder / name).write_bytes(kit.read(member))
    (folder / SUMS).write_bytes(sums(folder).encode("ascii"))
    verify(folder)


def test():
    run(PY, ROOT / "tests/catalogue.py")
    run("node", ROOT / "tests/frameworks.mjs")
    run(PY, ROOT / "tests/valuation.py")
    for case in ("dmart", "india", "costco"):
        run("node", ROOT / "examples" / (case + ".mjs"), quiet=True)
    run(PY, BUILD / "check_skill.py")
    links = (ROOT / "README.md").read_text(encoding="utf-8")
    names = set(re.findall(r"/releases/download/v1\.0\.0/([A-Za-z0-9.-]+)", links))
    assert names == set(ASSETS + [SUMS]), names
    with tempfile.TemporaryDirectory(prefix="Mauboussin-") as tmp:
        out = Path(tmp) / "kit"
        build(out)
        with ZipFile(out / KIT) as kit:
            kit.extractall(tmp)  # Locally produced and already verified.
        again = Path(tmp) / "rebuilt"
        run(PY, Path(tmp) / "Mauboussin/Developer/build/build.py", "--output", again)
        for name in (KIT, GUIDE):
            assert (out / name).read_bytes() == (again / name).read_bytes(), name
        print("Source, examples, standalone downloads and rebuild checks passed.")


if __name__ == "__main__":
    if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
        raise SystemExit("Enable assertions and remove PYTHONOPTIMIZE.")
    ap = argparse.ArgumentParser(description=__doc__)
    modes = ap.add_mutually_exclusive_group(required=True)
    modes.add_argument("--build", type=Path, metavar="NEW_FOLDER")
    modes.add_argument("--verify", type=Path, metavar="RELEASE_FOLDER")
    modes.add_argument("--test", action="store_true")
    args = ap.parse_args()
    if args.build:
        build(args.build.resolve())
    elif args.verify:
        verify(args.verify.resolve())
    else:
        test()
