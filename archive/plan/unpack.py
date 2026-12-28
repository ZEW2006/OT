"""Restore the archived numerical table for local checks."""
from pathlib import Path
import gzip,hashlib
p=Path(__file__).resolve().parent/"history/R22/original/language/data/zeta.bin"
b=gzip.decompress(p.with_suffix(".bin.gz").read_bytes())
if hashlib.sha256(b).hexdigest()!="fbc5e4c510a7abf224855c1e8fffa580133ecd83691e29447e195f38b095185e":raise ValueError("Unexpected table")
if not p.exists():p.write_bytes(b)
elif p.read_bytes()!=b:raise FileExistsError(p)
print("zeta.bin OK")
