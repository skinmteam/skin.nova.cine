#!/usr/bin/env python3
"""Validate NOVA against Kodi Nexus+ repository and package rules."""
from pathlib import Path, PurePosixPath
import hashlib
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
OMEGA = ROOT / "omega"
RAW_BASE = "https://raw.githubusercontent.com/skinmteam/skin.nova.cine/main"
MIN_GUI = (5, 16, 0)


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

# Skin metadata: Kodi uses <res> children to declare a skin resolution.
skin_extension = skin_root.find("./extension[@point='xbmc.gui.skin']")
require(skin_extension is not None, "Skin is missing xbmc.gui.skin extension")
require("default" not in skin_extension.attrib,
        "Skin extension must declare resolution using a res child")
resolutions = skin_extension.findall("res")
require(len(resolutions) >= 1, "Skin must declare at least one res resolution")
defaults = [node for node in resolutions if node.attrib.get("default") == "true"]
require(len(defaults) == 1, "Skin must declare exactly one default resolution")
for resolution in resolutions:
    for attribute in ("width", "height", "aspect", "folder", "default"):
        require(attribute in resolution.attrib,
                f"Skin res is missing required attribute {attribute!r}")
    require((ROOT / resolution.attrib["folder"]).is_dir(),
            f"Skin resolution folder does not exist: {resolution.attrib['folder']}")
default_folder = defaults[0].attrib["folder"]
require(default_folder == "1080i",
        f"Default resolution must point to 1080i, got {default_folder}")

gui_import = skin_root.find("./requires/import[@addon='xbmc.gui']")
require(gui_import is not None, "Skin is missing its xbmc.gui dependency")
gui_version = gui_import.attrib.get("version", "")
require(version_tuple(gui_version) >= MIN_GUI,
        f"Skin xbmc.gui dependency is older than Kodi Nexus ABI: {gui_version}")
require(gui_version == "5.16.0",
        f"This tested release must target xbmc.gui 5.16.0, got {gui_version}")

# Repository manifest must follow Kodi's repository extension schema:
# <requires> is a sibling of <extension>; the extension contains a <dir>
# with info, checksum and datadir. No unsupported dir attributes are used.
repo_requires = repo_root.find("./requires/import[@addon='xbmc.addon']")
require(repo_requires is not None,
        "Repository dependency xbmc.addon must be declared at addon root, outside extension")
repo_extension = repo_root.find("./extension[@point='xbmc.addon.repository']")
require(repo_extension is not None,
        "Repository is missing xbmc.addon.repository extension")
repo_dirs = repo_extension.findall("dir")
require(len(repo_dirs) == 1, "Repository must declare exactly one dir")
repository_dir = repo_dirs[0]
require(not repository_dir.attrib,
        "Repository dir has unsupported attributes; use the base Kodi Nexus schema")
for tag in ("info", "checksum", "datadir"):
    require(repository_dir.find(tag) is not None,
            f"Repository dir is missing {tag}")
require(repository_dir.find("datadir").attrib.get("zip") == "true",
        'Online Kodi repositories must use datadir zip="true"')
require(repository_dir.find("hashes") is None,
        "Remove hashes=false: omit hashes to use Kodi's default no-hash transfer mode")

expected_urls = {
    "info": f"{RAW_BASE}/omega/addons.xml",
    "checksum": f"{RAW_BASE}/omega/addons.xml.md5",
    "datadir": f"{RAW_BASE}/omega/",
}
for tag, expected in expected_urls.items():
    actual = (repository_dir.findtext(tag) or "").strip()
    require(actual == expected, f"Repository {tag} URL must be {expected}, got {actual}")

# Parse source view XML and repository/skin manifests.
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
                f"{path.name} must contain only {expected_id}/ at top level; got {roots}")
        for name in files:
            parts = PurePosixPath(name).parts
            require(not PurePosixPath(name).is_absolute() and ".." not in parts,
                    f"Unsafe path in {path.name}: {name}")
        manifest = f"{expected_id}/addon.xml"
        require(manifest in files, f"{path.name} is missing {manifest}")
        packaged_root = ET.fromstring(archive.read(manifest))
        require(packaged_root.attrib.get("id") == expected_id,
                f"{path.name} contains the wrong add-on ID")
        require(packaged_root.attrib.get("version") == expected_version,
                f"{path.name} version does not match its source manifest")
        for name in files:
            if name.lower().endswith(".xml"):
                ET.fromstring(archive.read(name))
        if expected_id == skin_id:
            require(f"{skin_id}/{default_folder}/Home.xml" in files,
                    f"{path.name} is missing the default Home.xml window")
    print(f"ZIP OK: {path} ({path.stat().st_size} bytes)")


def verify_md5(path: Path) -> None:
    sidecar = Path(str(path) + ".md5")
    require(sidecar.is_file(), f"Missing checksum: {sidecar}")
    actual = hashlib.md5(path.read_bytes()).hexdigest()
    expected = sidecar.read_text(encoding="ascii").strip()
    require(actual == expected, f"MD5 mismatch for {path}")
    print(f"MD5 OK: {path}")


# Bootstrap ZIP is installed first in Kodi from file.
repo_zip = ROOT / "dist" / f"{repo_id}-{repo_version}.zip"
verify_zip(repo_zip, repo_id, repo_version)
verify_md5(repo_zip)
bootstrap_zip = ROOT / repo_id / repo_zip.name
verify_zip(bootstrap_zip, repo_id, repo_version)
verify_md5(bootstrap_zip)
require(bootstrap_zip.read_bytes() == repo_zip.read_bytes(),
        "Bootstrap repository ZIP differs from generated package")
index_path = ROOT / repo_id / "index.html"
require(index_path.is_file(), "Missing repository landing page")
require(repo_zip.name in index_path.read_text(encoding="utf-8"),
        "Repository landing page does not link to the current bootstrap ZIP")

# Validate the online feed and its checksum.
feed_path = OMEGA / "addons.xml"
feed_root = ET.parse(feed_path).getroot()
feed_addons = {node.attrib.get("id"): node for node in feed_root.findall("addon")}
for source_root in (repo_root, skin_root):
    addon_id = source_root.attrib["id"]
    require(addon_id in feed_addons, f"Repository feed is missing add-on {addon_id}")
    require(feed_addons[addon_id].attrib.get("version") == source_root.attrib.get("version"),
            f"Feed version for {addon_id} does not match source addon.xml")
feed_sidecar = OMEGA / "addons.xml.md5"
require(feed_sidecar.is_file(), "Missing omega/addons.xml.md5")
require(hashlib.md5(feed_path.read_bytes()).hexdigest() ==
        feed_sidecar.read_text(encoding="ascii").strip(),
        "addons.xml MD5 mismatch")

# Verify skin ZIP in the download directory resolved by Kodi's datadir.
skin_zip = ROOT / "dist" / f"{skin_id}.zip"
verify_zip(skin_zip, skin_id, skin_version)
verify_md5(skin_zip)
published_skin = OMEGA / skin_id / f"{skin_id}-{skin_version}.zip"
verify_zip(published_skin, skin_id, skin_version)
verify_md5(published_skin)
require(published_skin.read_bytes() == skin_zip.read_bytes(),
        "Published skin ZIP differs from generated skin package")

# Verify repository ZIP also published under the repository datadir.
published_repo = OMEGA / repo_id / f"{repo_id}-{repo_version}.zip"
verify_zip(published_repo, repo_id, repo_version)
verify_md5(published_repo)
require(published_repo.read_bytes() == repo_zip.read_bytes(),
        "Published repository ZIP differs from bootstrap package")

print(
    f"NOVA Kodi repository OK: skin {skin_version}, repository {repo_version}, "
    f"xbmc.gui {gui_version} (Kodi Nexus ABI+), feed, ZIPs and MD5 checksums"
)
