"""Оновлює index.toml і pack.toml після будь-якої зміни у збірці (те саме, що робить `packwiz refresh`).

  python tools/refresh.py           перерахувати суми, вписати нові файли, викреслити видалені
  python tools/refresh.py --check   лише перевірити (це робить GitHub для кожної запропонованої зміни)

Гра звіряє кожен файл із сумою в index.toml. Якщо вони не збігаються, збірка не оновиться в жодного гравця.
"""
import hashlib, json, os, re, sys

for stream in (sys.stdout, sys.stderr):
    stream.reconfigure(encoding="utf-8", errors="replace")
PACK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX, MAIN = os.path.join(PACK, "index.toml"), os.path.join(PACK, "pack.toml")
NOT_LISTED = {"index.toml", "pack.toml", ".packwizignore", ".gitattributes"}
OWN_JARS = {"mods/2P2Rcompat-1.0.0.jar"}  # решта модів - лише посилання (*.pw.toml), самі файли сюди не кладемо


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    with open(path, "rb") as f:
        return f.read()


def pack_files():
    """Файли, які отримують гравці: усе, крім службового та записаного в .packwizignore."""
    ignored = [p.strip("/") for p in read(os.path.join(PACK, ".packwizignore")).decode("utf-8").split()]
    found = []
    for folder, dirs, names in os.walk(PACK):
        dirs[:] = [d for d in dirs if d not in (".git", "__pycache__")]
        for name in names:
            rel = os.path.relpath(os.path.join(folder, name), PACK).replace(os.sep, "/")
            if rel not in NOT_LISTED and not any(rel == p or rel.startswith(p + "/") for p in ignored):
                found.append(rel)
    return sorted(found)


def index_text(files):
    out = 'hash-format = "sha256"\n'
    for rel in files:
        out += '\n[[files]]\nfile = %s\nhash = "%s"\n' % (json.dumps(rel, ensure_ascii=False), sha256(read(os.path.join(PACK, rel))))
        if rel.endswith(".pw.toml"):
            out += "metafile = true\n"
    return out


def listed(text):
    return dict(re.findall(r'file = "((?:[^"\\]|\\.)*)"\nhash = "(\w+)"', text))


def main():
    files = pack_files()
    jars = [f for f in files if f.endswith((".jar", ".exe", ".bat", ".dll")) and f not in OWN_JARS]
    if jars:
        sys.exit("Таких файлів у збірці бути не може, мод додають посиланням (*.pw.toml): " + ", ".join(jars))
    old = read(INDEX).decode("utf-8")
    before = listed(old)
    known = [json.loads('"%s"' % name) for name in before]  # старий порядок лишається, щоб різниця була короткою
    new = index_text([f for f in known if f in set(files)] + [f for f in files if f not in known])
    after = listed(new)
    for word, names in (("новий", after.keys() - before.keys()), ("видалений", before.keys() - after.keys()),
                        ("змінений", {f for f in after.keys() & before.keys() if after[f] != before[f]})):
        for name in sorted(names):
            print("%s: %s" % (word, name))
    pack = read(MAIN).decode("utf-8")
    if before == after:
        new = old
    fixed = re.sub(r'(\[index\][^\[]*?\nhash = ")\w+(")', lambda m: m[1] + sha256(new.encode("utf-8")) + m[2], pack, count=1)
    if pack == fixed:
        print("Усе збігається, файлів:", len(files))
        return
    if "--check" in sys.argv:
        sys.exit("index.toml не відповідає файлам. Запусти: python tools/refresh.py - і додай index.toml та pack.toml до зміни.")
    with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
        f.write(new)
    with open(MAIN, "w", encoding="utf-8", newline="") as f:
        f.write(fixed)
    print("index.toml і pack.toml оновлено")


main()
