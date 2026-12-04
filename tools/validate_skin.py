#!/usr/bin/env python3
"""Validate NOVA add-ons, GitHub-hosted feed paths, ZIPs and checksums."""
from pathlib import Path
import hashlib
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
OMEGA = ROOT / "omega"
RAW_BASE = "https://raw.githubusercontent.com/skinmteam/skin.nova.cine/main"

repo_xml_path = ROOT / "repository.nova" / "addon.xml"
skin_xml_path = ROOT / "addon.xml"
repo_root = ET.parse(repo_xml_path).getroot()
skin_root = ET.parse(skin_xml_path).getroot()
repo_id = repo_root.attrib["id"]
repo_version = repo_root.attrib["version"]
skin_id = skin_root.attrib["id"]
skin_version = skin_root.attrib["version"]

for path in sorted(ROOT.glob("1080i/*.xml")) + sorted(ROOT.glob("colors/*.xml")) + [
    skin_xml_path, repo_xml_path
]:
    ET.parse(path)
    print("XML OK:", path.relative_to(ROOT))


def verify_zip(path: Path, expected_root: str) -> None:
    if not path.is_file():
        raise SystemExit(f"Missing ZIP: {path}")
    with zipfile.ZipFile(path) as archive:
        bad = archive.testzip()
        if bad:
            raise SystemExit(f"Corrupt ZIP member in {path.name}: {bad}")
        names = set(archive.namelist())
        manifest = f"{expected_root}/addon.xml"
        if manifest not in names:
            raise SystemExit(f"{path.name} must contain {manifest}")
        ET.fromstring(archive.read(manifest))
        if any(name.startswith("/") or ".." in Path(name).parts for name in names):
            raise SystemExit(f"Unsafe path found in {path.name}")
    print(f"ZIP OK: {path} ({path.stat().st_size} bytes)")


def verify_md5(path: Path) -> None:
    sidecar = Path(str(path) + ".md5")
    if not sidecar.is_file():
        raise SystemExit(f"Missing checksum: {sidecar}")
    actual = hashlib.md5(path.read_bytes()).hexdigest()
    expected = sidecar.read_text(encoding="ascii").strip()
    if actual != expected:
        raise SystemExit(f"MD5 mismatch for {path}")
    print(f"MD5 OK: {path}")


# Confirm that Kodi uses raw GitHub URLs, not the disabled GitHub Pages address.
repository_dir = repo_root.find("./extension[@point='xbmc.addon.repository']/dir")
if repository_dir is None:
    raise SystemExit("Repository add-on has no xbmc.addon.repository/dir configuration")
expected_urls = {
    "info": f"{RAW_BASE}/omega/addons.xml",
    "checksum": f"{RAW_BASE}/omega/addons.xml.md5",
    "datadir": f"{RAW_BASE}/omega/",
}
for tag, expected in expected_urls.items():
    actual = repository_dir.findtext(tag)
    if actual != expected:
        raise SystemExit(f"Repository {tag} URL must be {expected}, got {actual}")

# Bootstrap ZIP placed in the repository source folder.
repo_zip = ROOT / "dist" / f"{repo_id}-{repo_version}.zip"
verify_zip(repo_zip, repo_id)
verify_md5(repo_zip)
bootstrap_zip = ROOT / repo_id / f"{repo_id}-{repo_version}.zip"
verify_zip(bootstrap_zip, repo_id)
verify_md5(bootstrap_zip)
index_path = ROOT / repo_id / "index.html"
if not index_path.is_file() or bootstrap_zip.name not in index_path.read_text(encoding="utf-8"):
    raise SystemExit("repository.nova/index.html does not link to its bootstrap ZIP")

# Master feed and its checksum, served directly from the GitHub repository.
feed_path = OMEGA / "addons.xml"
feed_root = ET.parse(feed_path).getroot()
ids = {node.attrib.get("id") for node in feed_root.findall("addon")}
if not {repo_id, skin_id}.issubset(ids):
    raise SystemExit(f"Repository feed missing add-ons: {ids}")
feed_md5 = hashlib.md5(feed_path.read_bytes()).hexdigest()
feed_sidecar = OMEGA / "addons.xml.md5"
if feed_md5 != feed_sidecar.read_text(encoding="ascii").strip():
    raise SystemExit("addons.xml MD5 mismatch")

for addon_id, version in [(repo_id, repo_version), (skin_id, skin_version)]:
    published = OMEGA / addon_id / f"{addon_id}-{version}.zip"
    verify_zip(published, addon_id)
    verify_md5(published)

print("NOVA repository OK: raw GitHub URLs, bootstrap ZIP, feed, packages and MD5 checksums")
