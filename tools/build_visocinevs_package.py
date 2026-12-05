#!/usr/bin/env python3
"""Render Visocinevs artwork and package the complete Kodi skin."""
from pathlib import Path
import hashlib
import math
import xml.etree.ElementTree as ET
import zipfile
from PIL import Image, ImageDraw, ImageFilter, ImageFont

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

# App-style VS monogram: electric-blue S with a white V nested over it.
N = 512
icon = Image.new("RGBA", (N, N), (3, 7, 18, 255))
pix = icon.load()
for y in range(N):
    for x in range(N):
        glow = max(0.0, 1.0 - math.sqrt(((x-365)/410)**2 + ((y-110)/410)**2))
        pix[x, y] = (3, int(7+glow*18), int(18+glow*58), 255)
font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
font_s = ImageFont.truetype(font_path, 392)
font_v = ImageFont.truetype(font_path, 266)
d = ImageDraw.Draw(icon)
d.rounded_rectangle((18,18,494,494), radius=112, outline=(20,135,255,255), width=8)
d.text((256,238), "S", font=font_s, anchor="mm", fill=(0,88,220,255),
       stroke_width=10, stroke_fill=(8,43,113,255))
d.text((256,275), "V", font=font_v, anchor="mm", fill=(246,250,255,255),
       stroke_width=7, stroke_fill=(9,76,164,255))
icon = icon.filter(ImageFilter.UnsharpMask(radius=2, percent=135, threshold=3))
icon.convert("RGB").save(SRC / "icon.png", optimize=True)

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

package = DIST / f"{addon_id}.zip"
with zipfile.ZipFile(package,"w",zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for path in sorted(SRC.rglob("*")):
        if path.is_file():
            z.write(path,(Path(addon_id)/path.relative_to(SRC)).as_posix())
with zipfile.ZipFile(package) as z:
    if z.testzip() is not None:
        raise SystemExit("The generated Visocinevs ZIP is corrupt")
    if f"{addon_id}/addon.xml" not in z.namelist():
        raise SystemExit("The package is missing addon.xml")
Path(str(package)+".md5").write_text(hashlib.md5(package.read_bytes()).hexdigest(),encoding="ascii")
print(f"Built {package} ({package.stat().st_size} bytes)")
