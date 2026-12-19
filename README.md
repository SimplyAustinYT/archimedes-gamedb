<p align="center">
  <img src="assets/archimedesbox-256.png" width="140" alt="The Archimedes' Box logo: the Stomachion puzzle">
</p>

<h1 align="center">Archimedes game database</h1>

<p align="center"><b>An open list of Acorn Archimedes software: what each disc is, how to start it, and how to play it with a controller.</b></p>

<p align="center">
  <a href="https://github.com/SimplyAustinYT/archimedes-gamedb/releases/latest/download/archimedes-games.json"><b>Download the database</b></a> ·
  <a href="FORMAT.md">File format</a> ·
  <a href="#helping-out">Help out</a> ·
  <a href="https://github.com/SimplyAustinYT/ArchimedesBox">Archimedes' Box</a> ·
  <a href="https://archimedesbox.com/games/"><b>Browse the compatibility list</b></a>
</p>

<p align="center"><sub>Updated several times a day: every reviewed change becomes a new signed release within minutes,
and Archimedes' Box picks it up the next time it starts.</sub></p>

---

Every Archimedes game came on a floppy disc with its own way of starting,
its own keys and its own quirks. This database writes all of that down in
one place, game by game, so a program can recognise a disc, start it on the
right machine and hand the player a controller that already works.

It's what [Archimedes' Box](https://github.com/SimplyAustinYT/ArchimedesBox)
uses for every game, and it's **free for any emulator, front end or website
to use** (public domain, CC0). It holds no software: only facts about it.

<p align="center">
  <a href="https://archimedesbox.com/games/"><img src="assets/compatibility-list.png" width="760" alt="The compatibility list on archimedesbox.com: a live feed of the latest changes, how many games play, start or have problems, how many controller layouts are confirmed, and a searchable table of every game"></a><br>
  <sub>The <a href="https://archimedesbox.com/games/">compatibility list</a> on archimedesbox.com is built from this database every hour.</sub>
</p>

## At a glance

<!-- stats -->
| | |
|---|---|
| **Entries** | 3,999: 812 games, 53 playable demos, 73 demos, 321 magazine cover discs, 133 educational titles, 2,395 applications and more |
| **Known copies** | 6,721 disc images, each with CRC32 and SHA-1 |
| **Controller layouts** | 3,992 entries |
| **Game controls checked** | 260 played and tested, 322 from the original manuals, 165 from published sources |
| **Tested in an emulator** | 285 play well, 393 start and reach their title (not played yet), 103 have a known problem (and say what), out of 865 games and playable demos |
| **Machine needs** | 88 games want the A5000, 6 the 8MB A5000, 46 the A3010's joystick port, 42 a Risc PC |
| **Updates** | Signed and published automatically with every reviewed change; this table updates itself |
<!-- /stats -->

## What's in each entry

- **Recognising the disc:** CRC32 and SHA-1 for every known copy, from
  TOSEC, No-Intro, MAME's software list, Redump and the Archimedes Archive.
  Each copy says which lists hold it and whether it's a good dump, an
  alternate, cracked or changed copy, or a bad dump.
- **The controls:** the game's own keys and mouse buttons, and the job each
  one does, from the original manuals, the instructions on the disc and
  published sources. Every entry names its sources.
- **A controller layout:** which pad button presses which Archimedes key,
  with both sticks used sensibly. Exiting a game is never put on a button.
- **How to start it:** the machine it needs, extra memory for its modules
  or sprites, which program on the disc to run, keys its loader waits for,
  expansion cards, games that install to a hard disc, and whether a `.jfd`
  image's own boot script starts it better.
- **What it needs from RISC OS:** modules it loads from the System
  resources (`!System`) that RISC OS 3.11's ROM hasn't got, so a front end
  can ask for them only when a game needs them.
- **Genre:** what kind of game it is (platform, shoot 'em up, puzzle, racing, sports, board game and so on), from published lists, reviews and the games' own instructions.
- **How it ran:** `plays` (played here), `starts` (reaches its title by itself, not played yet) or `problems`, and the notes say why.
- **Disc sets and add-ons:** which disc of a set each copy is, so a missing
  disc can be spotted, and add-on discs linked to the game they add to.
- **CD-ROMs:** Redump's checksums for `.cue`/`.bin` dumps.
- **Which joystick interface a game reads** (the A3010's port, RTFM, the
  Serial Port), from [JASPP](https://jaspp.org.uk/)'s research.

<details>
<summary><b>An example entry</b> (Zool, shortened)</summary>

```json
{
  "id": "zool",
  "title": "Zool: Ninja of the 'Nth' Dimension",
  "year": 1993,
  "publisher": "Gremlin",
  "input": { "keyboard": true, "mouse": false, "joystick": ["a3010", "rtfm"] },
  "controls": [
    { "action": "Left", "key": "Z" },
    { "action": "Right", "key": "X" },
    { "action": "Up / jump", "key": "'" },
    { "action": "Fire", "key": "Return" },
    { "action": "Pause", "key": "P" }
  ],
  "pad": { "mode": "keys", "dpleft": "Z", "dpright": "X", "dpup": "'", "dpdown": "/",
           "a": "'", "b": "Return", "start": "P" },
  "match": { "dumps": [ { "format": "adf", "crc32": "f6ce22b4", "disc": 1,
                          "lists": ["TOSEC", "No-Intro", "MAME"] } ] },
  "status": "from-manual"
}
```

Every field is described in [FORMAT.md](FORMAT.md).
</details>

## How far each entry has been checked

The `status` field says where a game's controls came from:

| Status | Meaning |
|---|---|
| `tested` | Played, and the controls checked in play |
| `from-manual` | Taken from the game's own manual or instructions |
| `from-reference` | From published sources (magazines, JASPP, archives) |
| `unverified` | Not checked yet: a standard layout until someone does |

The `works` field says how the game ran when it was started in an emulator
(`plays`, `starts`, `problems`), and the `notes` say what was found.

## Using it

**Players:** nothing to do. Archimedes' Box checks for a new database each
time it starts, downloads it in the background when there is one, and uses
it from the next start.

**Developers:** download the latest signed release:

- [archimedes-games.json](https://github.com/SimplyAustinYT/archimedes-gamedb/releases/latest/download/archimedes-games.json),
  the whole database in one file
- [archimedes-games.json.sig](https://github.com/SimplyAustinYT/archimedes-gamedb/releases/latest/download/archimedes-games.json.sig),
  its Ed25519 signature; the public key is in [SECURITY.md](SECURITY.md)

Check the signature before using a download, and that its `release` number
is newer than the one you have. Each game also has its own readable file in
[games/](games/), and [FORMAT.md](FORMAT.md) describes every field.

```python
import base64, json, nacl.signing
key = nacl.signing.VerifyKey(base64.b64decode("48uhCzceDYRUlyl3hWujKAdjcel1HyOuWdVDDi/7rrM="))
data = open("archimedes-games.json", "rb").read()
key.verify(data, open("archimedes-games.json.sig", "rb").read())   # raises if it's been changed
db = json.loads(data)
print(db["release"], len(db["games"]), "entries")
```

## How updates reach players

1. A change arrives as a pull request, or as a layout or report shared from
   Archimedes' Box.
2. It's checked automatically (`tools/build.py --check`), then reviewed by a
   maintainer before it's merged.
3. Merging publishes a new release, built and signed by GitHub Actions with
   a key only the release workflow holds.
4. Players' programs only accept a file with a valid signature and a newer
   release number, and keep the previous copy as well as the one they
   shipped with.

## Helping out

Everyone who plays these games can make the database better:

- **Share a controller layout** from Archimedes' Box: Controls → *Share this
  layout*. Only the game's name and the layout are sent.
- **Say how a game ran:** switch on *Ask how a game ran after playing it* in
  Archimedes' Box's Options. Only the game, your answer and the emulated
  machine are sent.
- **By hand:** the [layout form](https://github.com/SimplyAustinYT/archimedes-gamedb/issues/new?template=layout.yml)
  or the [how-it-ran form](https://github.com/SimplyAustinYT/archimedes-gamedb/issues/new?template=report.yml).
- **Found a mistake, or a disc that isn't recognised?** Please
  [open an issue](https://github.com/SimplyAustinYT/archimedes-gamedb/issues).
- **Add or correct a game** in `games/<id>.json` and open a pull request.
  Only add what you've checked against the manual, the disc's own
  instructions or actual play, and say where it came from in `sources`.

Nothing reaches players until it has been reviewed, merged and published
as a signed release. See [CONTRIBUTING.md](CONTRIBUTING.md) and
[PRIVACY.md](PRIVACY.md).

> **What you're sharing, and on what terms.** Entries are controls settings
> only: which pad buttons press which Archimedes keys or mouse buttons, and
> what a game runs at start-up. Everything shared is given to the public
> domain (CC0) and provided **as is, without warranty of any kind**; anyone
> using it does so **at their own risk**. Entries are data only: they can't
> run programs or change anything on anyone's computer.

## Licence

Everything here is dedicated to the public domain under
[CC0 1.0](LICENSE). Credit is welcome but not required.

## Thanks

This database stands on the work of the people who preserved these discs and
their instructions: [The Archimedes Archive](https://arcarc.nl/),
[TOSEC](https://www.tosecdev.org/), [No-Intro](https://no-intro.org/),
[Redump](http://redump.org/), [MAME](https://www.mamedev.org/)'s software
lists and [JASPP](https://jaspp.org.uk/), the Archimedes Software
Preservation Project, and on the original manuals written by the games'
authors and publishers. Checksums are facts about files: no software is
included here.

Made by **Simply Austin** for [Archimedes' Box](https://github.com/SimplyAustinYT/ArchimedesBox)
· [youtube.com/@SimplyAustins](https://www.youtube.com/@SimplyAustins?sub_confirmation=1)
