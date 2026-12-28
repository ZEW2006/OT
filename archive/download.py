"""Download the public experiment packages and check each SHA-256. Python 3.10+."""
import argparse
import concurrent.futures
import hashlib
import pathlib
import re
import tempfile
import urllib.request

BASE = "https://github.com/ZEW2006/OT/releases/download/ot-archive-r26/"
ROOT = pathlib.Path(__file__).resolve().parent

def manifest():
    for line in (ROOT / "packages.sha256").read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        if not re.fullmatch(r"[0-9a-f]{64}", digest) or not re.fullmatch(r"[A-Za-z0-9.-]+\.zip", name):
            raise ValueError("Unexpected manifest entry")
        yield name, digest

def copy_and_check(source, digest, dest=None):
    state = hashlib.sha256()
    while chunk := source.read(1024 * 512):
        state.update(chunk)
        if dest is not None:
            dest.write(chunk)
    if state.hexdigest() != digest:
        raise ValueError("SHA-256 mismatch")

def get(item, directory, verify_only):
    name, digest = item
    target = directory / name
    if target.is_file() or verify_only:
        with target.open("rb") as source:
            copy_and_check(source, digest)
    else:
        with tempfile.TemporaryDirectory(dir=directory) as tmp:
            partial = pathlib.Path(tmp) / name
            with urllib.request.urlopen(BASE + name, timeout=150) as response, partial.open("xb") as out:
                copy_and_check(response, digest, out)
            if target.exists():
                raise FileExistsError(target)
            partial.rename(target)
    return name

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dir", type=pathlib.Path, default=ROOT / "downloads")
    parser.add_argument("--verify-only", action="store_true")
    parser.add_argument("names", nargs="*", help="Optional archive names, e.g. R25.zip")
    args = parser.parse_args()
    packages = dict(manifest())
    unknown = set(args.names) - packages.keys()
    if unknown:
        parser.error("Unknown package names: " + ", ".join(sorted(unknown)))
    if not args.verify_only:
        args.dir.mkdir(parents=True, exist_ok=True)
    errors = 0
    items = [(n, packages[n]) for n in dict.fromkeys(args.names or packages)]
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        pending = {pool.submit(get, item, args.dir, args.verify_only): item[0] for item in items}
        for job in concurrent.futures.as_completed(pending):
            try:
                print("OK", job.result())
            except (OSError, ValueError) as exc:
                errors += 1
                print("ERROR", pending[job], type(exc).__name__, getattr(exc, "code", ""))
    print(f"{len(items)-errors}/{len(items)} verified")
    return int(errors != 0)

if __name__ == "__main__":
    raise SystemExit(main())
