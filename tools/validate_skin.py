#!/usr/bin/env python3
"""Structural smoke checks for the NOVA Kodi skin and distributable ZIP."""
from pathlib import Path
import xml.etree.ElementTree as ET
import zipfile

root = Path(__file__).resolve().parents[1]
for path in sorted(root.glob("1080i/*.xml")) + sorted(root.glob("colors/*.xml")) + [root / "addon.xml"]:
    ET.parse(path)
    print("XML OK:", path.relative_to(root))

archive = root / "dist" / "skin.nova.zip"
with zipfile.ZipFile(archive) as z:
    names = set(z.namelist())
    corrupt = z.testzip()
    if corrupt:
        raise SystemExit(f"Corrupt ZIP member: {corrupt}")
    needed = {"addon.xml", "1080i/Home.xml", "1080i/Includes.xml", "1080i/Font.xml",
              "media/background.png", "media/vignette.png", "media/hero_art.png",
              "media/hero_fade.png", "icon.png", "fanart.jpg"}
    missing = sorted(needed - names)
    if missing:
        raise SystemExit("Missing ZIP entries: " + ", ".join(missing))
    addon = ET.fromstring(z.read("addon.xml"))
    if addon.attrib.get("id") != "skin.nova":
        raise SystemExit("Unexpected add-on ID in ZIP root")
    print(f"ZIP OK: {archive.stat().st_size} bytes; {len(names)} files")
