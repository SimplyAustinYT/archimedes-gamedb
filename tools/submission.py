"""Turns an approved layout submission (an issue whose body holds the shared
layout as a ```json block) into an entry in games/.

    python3 tools/submission.py <issue-body-file> <issue-number>

A layout for a game already in the database replaces that entry's pad layout
and is credited to the submission; a new game gets a new entry recognised by
its title. Only the controls are taken: the shared format can't carry
anything else."""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from schema import shared_layout_problems, entry_problems

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def slug(title):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", title.lower())).strip("-")[:64] or "game"


def main():
    body = open(sys.argv[1], encoding="utf-8").read()
    number = sys.argv[2]
    m = re.search(r"```json\s*(\{.*?\})\s*```", body, re.S)
    if not m:
        sys.exit("No ```json block with a layout was found in the submission.")
    layout = json.loads(m.group(1))
    problems = shared_layout_problems(layout)
    if problems:
        sys.exit("The layout isn't valid: " + "; ".join(problems))

    gid = layout.get("game_id") or slug(layout["title"])
    path = os.path.join(ROOT, "games", gid + ".json")
    source = {"what": "Community layout, submission #%s (reviewed)" % number,
              "url": "https://github.com/SimplyAustinYT/archimedes-gamedb/issues/%s" % number}
    if os.path.exists(path):
        entry = json.load(open(path, encoding="utf-8"))
        entry["pad"] = layout["pad"]
        entry["sources"] = [s for s in entry.get("sources", []) if not s.get("what", "").startswith("Community layout")]
        entry["sources"].append(source)
        if entry.get("status") == "unverified":
            entry["status"] = "tested"
    else:
        entry = {
            "id": gid, "title": layout["title"], "aliases": [],
            "input": {"keyboard": True, "mouse": True, "joystick": []},
            "controls": [], "pad": layout["pad"],
            "match": {"disc_apps": [], "dumps": []},
            "notes": "", "sources": [source], "status": "tested",
        }
    problems = entry_problems(entry, gid + ".json")
    if problems:
        sys.exit("The resulting entry isn't valid: " + "; ".join(problems))
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(entry, indent=2, ensure_ascii=False) + "\n")
    print(gid)


if __name__ == "__main__":
    main()
