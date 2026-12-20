"""Updates the lists of files after any change in the pack (the same as `packwiz refresh`).

  python tools/refresh.py           recalculate the sums, add new files, drop deleted ones
  python tools/refresh.py --check   only check (GitHub does this for every proposed change)

The pack has two editions, made from the same files:
  standard   pack.toml + index.toml                   Nothirium, also for old graphics cards
  shaders    pack-shaders.toml + index-shaders.toml   Demonica, needs OpenGL 3.3
A file goes to both editions unless it is named in STANDARD_ONLY or SHADERS_ONLY below.

The game compares every file with its sum in the list. If they differ, the pack updates for no player at all.
"""
import hashlib, json, os, re, sys

for stream in (sys.stdout, sys.stderr):
    stream.reconfigure(encoding="utf-8", errors="replace")
PACK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOT_LISTED = {"index.toml", "pack.toml", "index-shaders.toml", "pack-shaders.toml", ".packwizignore", ".gitattributes"}
OWN_JARS = {"mods/2P2Rcompat-1.0.0.jar"}  # other mods are links only (*.pw.toml), their files are not kept here
STANDARD_ONLY = {"mods/nothirium.pw.toml", "mods/naughthirium.pw.toml", "mods/renderlib.pw.toml", "mods/entity-culling.pw.toml",
                 "config/nothirium.cfg", "config/renderlib.cfg", "config/entityculling.cfg"}
SHADERS_ONLY = ("mods/demonica.pw.toml", "shaderpacks/", "config/shaders.properties", "config/embeddium-options.json",
                "resources/iris/", "resources/actinium/", "resources/celeritas/")  # a name ending with / is a whole folder
# Files that differ between the editions. The shaders copy is made here from the standard file, never edit it by hand.
VARIANTS = "shaders-edition/"
CHANGED = {"config/Universal Tweaks - Bugfixes.cfg": (b'B:"Frustum Culling"=true', b'B:"Frustum Culling"=false')}
# the player's own choices: given once, an update never overwrites them
PRESERVED = {"config/shaders.properties", "config/embeddium-options.json", "shaderpacks/ComplementaryReimagined_r5.10.1.zip.txt"}


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    with open(path, "rb") as f:
        return f.read()


def pack_files():
    """The files players get: everything except service files and those in .packwizignore."""
    ignored = [p.strip("/") for p in read(os.path.join(PACK, ".packwizignore")).decode("utf-8").split()]
    found = []
    for folder, dirs, names in os.walk(PACK):
        dirs[:] = [d for d in dirs if d not in (".git", "__pycache__")]
        for name in names:
            rel = os.path.relpath(os.path.join(folder, name), PACK).replace(os.sep, "/")
            if rel not in NOT_LISTED and not any(rel == p or rel.startswith(p + "/") for p in ignored):
                found.append(rel)
    return sorted(found)


def edition_files(files, shaders):
    """The files of one edition, as {file in this repository: its place in the game folder}."""
    out = {}
    for rel in files:
        if rel.startswith(VARIANTS):
            continue
        if rel in STANDARD_ONLY if shaders else rel.startswith(SHADERS_ONLY):
            continue
        out[VARIANTS + rel if shaders and rel in CHANGED else rel] = rel
    return out


def index_text(files):
    out = 'hash-format = "sha256"\n'
    for rel, place in files.items():
        out += '\n[[files]]\nfile = %s\nhash = "%s"\n' % (json.dumps(rel, ensure_ascii=False), sha256(read(os.path.join(PACK, rel))))
        if place != rel:
            out += "alias = %s\n" % json.dumps(place, ensure_ascii=False)
        if rel.endswith(".pw.toml"):
            out += "metafile = true\n"
        if rel in PRESERVED:
            out += "preserve = true\n"
    return out


def listed(text):
    return dict(re.findall(r'file = "((?:[^"\\]|\\.)*)"\nhash = "(\w+)"', text))


def make_variants(check):
    """Writes the shaders copies of the files in CHANGED. Returns True if any was out of date."""
    stale = False
    for rel, (old, new) in CHANGED.items():
        data = read(os.path.join(PACK, rel))
        if data.count(old) != 1:
            sys.exit("%s: expected exactly one %s" % (rel, old.decode()))
        data, path = data.replace(old, new), os.path.join(PACK, VARIANTS, rel)
        if os.path.isfile(path) and read(path) == data:
            continue
        stale = True
        if not check:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "wb") as f:
                f.write(data)
    return stale


def update(name, files, check):
    """Brings one edition's list up to date. Returns True if it was out of date."""
    index_path, main_path = os.path.join(PACK, "index%s.toml" % name), os.path.join(PACK, "pack%s.toml" % name)
    old = read(index_path).decode("utf-8") if os.path.isfile(index_path) else ""
    before = listed(old)
    known = [json.loads('"%s"' % f) for f in before]  # the old order stays, to keep the diff short
    new = index_text({f: files[f] for f in [f for f in known if f in files] + [f for f in files if f not in known]})
    after = listed(new)
    for word, names in (("new", after.keys() - before.keys()), ("deleted", before.keys() - after.keys()),
                        ("changed", {f for f in after.keys() & before.keys() if after[f] != before[f]})):
        for f in sorted(names) if old else ():
            print("index%s.toml, %s: %s" % (name, word, f))
    pack = read(main_path).decode("utf-8")
    fixed = re.sub(r'(\[index\][^\[]*?\nhash = ")\w+(")', lambda m: m[1] + sha256(new.encode("utf-8")) + m[2], pack, count=1)
    if pack == fixed and old == new:
        return False
    if not check:
        with open(index_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(new)
        with open(main_path, "w", encoding="utf-8", newline="") as f:
            f.write(fixed)
    return True


def main():
    check = "--check" in sys.argv
    stale = make_variants(check)
    files = pack_files()
    jars = [f for f in files if f.endswith((".jar", ".exe", ".bat", ".dll")) and f not in OWN_JARS]
    if jars:
        sys.exit("Such files can't be in the pack, a mod is added as a link (*.pw.toml): " + ", ".join(jars))
    if not (check and stale):
        for name in ("", "-shaders"):
            part = edition_files(files, bool(name))
            stale = update(name, part, check) or stale
            print("%s edition, files: %d" % ("shaders" if name else "standard", len(part)))
    if not stale:
        print("Everything matches")
    elif check:
        sys.exit("The lists do not match the files. Run python tools/refresh.py and add all the files it changed to the change.")
    else:
        print("The lists are updated")


main()
