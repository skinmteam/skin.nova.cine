#!/usr/bin/env python3
"""Validate Visocinevs dependencies, metadata, artwork, UI, package and repository feed."""
from pathlib import Path, PurePosixPath
import hashlib
import re
import xml.etree.ElementTree as ET
import zipfile
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/"visocinevs"
DIST=ROOT/"dist"
OMEGA=ROOT/"omega"
ADDON_ID="skin.visocinevs"
EXPECTED_VERSION="1.0.4"
EXPECTED_GUI="5.17.0"

def require(ok,message):
    if not ok:
        raise SystemExit(message)

def md5(path):
    return hashlib.md5(path.read_bytes()).hexdigest()

addon=ET.parse(SRC/"addon.xml").getroot()
version=addon.attrib.get("version","")
require(addon.attrib.get("id")==ADDON_ID and version==EXPECTED_VERSION,"Invalid Visocinevs manifest")
gui=[x for x in addon.findall("./requires/import") if x.attrib.get("addon")=="xbmc.gui"]
imports=addon.findall("./requires/import")
require(len(imports)==1 and len(gui)==1 and gui[0].attrib.get("version")==EXPECTED_GUI,
        f"Expected exactly the required xbmc.gui {EXPECTED_GUI} dependency; do not add unused dependencies")
require(gui[0].attrib.get("optional","false")!="true","xbmc.gui must be a required dependency")
res=addon.findall("./extension[@point='xbmc.gui.skin']/res")
require(len(res)==1 and res[0].attrib.get("folder")=="1080i","Invalid default resolution")

metadata=addon.find("./extension[@point='xbmc.addon.metadata']")
require(metadata is not None,"Missing Kodi add-on metadata extension")
require(metadata.find("summary[@lang='en_GB']") is not None,"Missing required en_GB summary")
require(metadata.find("description[@lang='en_GB']") is not None,"Missing required en_GB description")
assets=metadata.find("assets")
require(assets is not None and assets.findtext("icon")=="icon.png","Manifest must declare the add-on icon")
require(assets.findtext("fanart")=="fanart.jpg","Manifest must declare the add-on fanart")

icon_path=SRC/"icon.png"
with Image.open(icon_path) as icon:
    require(icon.size==(512,512),f"Icon must be 512x512, got {icon.size}")
    require("A" not in icon.getbands() and "transparency" not in icon.info,
            "Icon must have an opaque background (no alpha/transparency)")

font_root=ET.parse(SRC/"1080i/Font.xml").getroot()
font_map={node.findtext("name"):node.findtext("filename") for node in font_root.findall("./fontset/font")}
require("font13" in font_map,"The Kodi-required font13 definition is missing")
require(font_map["font13"]=="NotoSans-Regular.ttf","font13 must use Kodi's bundled NotoSans font")

color_root=ET.parse(SRC/"colors/defaults.xml").getroot()
color_map={node.attrib.get("name"):((node.text or "").strip()) for node in color_root.findall("color")}
required_colors={
    "primary_background","secondary_background","dialog_tint","dialog_header_tint",
    "background","bg_image","bg_overlay","black","white","grey","blue","red",
    "button_focus","button_alt_focus","text_shadow","border_alpha","disabled",
    "selected","invalid","text","text_focus","text_secondary","text_disabled","text_selected",
}
missing=required_colors-set(color_map)
require(not missing,f"Missing standard Kodi colors: {', '.join(sorted(missing))}")
for name,value in color_map.items():
    if name in required_colors:
        require(re.fullmatch(r"[0-9A-Fa-f]{8}",value) is not None,f"Invalid AARRGGBB color for {name}: {value}")

settings_root=ET.parse(SRC/"1080i/Settings.xml").getroot()
for button in settings_root.findall(".//control[@type='button']"):
    require(button.findtext("textcolor")=="FFF5F8FF","A settings button has no explicit readable text color")
    require(button.findtext("focusedcolor")=="FFFFFFFF","A settings button has no explicit focus text color")

home_text=(SRC/"1080i/Home.xml").read_text(encoding="utf-8")
includes_text=(SRC/"1080i/Includes.xml").read_text(encoding="utf-8")
movies_text=(SRC/"1080i/Movies.xml").read_text(encoding="utf-8")
shows_text=(SRC/"1080i/TVShows.xml").read_text(encoding="utf-8")
required_home=[
    "Container(100).ListItem(0).Label",
    "Container(100).ListItem(0).Plot",
    "PlayMedia($INFO[Container(100).ListItem(0).FileNameAndPath])",
    "videodb://recentlyaddedmovies/",
    "videodb://inprogressmovies/",
]
for item in required_home:
    require(item in home_text,f"Home is missing dynamic library feature: {item}")
require("Container(100).ListItem(0).Art(fanart)" in includes_text,
        "The shared feature artwork include has no dynamic Kodi library art")
for path,text in (("Movies.xml",movies_text),("TVShows.xml",shows_text)):
    require("<include>VisocinevsFeatureArtwork</include>" in text,
            f"{path} is missing the shared dynamic hero artwork include")
    require("Container(100).ListItem(0).Plot" in text,f"{path} has no dynamic synopsis")
    require("videodb://" in text,f"{path} has no Kodi library content path")
for item in ("VideoLibrary.Search","ActivateWindow(FavouritesBrowser)","ActivateWindow(Profiles)","ActivateWindow(Games)"):
    require(item in includes_text,f"Navigation action missing: {item}")

xml_files=sorted(SRC.rglob("*.xml"))
require(len(xml_files)>=10,"Source tree is missing XML windows")
for path in xml_files:
    ET.parse(path)
    print("XML OK:",path.relative_to(ROOT))

for path in (SRC/"fanart.jpg",SRC/"media/background.png",SRC/"media/hero_art.jpg",
             SRC/"media/hero_fade.png",SRC/"media/vignette.png",SRC/"media/poster_fallback.jpg"):
    require(path.is_file(),f"Missing generated art: {path.relative_to(ROOT)}")

package=DIST/f"{ADDON_ID}.zip"
require(package.is_file(),"Missing Visocinevs ZIP")
with zipfile.ZipFile(package) as z:
    require(z.testzip() is None,"Corrupt Visocinevs ZIP")
    names=[n for n in z.namelist() if not n.endswith("/")]
    require({PurePosixPath(n).parts[0] for n in names}=={ADDON_ID},"ZIP root must be skin.visocinevs/")
    require(f"{ADDON_ID}/addon.xml" in names and f"{ADDON_ID}/1080i/Home.xml" in names,
            "ZIP is missing required Kodi skin files")
    require(z.read(f"{ADDON_ID}/icon.png")==icon_path.read_bytes(),
            "The ZIP does not contain the supplied 512x512 VS icon")
    packaged=ET.fromstring(z.read(f"{ADDON_ID}/addon.xml"))
    require(packaged.attrib.get("id")==ADDON_ID and packaged.attrib.get("version")==version,
            "Packaged manifest differs from source manifest")
    packaged_requires=packaged.findall("./requires/import")
    require(len(packaged_requires)==1 and packaged_requires[0].attrib.get("addon")=="xbmc.gui"
            and packaged_requires[0].attrib.get("version")==EXPECTED_GUI,
            "Packaged dependency manifest is incorrect")
    for name in names:
        if name.endswith(".xml"):
            root=ET.fromstring(z.read(name))
            for node in root.iter():
                if node.tag in ("texture","fallback") and node.text:
                    value=node.text.strip()
                    prefix="special://skin/"
                    if value.startswith(prefix):
                        rel=value[len(prefix):]
                        require(f"{ADDON_ID}/{rel}" in names,f"Texture path not packaged: {value}")
    for path in xml_files:
        rel=f"{ADDON_ID}/{path.relative_to(SRC).as_posix()}"
        require(rel in names,f"ZIP is missing {rel}")

sidecar=Path(str(package)+".md5")
require(sidecar.is_file() and sidecar.read_text().strip()==md5(package),"Invalid dist MD5")
published_dir=OMEGA/ADDON_ID
published=published_dir/f"{ADDON_ID}-{version}.zip"
require(published.is_file() and published.read_bytes()==package.read_bytes(),"Published ZIP mismatch")
published_md5=Path(str(published)+".md5")
require(published_md5.is_file() and published_md5.read_text().strip()==md5(published),"Invalid published ZIP MD5")
for name in ("addon.xml","icon.png","fanart.jpg"):
    require((published_dir/name).is_file(),f"Missing published metadata: {name}")
require((published_dir/"icon.png").read_bytes()==icon_path.read_bytes(),
        "Repository catalog artwork differs from the source icon")

feed_path=OMEGA/"addons.xml"
feed=ET.parse(feed_path).getroot()
entry=next((x for x in feed.findall("addon") if x.attrib.get("id")==ADDON_ID),None)
require(entry is not None and entry.attrib.get("version")==version,"Visocinevs missing from Kodi feed")
feed_imports=entry.findall("./requires/import")
require(len(feed_imports)==1 and feed_imports[0].attrib.get("addon")=="xbmc.gui"
        and feed_imports[0].attrib.get("version")==EXPECTED_GUI,
        "Kodi repository feed does not publish the required xbmc.gui dependency")
feed_md5=Path(str(feed_path)+".md5")
require(feed_md5.is_file() and feed_md5.read_text().strip()==md5(feed_path),"Invalid feed MD5")
print(f"Visocinevs {version} validated: icon, metadata languages, required dependency, XML, dynamic screens, ZIP, feed and checksums")
