from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
import math, random, zipfile

ROOT=Path(__file__).resolve().parents[1]
MEDIA=ROOT/"media"; MEDIA.mkdir(exist_ok=True)
DIST=ROOT/"dist"; DIST.mkdir(exist_ok=True)
W,H=1920,1080
# Original abstract purple/indigo cinematic backdrop
im=Image.new("RGB",(W,H))
px=im.load()
for y in range(H):
    for x in range(W):
        glow=max(0,1-math.sqrt(((x-1320)/1100)**2+((y-280)/800)**2))
        px[x,y]=(int(5+20*glow),int(7+7*glow),int(18+40*glow))
draw=ImageDraw.Draw(im,"RGBA")
draw.ellipse((980,-400,2200,850),fill=(100,42,190,70))
draw.ellipse((1280,80,2050,900),fill=(28,125,180,36))
im=im.filter(ImageFilter.GaussianBlur(100))
im.save(MEDIA/"background.png")
# abstract original poster tiles; no film logos or copyrighted character art
for i in range(1,7):
    p=Image.new("RGB",(500,750),(8,10,25)); d=ImageDraw.Draw(p,"RGBA")
    c=[(116,49,200),(20,120,165),(184,65,94),(48,80,160),(130,80,35),(40,145,130)][i-1]
    d.ellipse((60+i*9,50,510,520),fill=(*c,150))
    d.polygon([(0,500),(500,300),(500,750),(0,750)],fill=(5,7,17,220))
    p=p.filter(ImageFilter.GaussianBlur(38))
    d=ImageDraw.Draw(p)
    d.rectangle((0,0,500,750),outline=(210,205,240),width=4)
    d.text((32,650),f"NOVA  /  ORIGINAL ART {i:02d}",fill=(240,238,255))
    p.save(MEDIA/f"poster{i:02d}.jpg",quality=88)
# icon and fanart
icon=Image.new("RGBA",(512,512),(7,9,20,255)); d=ImageDraw.Draw(icon)
d.rounded_rectangle((36,36,476,476),radius=110,fill=(35,18,70),outline=(142,82,240),width=12)
d.text((90,180),"N",fill=(192,145,255),stroke_width=4,stroke_fill=(93,38,174))
icon.save(ROOT/"icon.png")
im.resize((1280,720)).save(ROOT/"fanart.jpg",quality=90)
# Kodi install ZIP: addon.xml at top level for direct installation
archive=DIST/"skin.nova.zip"
include=["addon.xml","icon.png","fanart.jpg","LICENSE.txt","README.md","changelog.txt","1080i","colors","media","resources"]
with zipfile.ZipFile(archive,"w",zipfile.ZIP_DEFLATED,compresslevel=8) as z:
    for entry in include:
        p=ROOT/entry
        if p.is_file(): z.write(p,p.relative_to(ROOT).as_posix())
        elif p.is_dir():
            for f in p.rglob("*"):
                if f.is_file(): z.write(f,f.relative_to(ROOT).as_posix())
print(f"Created {archive} ({archive.stat().st_size} bytes)")
