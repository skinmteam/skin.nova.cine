#!/usr/bin/env python3
"""Validate Visocinevs XML, package root, texture references, feed and checksums."""
from pathlib import Path, PurePosixPath
import hashlib
import xml.etree.ElementTree as ET
import zipfile

ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/"visocinevs"
DIST=ROOT/"dist"
OMEGA=ROOT/"omega"
ADDON_ID="skin.visocinevs"

def require(ok,message):
    if not ok:
        raise SystemExit(message)

def md5(path):
    return hashlib.md5(path.read_bytes()).hexdigest()

addon=ET.parse(SRC/"addon.xml").getroot()
version=addon.attrib.get("version","")
require(addon.attrib.get("id")==ADDON_ID and version=="1.0.0","Invalid Visocinevs manifest")
gui=[x for x in addon.findall("./requires/import") if x.attrib.get("addon")=="xbmc.gui"]
require(len(gui)==1 and gui[0].attrib.get("version")=="5.16.0","Expected xbmc.gui 5.16.0")
res=addon.findall("./extension[@point='xbmc.gui.skin']/res")
require(len(res)==1 and res[0].attrib.get("folder")=="1080i","Invalid default resolution")

xml_files=sorted(SRC.rglob("*.xml"))
require(len(xml_files)>=10,"Source tree is missing XML windows")
for path in xml_files:
    ET.parse(path)
    print("XML OK:",path.relative_to(ROOT))

for path in (SRC/"icon.png",SRC/"fanart.jpg",SRC/"media/background.png",SRC/"media/hero_art.jpg",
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
    packaged=ET.fromstring(z.read(f"{ADDON_ID}/addon.xml"))
    require(packaged.attrib.get("id")==ADDON_ID and packaged.attrib.get("version")==version,
            "Packaged manifest differs from source manifest")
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

feed_path=OMEGA/"addons.xml"
feed=ET.parse(feed_path).getroot()
entry=next((x for x in feed.findall("addon") if x.attrib.get("id")==ADDON_ID),None)
require(entry is not None and entry.attrib.get("version")==version,"Visocinevs missing from Kodi feed")
feed_md5=OMEGA/"addons.xml.md5"
require(feed_md5.is_file() and feed_md5.read_text().strip()==md5(feed_path),"Invalid feed MD5")
print(f"Visocinevs {version} validated: {len(xml_files)} XML files, ZIP, art, feed and checksums")
