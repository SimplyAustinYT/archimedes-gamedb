"""Checks every entry in games/ and builds dist/archimedes-games.json.

    python3 tools/build.py                 # check and build (release 0)
    python3 tools/build.py --release 42    # build a numbered release (CI)
    python3 tools/build.py --check         # check only
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from schema import entry_problems

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAMES = os.path.join(ROOT, "games")
OUT = os.path.join(ROOT, "dist", "archimedes-games.json")


TEMPLATES = os.path.join(ROOT, "templates")


def expand_template(entry):
    """A pad can start from a template ("template": "point-and-click") and
    change only what differs; the built database has the full pad."""
    pad = entry.get("pad")
    if not isinstance(pad, dict) or "template" not in pad:
        return None
    name = pad.pop("template")
    path = os.path.join(TEMPLATES, "%s.json" % name)
    if not isinstance(name, str) or not os.path.isfile(path):
        return "unknown template %r" % name
    with open(path, encoding="utf-8") as f:
        merged = dict(json.load(f)["pad"])
    merged.update(pad)
    entry["pad"] = merged
    return None


def load_games():
    games, bad = [], False
    for name in sorted(os.listdir(GAMES)):
        if not name.endswith(".json"):
            continue
        try:
            with open(os.path.join(GAMES, name), encoding="utf-8") as f:
                entry = json.load(f)
        except (OSError, json.JSONDecodeError) as e:
            print("%s: %s" % (name, e))
            bad = True
            continue
        problem = expand_template(entry)
        if problem:
            print("%s: %s" % (name, problem))
            bad = True
            continue
        for msg in entry_problems(entry, name):
            print("%s: %s" % (name, msg))
            bad = True
        games.append(entry)
    ids = [g.get("id") for g in games]
    for gid in sorted(set(i for i in ids if ids.count(i) > 1)):
        print("duplicate id %s" % gid)
        bad = True
    return games, bad


def main():
    release = 0
    if "--release" in sys.argv:
        release = int(sys.argv[sys.argv.index("--release") + 1])
    games, bad = load_games()
    if bad:
        sys.exit(1)
    if "--check" in sys.argv:
        print("OK: %d games" % len(games))
        return
    combined = {
        "format": "archimedes-game-db",
        "version": 1,
        "release": release,
        "description": "Acorn Archimedes software (games first, also demos, applications, educational titles, magazine and system discs): how to recognise them, what they are, their original controls, "
                       "a suggested game-controller layout and how to start them.",
        "notice": "Controls settings only, provided as is without warranty; use at your own risk.",
        "licence": "CC0-1.0",
        "homepage": "https://github.com/SimplyAustinYT/archimedes-gamedb",
        "games": games,
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(combined, indent=1, ensure_ascii=False) + "\n")
    print("Wrote dist/archimedes-games.json: release %d, %d games" % (release, len(games)))


if __name__ == "__main__":
    main()
