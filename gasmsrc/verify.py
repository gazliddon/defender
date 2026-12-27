"""Compare Gazm outputs with the Red Label checksums in the original build."""
import hashlib
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
checksums = dict(re.findall(
    r"([a-f0-9]{32})  redlabel/(defend\.\w+)", (root / "Makefile").read_text()
))
if len(set(checksums.values())) != 12:
    raise SystemExit("Expected 12 distinct Red Label references in Makefile")
for expected, name in checksums.items():
    data = (root / "roms" / name).read_bytes()
    if hashlib.md5(data).hexdigest() != expected:
        raise SystemExit(f"{name} differs from the Red Label reference")
print("Defender verified all 12 images")
