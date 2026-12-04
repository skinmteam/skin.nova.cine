from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
import math, zipfile

ROOT = Path(__file__).resolve().parents[1]
MEDIA = ROOT / "media"
MEDIA.mkdir(exist_ok=True)
DIST = ROOT / "dist"
DIST.mkdir(exist_ok=True)
W, H = 960, 540  # render soft artwork at half-HD; upscale on export for faster CI

# NOVA original, abstract cinematic artwork — no service logos or title key art.
base = Image.new("RGB", (W, H))
pixels = base.load()
for y in range(H):
    for x in range(W):
        gx = max(0.0, 1.0 - math.sqrt(((x - 1450) / 1150) ** 2 + ((y - 270) / 850) ** 2))
        left = max(0.0, 1.0 - math.sqrt(((x - 180) / 1000) ** 2 + ((y - 800) / 900) ** 2))
        pixels[x, y] = (
            min(255, int(5 + 14 * gx + 3 * left)),
            min(255, int(8 + 26 * gx + 5 * left)),
            min(255, int(18 + 65 * gx + 18 * left)),
        )
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
g = ImageDraw.Draw(glow)
g.ellipse((920, -320, 2200, 920), fill=(68, 190, 190, 72))
g.ellipse((1180, 110, 2040, 1000), fill=(105, 65, 210, 65))
g.polygon([(1050, 1080), (1650, 180), (1920, 0), (1920, 1080)], fill=(20, 100, 150, 40))
base = Image.alpha_composite(base.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(115)))
base.convert("RGB").resize((1920, 1080), Image.Resampling.LANCZOS).save(MEDIA / "background.png")

# Soft dark vignette and text-safe left gradient for the home hero.
v = Image.new("RGBA", (W, H), (0, 0, 0, 0))
vp = v.load()
for y in range(H):
    for x in range(W):
        edge = min(x / 680, (W - x) / 420, y / 300, (H - y) / 220)
        alpha = int(150 * max(0, min(1, 1 - edge)))
        left = int(190 * max(0, 1 - x / 1450))
        vp[x, y] = (2, 5, 12, max(alpha, left))
v.resize((1920, 1080), Image.Resampling.LANCZOS).save(MEDIA / "vignette.png")

hero = Image.new("RGBA", (W, H), (0, 0, 0, 0))
hd = ImageDraw.Draw(hero)
hd.ellipse((1030, 100, 1930, 1020), fill=(55, 210, 190, 75))
hd.ellipse((1280, 30, 2050, 780), fill=(130, 80, 235, 100))
hd.polygon([(980, 1080), (1470, 180), (1920, 0), (1920, 1080)], fill=(24, 36, 80, 190))
hero = hero.filter(ImageFilter.GaussianBlur(70))
hero.resize((1920, 1080), Image.Resampling.LANCZOS).save(MEDIA / "hero_art.png")

fade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
fp = fade.load()
for y in range(H):
    for x in range(W):
        alpha = int(240 * max(0, 1 - x / 1500))
        fp[x, y] = (5, 8, 17, alpha)
fade.resize((1920, 1080), Image.Resampling.LANCZOS).save(MEDIA / "hero_fade.png")

palette = [(112, 68, 210), (25, 148, 170), (196, 70, 105), (54, 92, 176), (190, 115, 48), (50, 165, 130)]
for index, color in enumerate(palette, 1):
    poster = Image.new("RGB", (500, 750), (7, 10, 24))
    art = Image.new("RGBA", poster.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(art)
    d.ellipse((70 + index * 8, 55, 530, 540), fill=(*color, 190))
    d.polygon([(0, 430), (500, 260), (500, 750), (0, 750)], fill=(5, 8, 18, 210))
    d.arc((40, 120, 460, 650), 195, 345, fill=(220, 245, 245, 140), width=7)
    poster = Image.alpha_composite(poster.convert("RGBA"), art.filter(ImageFilter.GaussianBlur(30)))
    draw = ImageDraw.Draw(poster)
    draw.rectangle((14, 14, 486, 736), outline=(120, 225, 215, 180), width=3)
    draw.text((28, 680), f"NOVA  /  ORIGINAL ART {index:02d}", fill=(238, 244, 250, 255))
    poster.convert("RGB").save(MEDIA / f"poster{index:02d}.jpg", quality=90)

icon = Image.new("RGBA", (512, 512), (6, 9, 20, 255))
idraw = ImageDraw.Draw(icon)
idraw.rounded_rectangle((32, 32, 480, 480), radius=112, fill=(17, 42, 54), outline=(102, 230, 213), width=14)
idraw.text((126, 155), "N", fill=(226, 250, 247), stroke_width=5, stroke_fill=(55, 170, 165))
icon.save(ROOT / "icon.png")
base.resize((1280, 720)).convert("RGB").save(ROOT / "fanart.jpg", quality=91)

# Kodi installable archive: the addon folder is the ZIP's top-level directory.
archive = DIST / "skin.nova.zip"
addon_id = "skin.nova"
include = ["addon.xml", "icon.png", "fanart.jpg", "LICENSE.txt", "README.md", "changelog.txt", "1080i", "colors", "media", "resources"]
with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED, compresslevel=8) as z:
    for entry in include:
        path = ROOT / entry
        if path.is_file():
            z.write(path, (Path(addon_id) / entry).as_posix())
        elif path.is_dir():
            for file in sorted(path.rglob("*")):
                if file.is_file():
                    relative = file.relative_to(ROOT)
                    z.write(file, (Path(addon_id) / relative).as_posix())
print(f"Created {archive} ({archive.stat().st_size} bytes)")
