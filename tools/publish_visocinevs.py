#!/usr/bin/env python3
"""Publish Visocinevs into the existing NOVA Kodi repository catalogue."""
from pathlib import Path
import hashlib
import shutil
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/"visocinevs"
OMEGA=ROOT/"omega"
DIST=ROOT/"dist"
addon_xml=SRC/"addon.xml"
addon=ET.parse(addon_xml).getroot()
addon_id,version=addon.attrib.get("id"),addon.attrib.get("version")
if addon_id!="skin.visocinevs" or not version:
    raise SystemExit("Invalid Visocinevs manifest")
package=DIST/f"{addon_id}.zip"
feed_path=OMEGA/"addons.xml"
if not package.is_file() or not feed_path.is_file():
    raise SystemExit("Build the package and base repository feed first")
feed=ET.parse(feed_path).getroot()
for old in list(feed.findall("addon")):
    if old.attrib.get("id")==addon_id:
        feed.remove(old)
feed.append(addon)
ET.indent(feed,space="  ")
feed_bytes=ET.tostring(feed,encoding="UTF-8",xml_declaration=True)
feed_path.write_bytes(feed_bytes)
(OMEGA/"addons.xml.md5").write_text(hashlib.md5(feed_bytes).hexdigest(),encoding="ascii")
target=OMEGA/addon_id
target.mkdir(parents=True,exist_ok=True)
for name in ("addon.xml","icon.png","fanart.jpg"):
    source=SRC/name
    if not source.is_file():
        raise SystemExit(f"Missing metadata artwork: {source}")
    shutil.copy2(source,target/name)
changelog=SRC/"changelog.txt"
if changelog.is_file():
    shutil.copy2(changelog,target/f"changelog-{version}.txt")
published=target/f"{addon_id}-{version}.zip"
shutil.copy2(package,published)
Path(str(published)+".md5").write_text(hashlib.md5(published.read_bytes()).hexdigest(),encoding="ascii")
print(f"Published {addon_id} {version} in {target}")
