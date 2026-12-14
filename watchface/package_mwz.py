from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path("watchface")
OUT = ROOT / "output"
MWZ = OUT / "RE7.mwz"
PREVIEW = OUT / "preview.png"
RESOURCE = OUT / "RE7.face"

for required in (RESOURCE, PREVIEW):
    if not required.is_file():
        raise SystemExit(f"Missing required build input: {required}")

resource = RESOURCE.read_bytes()
if len(resource) < 8 or resource[:4] != bytes.fromhex("5AA53412"):
    raise SystemExit("Compiled resource.bin has an invalid FACE header")

description = (
    '<?xml version="1.0" encoding="utf-8"?>\\n'
    '<watch>\\n'
    '  <name>Resident Evil 7 Bio-Monitor</name>\\n'
    '  <author>GHD88</author>\\n'
    '</watch>\\n'
).encode("utf-8")

OUT.mkdir(parents=True, exist_ok=True)
if MWZ.exists():
    MWZ.unlink()

# MWZ v2 is a ZIP container. Keep the required files at archive root.
with ZipFile(MWZ, "w", compression=ZIP_DEFLATED, compresslevel=6) as z:
    z.writestr("description.xml", description)
    z.write(RESOURCE, "resource.bin")
    z.write(PREVIEW, "preview/preview.png")

with ZipFile(MWZ, "r") as z:
    expected = {"description.xml", "resource.bin", "preview/preview.png"}
    actual = set(z.namelist())
    if actual != expected:
        raise SystemExit(f"Unexpected MWZ entries: {sorted(actual)}")
    bad = z.testzip()
    if bad:
        raise SystemExit(f"MWZ CRC/decompression test failed at: {bad}")
    extracted = z.read("resource.bin")
    if extracted != resource:
        raise SystemExit("MWZ resource.bin differs from compiled FACE binary")
    if not z.read("description.xml").startswith(b'<?xml version="1.0" encoding="utf-8"?>'):
        raise SystemExit("MWZ description.xml is malformed")

print(f"MWZ v2 archive verified: {MWZ} ({MWZ.stat().st_size} bytes)")
print("Entries: description.xml, resource.bin, preview/preview.png")
print("ZIP CRC and full decompression test passed")
