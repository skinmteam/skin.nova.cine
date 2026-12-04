#!/usr/bin/env python3
"""Structural validation for the NOVA add-on and its Kodi repository."""
from pathlib import Path
import hashlib
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
for path in sorted(ROOT.glob("1080i/*.xml")) + sorted(ROOT.glob("colors/*.xml")) + [
    ROOT / "addon.xml", ROOT / "repository.nova" / "addon.xml"
]:
    ET.parse(path)
    print("XML OK:", path.relative_to(ROOT))

def verify_zip(path: Path, expected_root: str) -> None:
    with zipfile.ZipFile(path) as archive:
        bad = archive.testzip()
        if bad:
            raise SystemExit(f"Corrupt ZIP member in {path.name}: {bad}")
        names = set(archive.namelist())
        if f"{expected_root}/addon.xml" not in names:
            raise SystemExit(f"{path.name} must contain {expected_root}/addon.xml")
        ET.fromstring(archive.read(f"{expected_root}/addon.xml"))
        if any(name.startswith("/") or ".." in Path(name).parts for name in names):
            raise SystemExit(f"Unsafe path found in {path.name}")
    print(f"ZIP OK: {path.name} ({path.stat().st_size} bytes)")

def verify_md5(path: Path) -> None:
    actual = hashlib.md5(path.read_bytes()).hexdigest()
    expected = Path(str(path) + ".md5").read_text(encoding="ascii").strip()
    if actual != expected:
        raise SystemExit(f"MD5 mismatch for {path.name}")
    print(f"MD5 OK: {path.name}")

skin_zip = ROOT / "dist" / "skin.nova.zip"
repo_zip = ROOT / "dist" / "repository.nova-1.0.0.zip"
verify_zip(skin_zip, "skin.nova")
verify_zip(repo_zip, "repository.nova")
verify_md5(repo_zip)

feed_path = ROOT / "site" / "omega" / "addons.xml"
feed_root = ET.parse(feed_path).getroot()
ids = {node.attrib.get("id") for node in feed_root.findall("addon")}
if not {"repository.nova", "skin.nova"}.issubset(ids):
    raise SystemExit(f"Repository feed missing add-ons: {ids}")
feed_bytes = feed_path.read_bytes()
if hashlib.md5(feed_bytes).hexdigest() != (ROOT / "site" / "omega" / "addons.xml.md5").read_text().strip():
    raise SystemExit("addons.xml MD5 mismatch")
verify_zip(ROOT / "site" / "omega" / "repository.nova" / "repository.nova-1.0.0.zip", "repository.nova")
verify_zip(ROOT / "site" / "omega" / "skin.nova" / "skin.nova-0.3.0.zip", "skin.nova")
verify_md5(ROOT / "site" / "repository.nova" / "repository.nova-1.0.0.zip")
print("NOVA repository structure OK")
