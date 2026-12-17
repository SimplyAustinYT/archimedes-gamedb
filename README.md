<p align="center">
  <img src="assets/archimedesbox-256.png" width="120" alt="The Archimedes' Box logo">
</p>

<h1 align="center">Archimedes game database</h1>

<p align="center"><b>An open list of Acorn Archimedes software: what each disc is, and how to play it.</b></p>

---

This database describes the software for the Acorn Archimedes: how to
recognise each disc, what a game's controls are, a suggested
**game-controller layout**, and how to start it. It's what
[Archimedes' Box](https://github.com/SimplyAustinYT/ArchimedesBox) uses to
set up every game, and it's **free for any emulator, front end or website**
to use (public domain, CC0).

## What's in it

Nearly **3,900 entries** and **6,500 checksums**: about 830 games, 240
magazine cover discs (Acorn User, Archimedes World, Acorn Computing and their
specials), 2,400 applications, educational titles, demos, collections,
CD-ROMs, fonts and clip art. Over 3,300 of them come with a controller layout.

- **Checksums for recognising discs:** CRC32 and SHA-1 for every known copy,
  from TOSEC, No-Intro, MAME's software list, Redump and the Archimedes
  Archive. Each copy says which lists hold it and whether it's a good dump,
  alternate, cracked or bad.
- **Controls:** each game's own keys and mouse buttons, with the job each one
  does, taken from the original manuals, the instructions on the discs and
  published sources (each entry names its sources).
- **A controller layout:** which pad button presses which Archimedes key,
  so a game plays well with a modern controller.
- **How to start it:** the machine it needs, its memory, which program on the
  disc to run, expansion cards, games that install to a hard disc, and
  whether a `.jfd` image's own boot script starts it better.
- **Disc sets and add-ons:** the disc number of each disc in a set, so a
  copy with a disc missing can be spotted, and add-on discs (extra tracks,
  missions, courses) linked to the game they add to.
- **CD-ROMs too:** Redump's checksums for the `.cue`/`.bin` dumps, with
  layouts for CDs that open on the desktop (the pointer and the games' keys
  on one pad).
- **Which joystick interface a game reads** (the A3010's port, RTFM, Serial
  Port), from [JASPP](https://jaspp.org.uk/)'s research, so layouts use the one the
  game supports.

Every entry says how far it has been checked: *tested* (played), *from the
manual*, *from published sources*, or *not checked yet*.

> **Controls settings only.** Entries describe which pad buttons press which
> Archimedes keys or mouse buttons, and what a game runs at start-up. They're
> provided **as is, without warranty of any kind**; anyone using them does so
> **at their own risk**. Entries are data only: they can't run programs or
> change anything on your computer.

## Using it

Download the latest signed release:

- [archimedes-games.json](https://github.com/SimplyAustinYT/archimedes-gamedb/releases/latest/download/archimedes-games.json),
  the whole database in one file
- [archimedes-games.json.sig](https://github.com/SimplyAustinYT/archimedes-gamedb/releases/latest/download/archimedes-games.json.sig),
  its Ed25519 signature (the public key is in [SECURITY.md](SECURITY.md))

The format is described in [FORMAT.md](FORMAT.md). Each game also has its own
readable file in [games/](games/).

## Helping out

- **Share a controller layout from Archimedes' Box:** Controls → *Share this
  layout*. Only the game's name and the layout are sent.
- **By hand:** open an issue with the *Share a controller layout* form.
- **Found a mistake, or a disc that isn't recognised?** Please open an issue.

Every layout is checked automatically, then reviewed by a maintainer before
it's added. Nothing reaches players until it has been reviewed, merged and
published as a signed release. See [CONTRIBUTING.md](CONTRIBUTING.md) and
[PRIVACY.md](PRIVACY.md).

## Licence

Everything here is dedicated to the public domain under
[CC0 1.0](LICENSE). Credit is welcome but not required.

## Thanks

This database stands on the work of the people who preserved these discs:
[The Archimedes Archive](https://arcarc.nl/), [TOSEC](https://www.tosecdev.org/),
[No-Intro](https://no-intro.org/), [Redump](http://redump.org/),
[MAME](https://www.mamedev.org/)'s software lists and
[JASPP](https://jaspp.org.uk/), the Archimedes Software Preservation Project.
Checksums are facts about files; no software is included here.
