#!/usr/bin/env python3
"""Build the Visocinevs add-on package for Kodi Nexus, Omega and Piers."""
from pathlib import Path
import hashlib
import math
import xml.etree.ElementTree as ET
import zipfile
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "visocinevs"
MEDIA = SRC / "media"
DIST = ROOT / "dist"
MEDIA.mkdir(parents=True, exist_ok=True)
DIST.mkdir(parents=True, exist_ok=True)

addon = ET.parse(SRC / "addon.xml").getroot()
addon_id, version = addon.attrib.get("id"), addon.attrib.get("version")
if addon_id != "skin.visocinevs" or not version:
    raise SystemExit("Invalid Visocinevs addon.xml")
res = addon.find("./extension[@point='xbmc.gui.skin']/res[@default='true']")
if res is None or res.attrib.get("folder") != "1080i" or not (SRC / "1080i/Home.xml").is_file():
    raise SystemExit("Missing 1080i skin entry point")

# Preserve the supplied VS artwork. Never replace it with generated initials.
icon_path = SRC / "icon.png"
if not icon_path.is_file():
    raise SystemExit("Missing supplied Visocinevs icon.png")
with Image.open(icon_path) as icon:
    if icon.size != (512, 512):
        raise SystemExit(f"Visocinevs icon must be 512x512, got {icon.size}")
    if "A" in icon.getbands() or "transparency" in icon.info:
        raise SystemExit("Visocinevs icon must use an opaque background")

W, H = 1920, 1080
background = Image.new("RGB", (W,H))
p = background.load()
for y in range(H):
    for x in range(W):
        g = max(0.0, 1.0-math.sqrt(((x-1510)/1050)**2+((y-300)/720)**2))
        p[x,y] = (int(3+3*g), int(6+24*g), int(15+77*g))
background.save(MEDIA/"background.png", optimize=True)

hero = Image.new("RGBA",(W,H),(4,7,20,255))
hd = ImageDraw.Draw(hero)
hd.ellipse((1020,-300,2050,780), fill=(0,95,255,115))
hd.ellipse((1240,0,1900,650), fill=(15,175,255,72))
hd.arc((990,-320,2080,820),205,340,fill=(100,205,255,210),width=10)
hd.polygon([(1150,1080),(1610,150),(1920,0),(1920,1080)],fill=(0,36,110,185))
hero = hero.filter(ImageFilter.GaussianBlur(48))
hero.convert("RGB").save(MEDIA/"hero_art.jpg",quality=88,optimize=True)

fade = Image.new("RGBA",(W,H),(0,0,0,0))
fp=fade.load()
for y in range(H):
    for x in range(W):
        fp[x,y]=(2,4,12,int(238*max(0,1-x/1460)))
fade.save(MEDIA/"hero_fade.png",optimize=True)

vignette=Image.new("RGBA",(W,H),(0,0,0,0))
vp=vignette.load()
for y in range(H):
    for x in range(W):
        edge=min(x/470,(W-x)/470,y/300,(H-y)/300)
        vp[x,y]=(0,0,0,int(118*max(0,min(1,1-edge))))
vignette.save(MEDIA/"vignette.png",optimize=True)

poster=Image.new("RGB",(500,750),(5,10,24))
pd=ImageDraw.Draw(poster)
pd.ellipse((170,-20,620,520),fill=(5,65,145))
pd.rounded_rectangle((28,28,472,722),radius=22,outline=(20,142,255),width=5)
pd.arc((85,130,430,570),205,345,fill=(135,205,255),width=8)
poster.save(MEDIA/"poster_fallback.jpg",quality=90,optimize=True)
background.resize((1280,720),Image.Resampling.LANCZOS).save(SRC/"fanart.jpg",quality=90,optimize=True)


def write_md5(path: Path) -> None:
    digest = hashlib.md5(path.read_bytes()).hexdigest()
    Path(str(path) + ".md5").write_text(digest, encoding="ascii")


def addon_xml_for(gui_version: str) -> bytes:
    root = ET.parse(SRC / "addon.xml").getroot()
    imports = root.findall("./requires/import")
    if len(imports) != 1 or imports[0].attrib.get("addon") != "xbmc.gui":
        raise SystemExit("Visocinevs must declare exactly one xbmc.gui dependency")
    imports[0].set("version", gui_version)
    ET.indent(root, space="  ")
    return ET.tostring(root, encoding="UTF-8", xml_declaration=True)


def build_package(destination: Path, gui_version: str) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    manifest = addon_xml_for(gui_version)
    with zipfile.ZipFile(destination, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for path in sorted(SRC.rglob("*")):
            if not path.is_file():
                continue
            relative = (Path(addon_id) / path.relative_to(SRC)).as_posix()
            if path == SRC / "addon.xml":
                z.writestr(relative, manifest)
            else:
                z.write(path, relative)
    with zipfile.ZipFile(destination) as z:
        if z.testzip() is not None:
            raise SystemExit(f"Corrupt Visocinevs ZIP: {destination}")
        if f"{addon_id}/addon.xml" not in z.namelist():
            raise SystemExit(f"Package is missing addon.xml: {destination}")
        packaged = ET.fromstring(z.read(f"{addon_id}/addon.xml"))
        imported = packaged.find("./requires/import[@addon='xbmc.gui']")
        if packaged.attrib.get("version") != version or imported is None or imported.attrib.get("version") != gui_version:
            raise SystemExit(f"Wrong version or GUI dependency in {destination}")
        if z.read(f"{addon_id}/icon.png") != icon_path.read_bytes():
            raise SystemExit(f"Supplied VS icon was not included unchanged in {destination}")
    write_md5(destination)
    print(f"Built {destination} ({destination.stat().st_size} bytes), xbmc.gui {gui_version}")


# One package per compatible Kodi release feed:
# Nexus 20 = xbmc.gui 5.16.0; Omega 21 and Piers 22 = xbmc.gui 5.17.0.
build_package(DIST / "nexus" / f"{addon_id}.zip", "5.16.0")
build_package(DIST / f"{addon_id}.zip", "5.17.0")
