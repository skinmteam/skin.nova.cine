#!/usr/bin/env python3
"""Validate Visocinevs packages, required TMDb scrapers, feeds and checksums."""
from pathlib import Path, PurePosixPath
import hashlib
import re
import xml.etree.ElementTree as ET
import zipfile
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/"visocinevs"
DIST=ROOT/"dist"
NEXUS=ROOT/"nexus"
OMEGA=ROOT/"omega"
ADDON_ID="skin.visocinevs"
REPO_ID="repository.nova"
SKIN_ID="skin.nova"
EXPECTED_VERSION="1.0.6"
TMDB_DEPENDENCIES={
    "metadata.themoviedb.org.python":"3.3.0",
    "metadata.tvshows.themoviedb.org.python":"1.7.14",
}


def require(ok,message):
    if not ok:
        raise SystemExit(message)


def md5(path):
    return hashlib.md5(path.read_bytes()).hexdigest()


def dependencies(addon_root):
    return [(node.attrib.get("addon",""),node.attrib.get("version",""),node.attrib.get("optional","false"))
            for node in addon_root.findall("./requires/import")]


def expected_dependencies(gui_version):
    return [("xbmc.gui",gui_version,"false")]+[
        (addon_id,minimum,"false") for addon_id,minimum in TMDB_DEPENDENCIES.items()
    ]


source_addon=ET.parse(SRC/"addon.xml").getroot()
require(source_addon.attrib.get("id")==ADDON_ID and source_addon.attrib.get("version")==EXPECTED_VERSION,
        "Invalid Visocinevs source manifest")
require(dependencies(source_addon)==expected_dependencies("5.17.0"),
        "Source manifest must require xbmc.gui and both Team Kodi TMDb scrapers")

metadata=source_addon.find("./extension[@point='xbmc.addon.metadata']")
require(metadata is not None,"Missing Kodi add-on metadata extension")
for tag in ("summary","description","disclaimer"):
    require(metadata.find(f"{tag}[@lang='en_GB']") is not None,
            f"Missing English en_GB {tag}")
assets=metadata.find("assets")
require(assets is not None and assets.findtext("icon")=="icon.png","Manifest must declare icon.png")
require(assets.findtext("fanart")=="fanart.jpg","Manifest must declare fanart.jpg")

icon_path=SRC/"icon.png"
with Image.open(icon_path) as icon:
    require(icon.size==(512,512),f"Icon must be 512x512, got {icon.size}")
    require("A" not in icon.getbands() and "transparency" not in icon.info,
            "Icon must have an opaque background")

font_root=ET.parse(SRC/"1080i/Font.xml").getroot()
font_map={node.findtext("name"):node.findtext("filename") for node in font_root.findall("./fontset/font")}
require(font_map.get("font13")=="NotoSans-Regular.ttf","Missing Kodi-required font13 definition")

color_root=ET.parse(SRC/"colors/defaults.xml").getroot()
color_map={node.attrib.get("name"):((node.text or "").strip()) for node in color_root.findall("color")}
required_colors={
    "primary_background","secondary_background","dialog_tint","dialog_header_tint",
    "background","bg_image","bg_overlay","black","white","grey","blue","red",
    "button_focus","button_alt_focus","text_shadow","border_alpha","disabled",
    "selected","invalid","text","text_focus","text_secondary","text_disabled","text_selected",
}
require(required_colors.issubset(color_map),f"Missing standard Kodi colors: {sorted(required_colors-set(color_map))}")
for name in required_colors:
    require(re.fullmatch(r"[0-9A-Fa-f]{8}",color_map[name]) is not None,
            f"Invalid AARRGGBB color for {name}")

settings=ET.parse(SRC/"1080i/Settings.xml").getroot()
for button in settings.findall(".//control[@type='button']"):
    require(button.findtext("textcolor")=="FFF5F8FF","Settings button text color is missing")
    require(button.findtext("focusedcolor")=="FFFFFFFF","Settings button focus color is missing")

home=(SRC/"1080i/Home.xml").read_text(encoding="utf-8")
includes=(SRC/"1080i/Includes.xml").read_text(encoding="utf-8")
required_home=[
    "Container(100).ListItem(0).Label",
    "Container(100).ListItem(0).Plot",
    "PlayMedia($INFO[Container(100).ListItem(0).FileNameAndPath])",
    "videodb://recentlyaddedmovies/",
    "videodb://inprogressmovies/",
]
for token in required_home:
    require(token in home,f"Home is missing dynamic feature: {token}")
require("Container(100).ListItem(0).Art(fanart)" in includes,"Shared hero art is not dynamic")
for path in ("Movies.xml","TVShows.xml"):
    data=(SRC/"1080i"/path).read_text(encoding="utf-8")
    require("<include>VisocinevsFeatureArtwork</include>" in data,f"{path} misses the feature artwork include")
    require("Container(100).ListItem(0).Plot" in data,f"{path} has no dynamic synopsis")

xml_files=sorted(SRC.rglob("*.xml"))
require(len(xml_files)>=10,"Source tree is missing XML windows")
for path in xml_files:
    ET.parse(path)
    print("XML OK:",path.relative_to(ROOT))


def validate_package(path,expected_gui):
    require(path.is_file(),f"Missing package: {path}")
    with zipfile.ZipFile(path) as z:
        require(z.testzip() is None,f"Corrupt ZIP: {path}")
        names=[n for n in z.namelist() if not n.endswith("/")]
        require({PurePosixPath(n).parts[0] for n in names}=={ADDON_ID},
                f"{path.name} must contain only {ADDON_ID}/ at its root")
        manifest_name=f"{ADDON_ID}/addon.xml"
        require(manifest_name in names,f"{path.name} is missing addon.xml")
        packaged=ET.fromstring(z.read(manifest_name))
        require(packaged.attrib.get("id")==ADDON_ID and packaged.attrib.get("version")==EXPECTED_VERSION,
                f"{path.name} has the wrong add-on ID/version")
        require(dependencies(packaged)==expected_dependencies(expected_gui),
                f"{path.name} does not declare the expected Kodi and TMDb dependencies")
        require(z.read(f"{ADDON_ID}/icon.png")==icon_path.read_bytes(),
                f"{path.name} does not contain the supplied VS icon")
        for name in names:
            if name.endswith(".xml"):
                root=ET.fromstring(z.read(name))
                for node in root.iter():
                    if node.tag in ("texture","fallback") and node.text:
                        value=node.text.strip()
                        prefix="special://skin/"
                        if value.startswith(prefix):
                            rel=value[len(prefix):]
                            require(f"{ADDON_ID}/{rel}" in names,
                                    f"Missing packaged texture/fallback: {value}")
        for source in xml_files:
            rel=f"{ADDON_ID}/{source.relative_to(SRC).as_posix()}"
            require(rel in names,f"{path.name} is missing {rel}")
    sidecar=Path(str(path)+".md5")
    require(sidecar.is_file() and sidecar.read_text().strip()==md5(path),
            f"Invalid MD5 for {path}")
    print(f"Package OK: {path} (xbmc.gui {expected_gui}, TMDb movie+TV)")


validate_package(DIST/f"{ADDON_ID}.zip","5.17.0")
validate_package(DIST/"nexus"/f"{ADDON_ID}.zip","5.16.0")


def validate_catalog(directory,expected_gui):
    feed_path=directory/"addons.xml"
    sidecar=Path(str(feed_path)+".md5")
    require(feed_path.is_file() and sidecar.is_file(),f"Missing {directory.name} feed/checksum")
    require(sidecar.read_text().strip()==md5(feed_path),f"Invalid {directory.name} feed checksum")
    feed=ET.parse(feed_path).getroot()
    entries={node.attrib.get("id"):node for node in feed.findall("addon")}
    require(set(entries)=={REPO_ID,SKIN_ID,ADDON_ID},
            f"{directory.name} catalog must contain exactly repository.nova, skin.nova and skin.visocinevs")
    require(entries[ADDON_ID].attrib.get("version")==EXPECTED_VERSION,
            f"{directory.name} feed does not publish Visocinevs {EXPECTED_VERSION}")
    require(dependencies(entries[ADDON_ID])==expected_dependencies(expected_gui),
            f"{directory.name} catalog does not publish both TMDb dependencies")
    require(dependencies(entries[REPO_ID])==[("xbmc.addon","12.0.0","false")],
            "NOVA Repository bootstrap dependency is incorrect")

    # TMDb scrapers are deliberately resolved from Kodi's own official
    # repository. Their transitive imports are handled by Kodi's resolver.
    for dep_id in TMDB_DEPENDENCIES:
        require(dep_id not in entries,
                f"{dep_id} must not be duplicated in the NOVA catalog; use Kodi's official repository")

    for addon_id in (REPO_ID,SKIN_ID,ADDON_ID):
        entry=entries[addon_id]
        version=entry.attrib["version"]
        target=directory/addon_id
        for name in ("addon.xml","icon.png","fanart.jpg"):
            require((target/name).is_file(),f"Missing {directory.name}/{addon_id}/{name}")
        published=target/f"{addon_id}-{version}.zip"
        require(published.is_file(),f"Missing published package: {published}")
        published_md5=Path(str(published)+".md5")
        require(published_md5.is_file() and published_md5.read_text().strip()==md5(published),
                f"Invalid published package checksum: {published}")
    require((directory/ADDON_ID/"icon.png").read_bytes()==icon_path.read_bytes(),
            f"{directory.name} repository icon is not the supplied VS icon")
    print(f"Catalog OK: {directory.name}/addons.xml; Visocinevs ABI {expected_gui}; TMDb movie and TV dependencies")


validate_catalog(NEXUS,"5.16.0")
validate_catalog(OMEGA,"5.17.0")

print("Visocinevs 1.0.6 validated: Nexus/Omega/Piers ABI manifests, TMDb dependencies, icon, XML, dynamic UI, ZIPs, feeds and checksums")
