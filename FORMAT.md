# The Archimedes game database

The Archimedes game database describes Acorn Archimedes software, games
first but also demos, applications, educational titles, magazine cover discs
and system discs: how to recognise a disc, what it is, the game's original
controls, a suggested game-controller layout and how to start it. Archimedes' Box uses it to set up controls and
auto-start automatically, but it is plain JSON under **CC0** (public domain)
so any emulator, front end or website can use it.

Archimedes games have no standard controls. Each chose its own keys
(Star Fighter 3000 dives with `'` and climbs with `/`), many use the mouse
(E-Type steers with it), and a few read a joystick. Genre presets can't cover
that, so every entry is checked against the game's manual, its readme or
actual play, and says so (`status` and `sources`).

**Controls settings only, provided as is without warranty; use at your own risk.**

## Recognising a game

Players' files come from TOSEC sets, other archives, their own dumps, and
are often renamed or zipped, so a game is recognised in this order:

1. **The player's choice.** In **Controls...** the player can say which game
   a disc is (or that it isn't in the database). Stored on the player's own PC only.
2. **The exact disc image:** SHA-1, or CRC32 plus size, of the image itself.
   For a zip it is the image *inside* the zip, so the zip's name and
   compression don't matter. A game shared as an application archive
   (Spark, ArcFS or a RISC OS zip holding `!Game` rather than a disc image)
   is identified by the archive file itself; its `format` is `spark`,
   `arcfs` or `zip`. Checksums come from published reference
   lists (TOSEC, No-Intro, MAME, Redump) wherever one exists. The
   Archimedes Archive (arcarc.nl) publishes no checksums, so for its files
   they were worked out from the files themselves, with `source`
   "Archimedes Archive"; they are marked `unlisted` because no published
   list holds them. A game no list covers yet may carry one taken from the
   maintainer's own copy, with `source` "Maintainer's checked copy", so every
   game has a starting point. Checksums sent in by anyone else are only
   added once they match a published list, so a mistaken or deliberately
   wrong file can't be marked as the real game.
3. **The programs on the disc:** the names in the floppy's root directory,
   such as `!Chess3D`. This recognises renamed files, other dumps of the same
   release and other packagings of the same disc. All names listed in `disc_apps` must be
   on the disc. (Read from `.adf`/`.adl` images, and from the top level of
   application archives.)
4. **The title from the file name**, ignoring case, spaces and punctuation,
   with TOSEC/GoodTools tags removed: `StarFighter_3000_(1994)(FEDNET)[cr].adf`
   matches *Star Fighter 3000*. `aliases` add other names.

If nothing matches, the standard layout is used and the player is told the
game isn't in the database yet.

Redump only covers optical discs, so it has no Archimedes floppies; TOSEC
is the main naming scheme for them, but entries don't depend on any one.

## An entry

```json
{
  "id": "star-fighter-3000",
  "title": "Star Fighter 3000",
  "aliases": ["StarFighter 3000"],
  "year": 1994,
  "publisher": "FEDNET",
  "input": { "keyboard": true, "mouse": true, "joystick": [] },
  "controls": [
    { "action": "Dive", "key": "'", "mouse": "Move up" },
    { "action": "Thrust", "key": "Space", "mouse": "Select" }
  ],
  "pad": {
    "mode": "keys",
    "dpup": "'", "dpdown": "/", "a": "Space", "b": "Return",
    "mouse_stick": "right", "righttrigger": "Mouse Select"
  },
  "boot": { "run": "!SF3000" },
  "match": {
    "disc_apps": ["!SF3000"],
    "dumps": [ { "name": "...", "format": "adf", "size": 819200,
                 "crc32": "1234abcd", "sha1": "...", "source": "TOSEC" } ]
  },
  "notes": "Shown to the player.",
  "sources": [ { "what": "Official manual", "url": "https://..." } ],
  "status": "from-manual"
}
```

| Field | Meaning |
|---|---|
| `id` | Lower-case words joined by hyphens; also the file name. |
| `title`, `aliases` | Names used for matching and display. The title is the LaunchBox Games Database name where LaunchBox lists it; otherwise No-Intro's, then TOSEC's, then MAME's name, written the way LaunchBox writes names ("The Pawn", "Title: Subtitle"); otherwise the file's own name in that style. Earlier names stay in `aliases`. |
| `category` | What it is: `game`, `game-demo` (a playable demo or preview), `demo` (a demoscene or show production that plays by itself), `application`, `utility`, `educational`, `magazine` (cover discs), `collection` (a disc of assorted programs), `operating-system`, `data` (fonts, clip art, pictures, catalogues), `blank` or `unknown`. Missing means `game`. |
| `genre` | Kind of game (games and game demos, optional): a list of one or more of `action`, `adventure` (point and click or graphic), `text-adventure`, `arcade-adventure`, `platform`, `shoot-em-up`, `beat-em-up`, `racing`, `sports`, `flight-sim`, `simulation`, `strategy`, `rpg`, `puzzle`, `maze`, `breakout`, `pinball`, `board-game`, `card-game`, `casino`, `quiz`, `word-game`. Taken from a published source where one exists (the Acorn Gaming database, MobyGames, LaunchBox, a review) or from the game's own instructions; `sources` says which. |
| `tags` | Extra labels (optional), lower-case words joined by hyphens: `compilation`, `cd-rom`, `public-domain`, `magazine`, `programming`, `game-maker`, `game-tool` (cheats, trainers, no-disc patches, virus guards for games), `source-code`, `freeware`, `novelty`, `desktop-theme`, `fonts`, `clip-art`, `rom-chip`. |
| `input` | What the original game supports. `joystick` lists interfaces: `a3010`, `rtfm`, `serial_port`, `gamespad`, `acorn` (the RISC OS Joystick module). |
| `controls` | The game's own controls, for people: `action`, and `key` and/or `mouse` (and `joystick`). |
| `pad` | The suggested controller layout (below). |
| `boot.run` | What auto-start runs from the floppy's root directory (optional; otherwise the disc's `!Boot` or first application is used). For a game in an archive (unpacked to the hard disc), the application's name, or a program inside it (`!penzance.!Run2`), which is then run with the application as the current folder, as its own `!Run` would have set it. Older copies of Archimedes' Box ignore a path they can't find and start the game as usual. |
| `pad2` | Second player's buttons for a keyboard game (optional): button name to key, keys only. The second controller then plays player 2 and the others player 1. |
| `boot.commands` | Start-up lines run from the desktop instead (optional), for games that wait for a click on their icon bar icon: what the icon would do. Only `Set`/`SetEval` of the game's own variables (a `$Path` must point into the floppy, `adfs::0.$.`), and `Run`, `Filer_Run` or `Filer_Boot` of something on the floppy, and `Dir` of a folder on it (a game's !Run often sets the current folder before loading its files), and `WimpSlot -min NNNK -max NNNK` for the memory the game's own !Run asks for. Older copies of Archimedes' Box don't know `Dir` and use their usual start instead. The emulator checks every line and ignores the list if one isn't allowed. |
| `boot.click_icon` | `true` for games that start from the desktop and wait for a click on their icon bar icon: the emulator clicks it for you. |
| `boot.jfd_startup` | `true` to use the boot script stored inside a `.jfd` image (written for ADFFS). Off unless set: it is only switched on for games where it was tested to start the game better than the plain disc boot. Commands only ADFFS has are left out or swapped for their RISC OS equivalents. |
| `boot.dumps` | sha1s of the copies the rest of `boot` is for (optional): a start-up written for one copy that would break the others (Talisman's alternate copy, whose own !Boot is broken). Other copies start as usual. Older copies of Archimedes' Box ignore it and use `boot` for every copy. |
| `boot.keys` | keys a loader or prompt waits for before the game itself starts: `{"after": 20, "type": "\r"}` types them that many seconds after the game starts. `type` holds letters, digits, spaces, `. : $ ! -` and `\r` for Return. For loaders only: a game's own "press Space to start" is left to the player. |
| `addon_of` | For an add-on disc (extra tracks, missions or courses): the `id` of the game it adds to. Front ends can hide the add-on and offer its disc with the game's own discs. |
| `match.disc_apps` | Names that must be in the disc's root directory. |
| `match.dumps` | Known disc images. Hashes are of the image itself, lower-case hex. `source` is where the checksum comes from (MAME, No-Intro, TOSEC, Redump, Archimedes Archive); `disc` is the disc number in a multi-disc set (1 if missing); `demo: true` marks a demo of the game kept with the full game's entry (it shares its controls); `mame` names MAME's set; `track` is a CD track number and `cdrom: true` marks a CD-ROM image or file. Each dump also says how it can be told apart (below). |
| `notes` | Tips shown to the player. |
| `sources` | Where the information came from. At least one is required. |
| `status` | `tested` (played with this layout), `from-manual`, `from-reference` (a review, wiki or the game's code), or `unverified`. |

### Telling dumps apart

Every checksum in `match.dumps` carries:

| Field | Meaning |
|---|---|
| `lists` | The published lists that hold this exact checksum: `TOSEC`, `No-Intro`, `MAME`, `Redump`. Empty when no list has it (an Archimedes Archive file, or the maintainer's copy). |
| `listed_as` | The name each of those lists gives it. |
| `flags` | What is known about the dump, from the lists' own naming: `good` (in a list and not marked bad), `verified` (TOSEC `[!]`), `bad` (`[b]`, MAME `baddump`), `alternate` (`[a]`, `(Alt)`), `cracked` (`[cr]`), `hacked` (`[h]`), `trained` (`[t]`), `fixed` (`[f]`), `modified` (`[m]`), `pirated` (`[p]`), `overdump`, `underdump`, `virus`, `demo`, `preview`, `beta`, `prototype`, `public-domain` (`(PD)`), `freeware` (`(FW)`), `unlicensed`; `unlisted` when no list has it, `maintainer-copy` when it came from the maintainer's own copy, and `extra` for a file filed with the game that isn't the game itself (its source code, an editor, a patch or a tool), which a front end should never start in the game's place. |

So a front end can label a file as, say, a good TOSEC and No-Intro dump, a
cracked TOSEC dump, a bad dump, or an unlisted copy, from its checksum alone.

### The `pad` layout

Buttons use the names from SDL_GameControllerDB, which most emulators
understand: `a` `b` `x` `y` (the bottom, right, left and top face buttons),
`start`, `leftshoulder`, `rightshoulder`, `lefttrigger`, `righttrigger`,
`leftstick`, `rightstick` (stick clicks), `dpup` `dpdown` `dpleft` `dpright`.
The other stick works like the d-pad, unless the layout gives the right stick
its own keys with `rightstickup` `rightstickdown` `rightstickleft`
`rightstickright` (for a camera, say; not when the right stick moves the mouse).
Older copies of Archimedes' Box ignore those four. `back` (Select) and `guide` are left
for the emulator: on-screen keyboard, menu and quit.

**The standard layout.** A `keys` pad only needs the buttons the game uses.
Archimedes' Box fills any button a pad leaves out from its standard layout,
built from the keys Archimedes games use most often (counted across this
database): d-pad and left stick `'` up, `/` down, `Z` left, `X` right;
A `Space`, B `Return`, X `Ctrl`, Y `Shift`; LB `P` (pause in most games),
RB `M`; Start `Return`; RT, LT and R3 the mouse's Select, Adjust and Menu
buttons. A player's own saved layout always comes first.

| Setting | Values |
|---|---|
| `mode` | `keys` (the pad presses keys), or an emulated joystick interface: `rtfm`, `serial_port`, `a3010` (A3010 machine), `gamespad` |
| `mouse_stick` | `right` (default), `left` or `none`: the stick that moves the mouse |
| `mouse_style` | `pointer` (default: the stick moves the pointer) or `steer` (the stick's position is the mouse's position and springs back to the middle: for games flown or driven with the mouse, like Zarch and E-Type) |
| `mouse_speed` | 1-10 (for `steer`, how far the stick reaches) |
| a button | a key name, a mouse button, a joystick action, or `none` |

### What a game needs, and where else it is listed

These optional fields let Archimedes' Box pick settings by itself, and let
other tools line the database up with their own lists.

| Field | Meaning |
|---|---|
| `requires.riscos` | RISC OS the game was made for: `2`, `2+`, `3`, `3+` or `3.1+` |
| `requires.ram_kb` | memory it needs; over 2048 picks the A5000 when no `machine` is set |
| `requires.system_modules` | modules the game loads from the RISC OS System resources (`!System`) that RISC OS 3.11's ROM hasn't got, as their path under `Modules`: `["ABCLib"]`, `["Toolbox.Toolbox"]`. A front end can ask the player for a `!System` that has them. |
| `requires.resources` | shared applications from `!Boot.Resources` that the game uses and doesn't include: `["!PlayIt"]` (the PlayIt sample player, which the game asks for its sound driver through `<PlayIt$Path>`). Or `["!65Host"]`, Acorn's BBC Micro emulator from RISC OS 3's Applications Disc 2, for BBC Micro games run through it (their `!Run` uses `<65Host$Dir>`). A front end can ask the player to add it, and boots it before the game. |
| `requires.fonts` | outline fonts the game uses that aren't in the RISC OS ROM, by their RISC OS name: `["Sassoon.Primary"]`. They come in a hard disc's `!Fonts` (RISC OS's HardDisc4 has Sassoon, NewHall, Selwyn and Sidney). A front end can ask the player to add a `!Fonts`, and adds it to `Font$Path` before the game. |
| `boot.load_modules` | modules from the `!System` to load before the game starts, as a real machine's `!Boot` would: `["BASIC"]` for a game written for RISC OS 3.5's newer BASIC (Tank Duel). Only module names; also list them in `requires.system_modules`. |
| `works` | how it ran when tested here: `plays` (played, controls checked), `starts` (it started by itself and reached its title or game screen, but hasn't been played yet: it may well play fine), `problems` (it stops or needs something it can't have here; `notes` says what). Left out until tested. |
| `requires.cpu` | `risc-pc` or `strongarm`: needs a Risc PC, which this emulator does not cover |
| `requires.riscos_max` | the newest Risc PC RISC OS it was found to run on: `3.50`, `3.60`, `3.70`, `3.71`, `4.02`, `4.39` or `6.16` (the last two are RISC OS Select's). Archimedes' Box then starts its Risc PC with the newest ROM the player has up to that one; without it, the newest RISC OS 4 ROM, as Select 6.16 refuses older programs (the Ankh demo finds too little video memory on RISC OS 4.02 and runs on 3.71; Ankh's FontLibrary command doesn't return on Select 4.39, so it stays on 4.02). |
| `requires.drives` | `2`: the game reads two drives at once; the next disc of its set goes in drive 1 |
| `requires.write_protected` | `true`: the game checks that its disc is write-protected, as it was in the box (Ibix the Viking); its discs go in write-protected |
| `requires.protection` | `manual`, `code-wheel` or `colour-codes`: the original copy check asks for something from the box |
| `requires.screen_mode`, `requires.monitor` | a screen mode it needs, or `vga` for a VGA-style monitor. Archimedes' Box changes the desktop to that mode (`WimpMode`) before the game starts, as a player of the time would have (Risk needs 15, 256 colours). With `"monitor": "vga"` Archimedes' Box configures a multisync monitor (MonitorType 1) so the VGA modes 25-28 are there. |
| `requires.hard_disc` | `true` if it has to be installed on a hard disc |
| `requires.needs_game` | another game it adds to (extra missions, track discs) |
| `requires.programs` | ids of other entries the program needs beside it on the same hard disc, which it starts itself: `["banker"]` for Minerva's card and casino games, which run `<Banker$Dir>.!Run` and otherwise stop with "This program requires the Banker application". Archimedes' Box unpacks the other program from the player's library into its own folder and lets the Filer see it (Filer_Boot) before the game starts. |
| `features` | extra hardware it can use: `cdrom`, `midi` |
| `xref.mame` | MAME `archimedes` software list names for its discs; `xref.mame_works` is MAME's own `yes`, `partial` or `no` |
| `xref.launchbox` | the LaunchBox Games Database `id` and `title` (Acorn Archimedes platform). Media from LaunchBox and EmuMovies is named by that title, so it is also kept in `aliases` |

**Templates:** a pad can start from a template in `templates/` and list
only what differs: `"pad": { "template": "point-and-click", "b": "Space" }`.
`point-and-click` (Cannon Fodder, Lemmings: left stick points, A/B are the
left/right buttons, Y both) and `mouse-steering` (E-Type, Zarch: the left
stick is the mouse and springs back). The built database has full pads.

**Expansion card:** `"card": "pccard"` fits one of Arculator's expansion
cards (podules) when the game starts: `pccard` (Aleph One PC card), `aka10`
(Acorn I/O podule), `morley_uap`, `aka12`, `aka16`, `midimax`, `lark`,
`ultimatecdrom`, `aka31`, `aka32`, `oak_scsi`, `aeh50`, `aeh54`, `aka05`,
`e200` (each card's own name, as Arculator knows it). Almost every game
needs none. Players can change it. A CD-ROM image always gets a CD-ROM
card (`aka32`, `oak_scsi` or `ultimatecdrom`, whichever is installed).

**Module area:** `"rma_kb": 256` reserves that much module area (RMA)
before the game starts. Games that run outside the desktop own all free
memory, so the module area can't grow afterwards; if a game stops with
"Not enough memory in module area", this is the fix.

**Sprite area:** `"sprite_kb": 256` does the same for the system sprite
area, for games that stop with "No memory in system sprite area".

**Machine:** `"machine"` picks the computer the game runs on: `a3000`
(the standard), `a3010` (has joystick ports), `a5000` (faster, 4MB, for
games that need more memory), `a5000-8mb` (an A5000 with 8MB, for the biggest games), `a3000-ro2` (RISC OS 2) or `a310-arthur`.
Leave it out for the standard. A layout with `"mode": "a3010"` needs the
A3010, and Archimedes' Box picks it automatically. Players can still choose
another machine for a game in the library.

**Hard disc installs:** `"install": true` for games that install themselves
to a hard disc (Wolfenstein 3D). The first time, Archimedes' Box opens the
game's own hard disc folder next to the installer, so installing is one
drag; after that the installed copy runs.

`"install": "discs"` is for games split over several discs whose halves
join up on the hard disc (the Alone in the Dark demo): the first time,
Archimedes' Box copies every disc of the set into the game's hard disc
folder itself, then runs the joined-up application from there. An ArcFS or Spark archive on the disc is unpacked into that folder too, so a game packed in one (Zelanites) runs from the hard disc.

**Fast loading:** an entry can suggest `"fast_load": "always"`, `"startup"`
(only past RISC OS starting: for games with loading music or animations)
or `"off"`. Players can change it in the in-game menu.

`Mouse Select+Adjust` presses both buttons at once (Cannon Fodder's
grenades).

**Settings only:** an entry can carry just a machine or a joystick
interface, with no buttons in its pad (`"pad": {}` or `"pad": { "mode": "rtfm" }`).
The emulator then keeps its standard layout for that mode.

**A layout is complete:** buttons it doesn't list do nothing. This keeps a
game from ever receiving keys it wasn't designed for (a stray Ctrl or Shift
can do surprising things). Back/Select and Guide are kept by the emulator
(on-screen keyboard, menu, quit) and can't be used.

**Start** should be whatever begins play from the title screen (often
`Space` or `Return`): it's the first button most people press.

**Nothing that leaves the game program goes on a button.** Going back
inside the game is fine (back to the game's menu or title screen, back out
of a screen); quitting the game to the desktop or the command line is not.
`Break` and `F12` are refused outright. `Escape` is allowed only where
`controls` names its job in the game and that job stays inside the game
(Moria's "back out", Wolfenstein 3D's menu); if Escape quits the program,
leave it off the pad (it's still on the on-screen keyboard). Shared layouts
can't name jobs, so they can't use Escape at all.
`tools/build.py --check` enforces this.

Name each key's job in `controls` (matching `key`, or `mouse`: `Select`,
`Menu`, `Adjust`): the in-game button guide shows those names next to each
button.

**Key names** are as printed on the Archimedes keyboard: `A`-`Z`, `0`-`9`,
`'` `/` `;` `,` `.` `-` `=` `[` `]` `\` `` ` `` `#`, `Space`, `Return`,
`Escape`, `Tab`, `Backspace`, `Delete`, `Insert`, `Home`, `Copy`, `PageUp`,
`PageDown`, `Up`, `Down`, `Left`, `Right`, `Shift`, `Ctrl`, `Alt`,
`Right Shift`, `Right Ctrl`, `Right Alt`, `CapsLock`, `Break`, `Print`,
`F1`-`F12`. (RISC OS's low-level key numbers for these are listed at
https://riscosopen.org/wiki/documentation/show/Low-Level%20Internal%20Key%20Numbers.)

**Mouse buttons:** `Mouse Select` (left), `Mouse Menu` (middle),
`Mouse Adjust` (right).

**Joystick actions** (in a joystick `mode`): `Joy Up`, `Joy Down`,
`Joy Left`, `Joy Right`, `Joy Fire 1` ... `Joy Fire 8` (GamesPad has 8
buttons; most interfaces 1 or 2). Archimedes joysticks were digital.

## Shared layouts

What Archimedes' Box sends when a player shares a layout (and all it can
send):

```json
{
  "format": "archimedes-layout",
  "version": 1,
  "title": "Star Fighter 3000",
  "game_id": "star-fighter-3000",
  "pad": { "mode": "keys", "dpup": "'", "dpdown": "/", "a": "Space", "b": "Return" }
}
```

`game_id` is only present when the game is in the database. Any other field
makes the layout invalid.
