#!/usr/bin/env python3
"""Build the NOVA Kodi repository directly inside the GitHub repository."""
from pathlib import Path
import hashlib
import shutil
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
OMEGA = ROOT / "omega"
REPO_ID = "repository.nova"

repo_source = ROOT / REPO_ID
repo_source.mkdir(parents=True, exist_ok=True)
repo_xml = repo_source / "addon.xml"
repo_root = ET.parse(repo_xml).getroot()
if repo_root.attrib.get("id") != REPO_ID:
    raise SystemExit(f"Repository manifest must use id {REPO_ID}")
REPO_VERSION = repo_root.attrib["version"]

DIST.mkdir(exist_ok=True)
if OMEGA.exists():
    shutil.rmtree(OMEGA)
OMEGA.mkdir(parents=True, exist_ok=True)


def md5_file(path: Path) -> str:
    digest = hashlib.md5()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def write_md5(path: Path) -> Path:
    sidecar = Path(str(path) + ".md5")
    sidecar.write_text(md5_file(path), encoding="ascii")
    return sidecar


def zip_addon(addon_id: str, source_files: list[tuple[Path, str]], destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(destination, "w", zipfile.ZIP_DEFLATED, compresslevel=8) as archive:
        for source, relative in source_files:
            archive.write(source, (Path(addon_id) / relative).as_posix())


# 1) Create the bootstrap ZIP used for the first installation in Kodi.
repo_zip = DIST / f"{REPO_ID}-{REPO_VERSION}.zip"
repo_sources = [
    (repo_xml, "addon.xml"),
    (ROOT / "icon.png", "icon.png"),
    (ROOT / "fanart.jpg", "fanart.jpg"),
]
zip_addon(REPO_ID, repo_sources, repo_zip)
repo_zip_md5 = write_md5(repo_zip)

# Keep the bootstrap ZIP beside its manifest in the repository folder.
shutil.copy2(repo_zip, repo_source / repo_zip.name)
shutil.copy2(repo_zip_md5, repo_source / (repo_zip.name + ".md5"))

# 2) Read the skin identity and version from its manifest.
skin_xml_path = ROOT / "addon.xml"
skin_root = ET.parse(skin_xml_path).getroot()
skin_id = skin_root.attrib["id"]
skin_version = skin_root.attrib["version"]
skin_zip = DIST / f"{skin_id}.zip"
if not skin_zip.is_file():
    raise SystemExit(f"Missing skin package: {skin_zip}")
write_md5(skin_zip)

# 3) Build Kodi's add-on catalog.
feed = ET.Element("addons")
feed.append(repo_root)
feed.append(skin_root)
ET.indent(feed, space="  ")
feed_bytes = ET.tostring(feed, encoding="UTF-8", xml_declaration=True)

(DIST / "addons.xml").write_bytes(feed_bytes)
(DIST / "addons.xml.md5").write_text(
    hashlib.md5(feed_bytes).hexdigest(), encoding="ascii"
)
(OMEGA / "addons.xml").write_bytes(feed_bytes)
(OMEGA / "addons.xml.md5").write_text(
    hashlib.md5(feed_bytes).hexdigest(), encoding="ascii"
)


def publish_addon(addon_id: str, addon_xml: Path, package: Path, version: str) -> None:
    target = OMEGA / addon_id
    target.mkdir(parents=True, exist_ok=True)
    shutil.copy2(addon_xml, target / "addon.xml")
    shutil.copy2(ROOT / "icon.png", target / "icon.png")
    shutil.copy2(ROOT / "fanart.jpg", target / "fanart.jpg")
    if addon_id == skin_id:
        changelog = ROOT / "changelog.txt"
        if changelog.exists():
            shutil.copy2(changelog, target / f"changelog-{version}.txt")
    zip_name = f"{addon_id}-{version}.zip"
    published_zip = target / zip_name
    shutil.copy2(package, published_zip)
    write_md5(published_zip)


# Kodi's repository feed and downloadable packages are all committed under omega/.
publish_addon(REPO_ID, repo_xml, repo_zip, REPO_VERSION)
publish_addon(skin_id, skin_xml_path, skin_zip, skin_version)

print(f"Built NOVA feed at {OMEGA}")
print(f"Bootstrap ZIP: {repo_source / repo_zip.name}")
print(f"Feed: {OMEGA / 'addons.xml'}")
