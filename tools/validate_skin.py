#!/usr/bin/env python3
"""Validate NOVA against Kodi add-on metadata and repository packaging rules."""
from pathlib import Path, PurePosixPath
import hashlib
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
OMEGA = ROOT / "omega"
RAW_BASE = "https://raw.githubusercontent.com/skinmteam/skin.nova.cine/main"
MIN_KODI_FOR_GUI_517 = (21, 0, 0)
MIN_GUI = (5, 17, 0)


def version_tuple(value: str) -> tuple[int, ...]:
    try:
        return tuple(int(part) for part in value.split("."))
    except (TypeError, ValueError):
        raise SystemExit(f"Invalid dotted version: {value!r}")


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(message)


repo_xml_path = ROOT / "repository.nova" / "addon.xml"
skin_xml_path = ROOT / "addon.xml"
repo_root = ET.parse(repo_xml_path).getroot()
skin_root = ET.parse(skin_xml_path).getroot()
repo_id = repo_root.attrib.get("id", "")
repo_version = repo_root.attrib.get("version", "")
skin_id = skin_root.attrib.get("id", "")
skin_version = skin_root.attrib.get("version", "")

require(repo_id == "repository.nova", f"Unexpected repository ID: {repo_id}")
require(skin_id == "skin.nova", f"Unexpected skin ID: {skin_id}")
require(bool(repo_version) and bool(skin_version), "Both add-ons must declare a version")

# Kodi skin add-ons must declare their resolution with a res element, not an
# invented default attribute on the xbmc.gui.skin extension.
skin_extension = skin_root.find("./extension[@point='xbmc.gui.skin']")
require(skin_extension is not None, "Skin is missing xbmc.gui.skin extension")
require("default" not in skin_extension.attrib,
        "Remove the invalid default attribute from xbmc.gui.skin; declare a res child")
resolutions = skin_extension.findall("res")
require(len(resolutions) >= 1, "Skin must declare at least one res resolution")
default_resolutions = [node for node in resolutions if node.attrib.get("default") == "true"]
require(len(default_resolutions) == 1, "Skin must declare exactly one default resolution")
for resolution in resolutions:
    for attribute in ("width", "height", "aspect", "folder", "default"):
        require(attribute in resolution.attrib,
                f"Skin res is missing required attribute {attribute!r}")
    folder = resolution.attrib["folder"]
    require((ROOT / folder).is_dir(),
            f"Skin resolution folder does not exist: {folder}")
default_folder = default_resolutions[0].attrib["folder"]
require(default_folder == "1080i",
        f"Default resolution must point to the existing 1080i folder, got {default_folder}")

# The skin requires xbmc.gui 5.17.0 (Kodi Omega ABI). The repository feed
# must not expose it to older Kodi releases that cannot satisfy that import.
gui_import = skin_root.find("./requires/import[@addon='xbmc.gui']")
require(gui_import is not None, "Skin is missing its xbmc.gui dependency")
gui_version = gui_import.attrib.get("version", "")
require(version_tuple(gui_version) >= MIN_GUI,
        f"Skin xbmc.gui dependency is older than the validated minimum: {gui_version}")
repo_extension = repo_root.find("./extension[@point='xbmc.addon.repository']")
require(repo_extension is not None, "Repository is missing xbmc.addon.repository extension")
repository_dir = repo_extension.find("dir")
require(repository_dir is not None, "Repository has no versioned dir feed")
min_kodi = repository_dir.attrib.get("minversion", "")
require(bool(min_kodi), "Repository feed must declare minversion")
require(version_tuple(min_kodi) >= MIN_KODI_FOR_GUI_517,
        f"Repository minversion {min_kodi} can expose a skin requiring xbmc.gui {gui_version}; "
        "Kodi 21.0.0 or newer is required")
datadir_node = repository_dir.find("datadir")
require(datadir_node is not None and datadir_node.attrib.get("zip") == "true",
        'Online Kodi repositories must publish ZIP packages with datadir zip="true"')

# Parse every source XML file used by the skin and repository.
xml_files = sorted(ROOT.glob("1080i/*.xml")) + sorted(ROOT.glob("colors/*.xml")) + [
    skin_xml_path, repo_xml_path
]
for path in xml_files:
    ET.parse(path)
    print("XML OK:", path.relative_to(ROOT))


def verify_zip(path: Path, expected_id: str, expected_version: str) -> None:
    require(path.is_file(), f"Missing ZIP: {path}")
    with zipfile.ZipFile(path) as archive:
        bad = archive.testzip()
        require(bad is None, f"Corrupt ZIP member in {path.name}: {bad}")
        files = [name for name in archive.namelist() if not name.endswith("/")]
        require(bool(files), f"Empty ZIP: {path.name}")
        roots = {PurePosixPath(name).parts[0] for name in files}
        require(roots == {expected_id},
                f"{path.name} must contain only the {expected_id}/ top-level folder; got {roots}")
        for name in files:
            parts = PurePosixPath(name).parts
            require(not PurePosixPath(name).is_absolute() and ".." not in parts,
                    f"Unsafe path in {path.name}: {name}")
        manifest_path = f"{expected_id}/addon.xml"
        require(manifest_path in files, f"{path.name} is missing {manifest_path}")
        packaged_root = ET.fromstring(archive.read(manifest_path))
        require(packaged_root.attrib.get("id") == expected_id,
                f"{path.name} contains the wrong add-on ID")
        require(packaged_root.attrib.get("version") == expected_version,
                f"{path.name} contains version {packaged_root.attrib.get('version')}, "
                f"expected {expected_version}")
        for name in files:
            if name.lower().endswith(".xml"):
                ET.fromstring(archive.read(name))
        if expected_id == skin_id:
            require(f"{skin_id}/{default_folder}/Home.xml" in files,
                    f"{path.name} is missing the default home window")
    print(f"ZIP OK: {path} ({path.stat().st_size} bytes)")


def verify_md5(path: Path) -> None:
    sidecar = Path(str(path) + ".md5")
    require(sidecar.is_file(), f"Missing checksum: {sidecar}")
    actual = hashlib.md5(path.read_bytes()).hexdigest()
    expected = sidecar.read_text(encoding="ascii").strip()
    require(actual == expected, f"MD5 mismatch for {path}")
    print(f"MD5 OK: {path}")


expected_urls = {
    "info": f"{RAW_BASE}/omega/addons.xml",
    "checksum": f"{RAW_BASE}/omega/addons.xml.md5",
    "datadir": f"{RAW_BASE}/omega/",
}
for tag, expected in expected_urls.items():
    node = repository_dir.find(tag)
    require(node is not None, f"Repository feed is missing {tag}")
    actual = (node.text or "").strip()
    require(actual == expected, f"Repository {tag} URL must be {expected}, got {actual}")

# Validate the bootstrap ZIP linked for the first Kodi installation step.
repo_zip = ROOT / "dist" / f"{repo_id}-{repo_version}.zip"
verify_zip(repo_zip, repo_id, repo_version)
verify_md5(repo_zip)
bootstrap_zip = ROOT / repo_id / repo_zip.name
verify_zip(bootstrap_zip, repo_id, repo_version)
verify_md5(bootstrap_zip)
require(bootstrap_zip.read_bytes() == repo_zip.read_bytes(),
        "The bootstrap repository ZIP differs from the generated package")
index_path = ROOT / repo_id / "index.html"
require(index_path.is_file(), "Missing repository landing page")
require(repo_zip.name in index_path.read_text(encoding="utf-8"),
        "Repository landing page does not link to the current bootstrap ZIP")

# Validate feed XML, sidecar, and that feed versions match the source manifests.
feed_path = OMEGA / "addons.xml"
feed_root = ET.parse(feed_path).getroot()
feed_addons = {node.attrib.get("id"): node for node in feed_root.findall("addon")}
for source_root in (repo_root, skin_root):
    addon_id = source_root.attrib["id"]
    require(addon_id in feed_addons, f"Repository feed is missing add-on {addon_id}")
    require(feed_addons[addon_id].attrib.get("version") == source_root.attrib.get("version"),
            f"Feed version for {addon_id} does not match its source addon.xml")
feed_checksum = hashlib.md5(feed_path.read_bytes()).hexdigest()
feed_sidecar = OMEGA / "addons.xml.md5"
require(feed_sidecar.is_file(), "Missing omega/addons.xml.md5")
require(feed_checksum == feed_sidecar.read_text(encoding="ascii").strip(),
        "addons.xml MD5 mismatch")

# Validate the exact versioned skin archive that Kodi downloads from datadir.
skin_package = ROOT / "dist" / f"{skin_id}.zip"
verify_zip(skin_package, skin_id, skin_version)
verify_md5(skin_package)
published_skin = OMEGA / skin_id / f"{skin_id}-{skin_version}.zip"
verify_zip(published_skin, skin_id, skin_version)
verify_md5(published_skin)
require(published_skin.read_bytes() == skin_package.read_bytes(),
        "The repository skin ZIP differs from the generated skin package")

# The versioned repository package is also published inside the Kodi datadir.
published_repo = OMEGA / repo_id / f"{repo_id}-{repo_version}.zip"
verify_zip(published_repo, repo_id, repo_version)
verify_md5(published_repo)
require(published_repo.read_bytes() == repo_zip.read_bytes(),
        "The repository feed package differs from the bootstrap ZIP")

print(
    f"NOVA Kodi repository OK: skin {skin_version}, repository {repo_version}, "
    f"minimum Kodi {min_kodi}, xbmc.gui {gui_version}, feed, ZIPs and MD5 checksums"
)
