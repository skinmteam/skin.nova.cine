#!/usr/bin/env python3
"""Validate NOVA Repository routing and Nexus/Omega Visocinevs TMDb feeds."""
from pathlib import Path, PurePosixPath
import hashlib
import xml.etree.ElementTree as ET
import zipfile

ROOT=Path(__file__).resolve().parents[1]
DIST=ROOT/"dist"
REPO_ID="repository.nova"
SKIN_ID="skin.nova"
VISO_ID="skin.visocinevs"
REPO_VERSION="1.0.4"
VISO_VERSION="1.0.6"
TMDB_IMPORTS=[
    ("metadata.themoviedb.org.python","3.3.0"),
    ("metadata.tvshows.themoviedb.org.python","1.7.14"),
]
BRANCHES={
    "nexus":{"min":"20.0.0","max":"20.99.999","gui":"5.16.0"},
    "omega":{"min":"21.0.0","max":None,"gui":"5.17.0"},
}
RAW="https://raw.githubusercontent.com/skinmteam/skin.nova.cine/main"


def require(ok,message):
    if not ok:
        raise SystemExit(message)


def md5(path):
    return hashlib.md5(path.read_bytes()).hexdigest()


def deps(root):
    return [(x.attrib.get("addon"),x.attrib.get("version")) for x in root.findall("./requires/import")]


def expected_visocinevs_dependencies(gui):
    return [("xbmc.gui",gui),*TMDB_IMPORTS]


repo_root=ET.parse(ROOT/REPO_ID/"addon.xml").getroot()
skin_root=ET.parse(ROOT/"addon.xml").getroot()
require(repo_root.attrib.get("id")==REPO_ID and repo_root.attrib.get("version")==REPO_VERSION,
        "Invalid NOVA Repository manifest/version")
require(skin_root.attrib.get("id")==SKIN_ID,"Unexpected NOVA skin ID")
require(deps(repo_root)==[("xbmc.addon","12.0.0")],"NOVA Repository must require xbmc.addon 12.0.0")
require(deps(skin_root)==[("xbmc.gui","5.16.0")],"NOVA skin must require xbmc.gui 5.16.0")
repo_ext=repo_root.find("./extension[@point='xbmc.addon.repository']")
require(repo_ext is not None,"Missing repository extension")
dirs=repo_ext.findall("dir")
require(len(dirs)==2,"NOVA Repository must provide separate Nexus and Omega/Piers catalogues")

expected={
    "nexus":{
      "minversion":"20.0.0","maxversion":"20.99.999",
      "info":f"{RAW}/nexus/addons.xml","checksum":f"{RAW}/nexus/addons.xml.md5",
      "datadir":f"{RAW}/nexus/"
    },
    "omega":{
      "minversion":"21.0.0","maxversion":None,
      "info":f"{RAW}/omega/addons.xml","checksum":f"{RAW}/omega/addons.xml.md5",
      "datadir":f"{RAW}/omega/"
    }
}
for node in dirs:
    key="nexus" if "maxversion" in node.attrib else "omega"
    conf=expected[key]
    require(node.attrib.get("minversion")==conf["minversion"],f"Incorrect {key} minversion")
    require(node.attrib.get("maxversion")==conf["maxversion"],f"Incorrect {key} maxversion")
    for tag in ("info","checksum","datadir"):
        require((node.findtext(tag) or "").strip()==conf[tag],f"Incorrect {key} {tag} URL")
    require(node.find("datadir").attrib.get("zip")=="true",f"{key} datadir must use ZIP packages")


def check_zip(path,addon_id,version,dependency=None,expected_imports=None):
    require(path.is_file(),f"Missing package {path}")
    with zipfile.ZipFile(path) as z:
        require(z.testzip() is None,f"Corrupt package {path}")
        names=[n for n in z.namelist() if not n.endswith("/")]
        require({PurePosixPath(n).parts[0] for n in names}=={addon_id},
                f"Wrong ZIP root in {path.name}")
        xml_name=f"{addon_id}/addon.xml"
        require(xml_name in names,f"Missing {xml_name}")
        root=ET.fromstring(z.read(xml_name))
        require(root.attrib.get("id")==addon_id and root.attrib.get("version")==version,
                f"Manifest mismatch in {path.name}")
        actual_imports=deps(root)
        if expected_imports is not None:
            require(actual_imports==expected_imports,
                    f"Wrong dependency list in {path.name}: {actual_imports}")
        elif dependency:
            imported=root.find("./requires/import[@addon='xbmc.gui']")
            require(imported is not None and imported.attrib.get("version")==dependency,
                    f"Wrong xbmc.gui dependency in {path.name}")
    sidecar=Path(str(path)+".md5")
    require(sidecar.is_file() and sidecar.read_text().strip()==md5(path),f"Invalid MD5 for {path}")


def validate_branch(name,gui):
    directory=ROOT/name
    feed_path=directory/"addons.xml"
    feed_md5=Path(str(feed_path)+".md5")
    require(feed_path.is_file() and feed_md5.is_file(),f"Missing {name} feed/checksum")
    require(feed_md5.read_text().strip()==md5(feed_path),f"Invalid {name} feed MD5")
    feed=ET.parse(feed_path).getroot()
    entries={x.attrib.get("id"):x for x in feed.findall("addon")}
    require(set(entries)=={REPO_ID,SKIN_ID,VISO_ID},
            f"{name} feed must list repository.nova, skin.nova and Visocinevs")
    for addon_id in (REPO_ID,SKIN_ID):
        target=directory/addon_id
        version=entries[addon_id].attrib.get("version")
        require(version is not None,f"Missing {addon_id} version in {name} feed")
        for file_name in ("addon.xml","icon.png","fanart.jpg"):
            require((target/file_name).is_file(),f"Missing {name}/{addon_id}/{file_name}")
        check_zip(target/f"{addon_id}-{version}.zip",addon_id,version,
                  "5.16.0" if addon_id==SKIN_ID else None)

    viso=entries[VISO_ID]
    require(viso.attrib.get("version")==VISO_VERSION,
            f"Wrong Visocinevs version in {name} feed")
    required=expected_visocinevs_dependencies(gui)
    require(deps(viso)==required,
            f"{name} feed must declare xbmc.gui plus the Team Kodi TMDb movie and TV scrapers")
    target=directory/VISO_ID
    for file_name in ("addon.xml","icon.png","fanart.jpg",f"changelog-{VISO_VERSION}.txt"):
        require((target/file_name).is_file(),f"Missing {name}/skin.visocinevs/{file_name}")
    check_zip(target/f"{VISO_ID}-{VISO_VERSION}.zip",VISO_ID,VISO_VERSION,
              expected_imports=required)
    # The scrapers are resolved from Kodi's official repository; they must
    # not be duplicated in this private repository's catalogue or package set.
    for scraper_id,_ in TMDB_IMPORTS:
        require(scraper_id not in entries,
                f"{scraper_id} must be obtained from Kodi's official add-on repository, not copied into NOVA")
    repo_manifest=ET.parse(target/"../repository.nova"/"addon.xml").getroot()
    require(repo_manifest.attrib.get("version")==REPO_VERSION,"Repository manifest/version mismatch")


bootstrap=DIST/f"{REPO_ID}-{REPO_VERSION}.zip"
check_zip(bootstrap,REPO_ID,REPO_VERSION)
check_zip(ROOT/REPO_ID/bootstrap.name,REPO_ID,REPO_VERSION)
require((ROOT/REPO_ID/bootstrap.name).read_bytes()==bootstrap.read_bytes(),
        "Repository bootstrap ZIP is not synchronized")
index=ROOT/REPO_ID/"index.html"
require(index.is_file() and bootstrap.name in index.read_text(encoding="utf-8"),
        "Repository landing page must link to the current bootstrap ZIP")

for branch in BRANCHES:
    validate_branch(branch,BRANCHES[branch]["gui"])
    repo_entry=ET.parse(ROOT/branch/"addons.xml").getroot()
    repo_addon=next(x for x in repo_entry.findall("addon") if x.attrib.get("id")==REPO_ID)
    require(repo_addon.attrib.get("version")==REPO_VERSION,
            f"{branch} feed repository version mismatch")
    check_zip(ROOT/branch/REPO_ID/f"{REPO_ID}-{REPO_VERSION}.zip",REPO_ID,REPO_VERSION)

print("NOVA Repository 1.0.4 validated: Nexus/Omega/Piers feeds, Visocinevs 1.0.6, TMDb movie+TV imports, packages and MD5")
