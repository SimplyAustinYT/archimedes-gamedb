"""Shared rules for game entries and shared layouts (see FORMAT.md)."""
import re

PAD_BUTTONS = {"a", "b", "x", "y", "start", "leftstick", "rightstick",
               "leftshoulder", "rightshoulder", "dpup", "dpdown", "dpleft", "dpright",
               "lefttrigger", "righttrigger",
               "rightstickup", "rightstickdown", "rightstickleft", "rightstickright"}
RESERVED = {"back", "guide"}  # kept by emulators for menus, keyboard and quit
PAD_SETTINGS = {"mode", "mouse_stick", "mouse_speed", "mouse_style"}
STYLES = {"pointer", "steer"}
MODES = {"keys", "rtfm", "serial_port", "a3010", "gamespad"}
STICKS = {"left", "right", "none"}
KEYS = set("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789") | {
    "'", "/", ";", ",", ".", "-", "=", "[", "]", "\\", "`", "#",
    "Space", "Return", "Escape", "Tab", "Backspace", "Delete", "Insert", "Home", "Copy",
    "PageUp", "PageDown", "Up", "Down", "Left", "Right", "Shift", "Ctrl", "Alt",
    "Right Shift", "Right Ctrl", "Right Alt", "CapsLock", "Break", "Print"} | {"F%d" % n for n in range(1, 13)} | \
    {"Keypad %d" % n for n in range(10)} | {"Keypad +", "Keypad -", "Keypad *", "Keypad /", "Keypad .", "Keypad Enter"}
ACTIONS = {"Mouse Select", "Mouse Menu", "Mouse Adjust", "Mouse Select+Adjust", "Joy Up", "Joy Down", "Joy Left", "Joy Right"} | \
          {"Joy Fire %d" % n for n in range(1, 9)}
STATUS = {"tested", "from-manual", "from-reference", "unverified"}
FAST_LOAD = {"always", "startup", "off"}
CARDS = {"pccard", "aka10", "morley_uap", "aka12", "aka16", "midimax", "lark", "ultimatecdrom",
         "aka31", "aka32", "oak_scsi", "aeh50", "aeh54", "aka05", "e200"}
MACHINES = {"a3000", "a3010", "a5000", "a5000-8mb", "a3000-ro2", "a310-arthur"}
CATEGORIES = {"game", "game-demo", "demo", "application", "utility", "educational", "magazine",
              "collection", "operating-system", "data", "blank", "unknown"}
LISTS = ["TOSEC", "No-Intro", "MAME", "Redump"]
DUMP_FLAGS = {"good", "verified", "bad", "alternate", "cracked", "hacked", "trained", "fixed", "modified",
              "pirated", "overdump", "underdump", "virus", "demo", "preview", "beta", "prototype",
              "public-domain", "freeware", "unlicensed", "unlisted", "maintainer-copy", "extra"}
TAG_RE = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
ID_RE = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
TITLE_RE = re.compile(r"[A-Za-z0-9 '!&:.,()+-]{1,80}")


def pad_problems(pad):
    p = []
    if not isinstance(pad, dict):
        return ["pad must be an object"]
    for k, v in pad.items():
        if k == "mode":
            if v not in MODES:
                p.append("pad mode must be one of " + ", ".join(sorted(MODES)))
        elif k == "mouse_stick":
            if v not in STICKS:
                p.append("mouse_stick must be left, right or none")
        elif k == "mouse_style":
            if v not in STYLES:
                p.append("mouse_style must be pointer or steer")
        elif k == "mouse_speed":
            if not isinstance(v, int) or not 1 <= v <= 10:
                p.append("mouse_speed must be a whole number from 1 to 10")
        elif k in RESERVED:
            p.append("pad button '%s' is reserved" % k)
        elif k not in PAD_BUTTONS:
            p.append("unknown pad button '%s'" % k)
        elif not isinstance(v, str) or (v not in KEYS and v not in ACTIONS and v != "none"):
            p.append("unknown key or action %r for %s" % (v, k))
        elif v.startswith("Joy ") and pad.get("mode", "keys") == "keys":
            p.append("%s is %r, a joystick action, but the layout's mode is keys" % (k, v))
    return p


# Nothing that leaves the game program goes on a button: Break resets, F12
# drops to the command line. Escape is allowed where the game's controls
# name its job and that job stays inside the game (back to the game's menu,
# back out of a screen: Moria, Wolfenstein 3D); if it quits the program
# (to the desktop or the command line), it stays off the pad.
NEVER_ON_A_BUTTON = {"Break", "F12"}
LEAVES_GAME = re.compile(r"desktop|command line|\bRISC OS\b|\breset|\b(quit|quits|exit|exits|leave|leaves)( the)? (game|program)\b|\b(quit|quits|exit|exits)$", re.I)


def hard_escape_problems(entry):
    p = []
    escape_jobs = [c.get("action", "") for c in entry.get("controls", [])
                   if isinstance(c, dict) and re.search(r"\bEscape\b", str(c.get("key", "")))]
    for name in ("pad", "pad2"):
        pad = entry.get(name) or {}
        for k, v in pad.items():
            if v in NEVER_ON_A_BUTTON:
                p.append("%s %s: %s leaves the game, so it can't be on a button" % (name, k, v))
            elif v == "Escape":
                if not escape_jobs:
                    p.append("%s %s: Escape on a button needs its in-game job in controls (and it mustn't quit)" % (name, k))
                elif any(LEAVES_GAME.search(j) for j in escape_jobs):
                    p.append("%s %s: Escape quits this game, so it can't be on a button" % (name, k))
    return p


def entry_problems(entry, filename=None):
    p = []
    required = {"id", "title", "input", "controls", "pad", "match", "sources", "status"}
    missing = required - entry.keys()
    if missing:
        p.append("missing " + ", ".join(sorted(missing)))
    gid = entry.get("id", "")
    if not isinstance(gid, str) or not ID_RE.fullmatch(gid):
        p.append("id must be lower-case words joined by hyphens")
    if filename is not None and filename != "%s.json" % gid:
        p.append("file name must be <id>.json")
    if "addon_of" in entry and (not isinstance(entry["addon_of"], str) or not ID_RE.fullmatch(entry["addon_of"]) or entry["addon_of"] == gid):
        p.append("addon_of must be the id of the game this disc adds to")
    if "install" in entry and not isinstance(entry["install"], bool) and entry["install"] != "discs":
        p.append('install must be true, false or "discs"')
    if "machine" in entry and entry["machine"] not in MACHINES:
        p.append("machine must be one of " + ", ".join(sorted(MACHINES)))
    if entry.get("pad", {}).get("mode") == "a3010" and entry.get("machine", "a3010") != "a3010":
        p.append("the a3010 joystick mode only works on the a3010 machine")
    if "card" in entry and entry["card"] not in CARDS:
        p.append("card must be one of " + ", ".join(sorted(CARDS)))
    if "sprite_kb" in entry and (not isinstance(entry["sprite_kb"], int) or not 1 <= entry["sprite_kb"] <= 4096):
        p.append("sprite_kb must be a whole number of KB from 1 to 4096")
    if "rma_kb" in entry and (not isinstance(entry["rma_kb"], int) or not 1 <= entry["rma_kb"] <= 4096):
        p.append("rma_kb must be a whole number of KB from 1 to 4096")
    if "fast_load" in entry and entry["fast_load"] not in FAST_LOAD:
        p.append("fast_load must be always, startup or off")
    req = entry.get("requires", {})
    if not isinstance(req, dict) or set(req) - {"riscos", "ram_kb", "cpu", "drives", "write_protected", "protection", "screen_mode", "monitor", "hard_disc", "needs_game", "system_modules", "resources", "programs", "riscos_max", "fonts"}:
        p.append("requires has an unknown field")
    elif (req.get("riscos", "2") not in {"2", "2+", "3", "3+", "3.1+"} or req.get("cpu", "risc-pc") not in {"risc-pc", "strongarm"}
          or req.get("riscos_max", "3.50") not in {"3.50", "3.60", "3.70", "3.71", "4.02", "4.39", "6.16"}
          or req.get("drives", 2) not in (1, 2) or req.get("write_protected", True) is not True or req.get("protection", "manual") not in {"manual", "code-wheel", "colour-codes"}):
        p.append("requires has a value that isn't allowed")
    sm = req.get("system_modules", []) if isinstance(req, dict) else []
    if not isinstance(sm, list) or not all(isinstance(m, str) and m and len(m) < 40 and all(c.isalnum() or c in "._" for c in m) for m in sm):
        p.append("requires.system_modules must be a list of module names such as \"ABCLib\" or \"Toolbox.Toolbox\"")
    rs = req.get("resources", []) if isinstance(req, dict) else []
    if not isinstance(rs, list) or not set(rs) <= {"!PlayIt", "!65Host"}:
        p.append("requires.resources may only list \"!PlayIt\" or \"!65Host\"")
    ft = req.get("fonts", []) if isinstance(req, dict) else []
    if not isinstance(ft, list) or not all(isinstance(f, str) and f and len(f) < 40 and all(c.isalnum() or c == "." for c in f) for f in ft):
        p.append("requires.fonts must be a list of RISC OS font names such as \"Sassoon.Primary\"")
    pg = req.get("programs", []) if isinstance(req, dict) else []
    if not isinstance(pg, list) or not all(isinstance(g, str) and ID_RE.fullmatch(g) for g in pg) or entry.get("id") in pg:
        p.append("requires.programs must be a list of other entries' ids")
    if not set(entry.get("features", [])) <= {"cdrom", "midi"}:
        p.append("features may only list cdrom and midi")
    if "works" in entry and entry["works"] not in {"plays", "starts", "problems"}:
        p.append("works must be plays, starts or problems")
    if entry.get("status") not in STATUS:
        p.append("status must be one of " + ", ".join(sorted(STATUS)))
    p += pad_problems(entry.get("pad", {}))
    p += hard_escape_problems(entry)
    if "pad2" in entry:
        pad2 = entry["pad2"]
        if not isinstance(pad2, dict) or not pad2:
            p.append("pad2 must be an object of buttons")
        else:
            p += ["pad2: " + q for q in pad_problems(pad2)]
            for k, v in pad2.items():
                if k in ("mode", "mouse_stick", "mouse_style", "mouse_speed", "template") or not isinstance(v, str) or v not in KEYS:
                    p.append("pad2 only gives keyboard keys for buttons ('%s')" % k)
    boot = entry.get("boot", {})
    if not isinstance(boot, dict) or set(boot) - {"run", "commands", "click_icon", "jfd_startup", "keys", "load_modules", "dumps"}:
        p.append("boot may only have run, commands, click_icon, jfd_startup, keys, load_modules and dumps")
    elif "dumps" in boot and not (isinstance(boot["dumps"], list) and boot["dumps"]
                                  and all(isinstance(h, str) and re.fullmatch(r"[0-9a-f]{40}", h) for h in boot["dumps"])
                                  and set(boot["dumps"]) <= {d.get("sha1") for d in entry.get("match", {}).get("dumps", [])}):
        p.append("boot.dumps must list sha1s of this entry's own dumps")
    elif "load_modules" in boot and not (isinstance(boot["load_modules"], list) and boot["load_modules"]
                                         and all(isinstance(m, str) and re.fullmatch(r"[A-Za-z0-9_]+(\.[A-Za-z0-9_]+)*", m)
                                                 for m in boot["load_modules"])):
        p.append("boot.load_modules must be a list of module names (as under !System.Modules: BASIC, Toolbox.Window)")
    elif "keys" in boot and not (isinstance(boot["keys"], dict) and set(boot["keys"]) == {"after", "type"}
                                 and isinstance(boot["keys"]["after"], int) and 1 <= boot["keys"]["after"] <= 300
                                 and isinstance(boot["keys"]["type"], str)
                                 and re.fullmatch(r"[A-Za-z0-9 .:$!\r-]{1,60}", boot["keys"]["type"])):
        p.append("boot.keys must be {\"after\": seconds (1-300), \"type\": letters, digits, spaces and \\r for Return}")
    elif any(k in boot and not isinstance(boot[k], bool) for k in ("click_icon", "jfd_startup")):
        p.append("boot.click_icon and boot.jfd_startup must be true or false")
    elif "commands" in boot:
        cmds = boot["commands"]
        if not isinstance(cmds, list) or not cmds or not all(isinstance(c, str) for c in cmds):
            p.append("boot.commands must be a list of lines")
        else:
            for c in cmds:
                if not (re.fullmatch(r"(Set|SetEval|Run|Filer_Run|Filer_Boot|Filer_OpenDir|Dir) [A-Za-z0-9 $:._!<>/-]+", c) or
                        re.fullmatch(r"WimpSlot( -(min|max) [0-9]{1,5}[Kk])+", c)):
                    p.append("boot.commands line not allowed: %r (Set, SetEval, Run, Filer_Run, Filer_Boot, Filer_OpenDir or Dir of the floppy only, or WimpSlot -min/-max sizes)" % c)
            if len("\n".join(cmds)) > 1000:
                p.append("boot.commands too long")
    if entry.get("category", "game") not in CATEGORIES:
        p.append("category must be one of " + ", ".join(sorted(CATEGORIES)))
    GENRES = {"action","adventure","text-adventure","arcade-adventure","platform","shoot-em-up","beat-em-up","racing","sports","flight-sim","simulation","strategy","rpg","puzzle","maze","breakout","pinball","board-game","card-game","casino","quiz","word-game"}
    if "genre" in entry and (not isinstance(entry["genre"], list) or not entry["genre"] or not all(g in GENRES for g in entry["genre"])):
        p.append("genre must be a list of known genres (see FORMAT.md)")
    tags = entry.get("tags", [])
    if not isinstance(tags, list) or not all(isinstance(t, str) and TAG_RE.fullmatch(t) for t in tags):
        p.append("tags must be a list of lower-case words joined by hyphens")
    for d in entry.get("match", {}).get("dumps", []):
        if not set(d.get("lists", [])) <= set(LISTS):
            p.append("dump lists may only name " + ", ".join(LISTS))
        if not set(d.get("flags", [])) <= DUMP_FLAGS:
            p.append("unknown dump flag in " + ", ".join(sorted(set(d.get("flags", [])) - DUMP_FLAGS)))
        if not isinstance(d.get("listed_as", {}), dict) or not set(d.get("listed_as", {})) <= set(d.get("lists", [])):
            p.append("listed_as must give names only for the lists in lists")
        if "sha1" in d and not re.fullmatch(r"[0-9a-f]{40}", d["sha1"]):
            p.append("sha1 must be 40 lower-case hex digits")
        if "crc32" in d and not re.fullmatch(r"[0-9a-f]{8}", d["crc32"]):
            p.append("crc32 must be 8 lower-case hex digits")
    if not entry.get("sources"):
        p.append("at least one source is needed")
    return p


# A shared layout carries nothing but the game's name and the controls.
SHARED_KEYS = {"format", "version", "title", "game_id", "pad"}


def shared_layout_problems(layout):
    p = []
    if not isinstance(layout, dict):
        return ["a shared layout must be a JSON object"]
    extra = set(layout) - SHARED_KEYS
    if extra:
        p.append("only the game and its controls may be shared; remove: " + ", ".join(sorted(extra)))
    if layout.get("format") != "archimedes-layout" or layout.get("version") != 1:
        p.append('format must be "archimedes-layout", version 1')
    title = layout.get("title")
    if not isinstance(title, str) or not TITLE_RE.fullmatch(title):
        p.append("title must be 1-80 letters, digits, spaces or simple punctuation")
    gid = layout.get("game_id")
    if gid is not None and (not isinstance(gid, str) or not ID_RE.fullmatch(gid) or len(gid) > 64):
        p.append("game_id must be a database id")
    p += pad_problems(layout.get("pad"))
    for k, v in (layout.get("pad") or {}).items():
        if v in NEVER_ON_A_BUTTON or v == "Escape":
            p.append("pad %s: %s can leave the game, so a shared layout can't put it on a button" % (k, v))
    if isinstance(layout.get("pad"), dict) and not (set(layout["pad"]) & PAD_BUTTONS):
        p.append("the layout has no buttons")
    return p
