# Archimedes game database

An open database of Acorn Archimedes games: how to recognise a game's disc,
its original controls, a suggested **game-controller layout** and how to
start it. It's used by [Archimedes' Box](https://github.com/SimplyAustinYT) and is
free for any emulator, front end or website (public domain, CC0).

> **Controls settings only.** Entries describe which pad buttons press which
> Archimedes keys or mouse buttons, and what a game runs at start-up. They're
> provided **as is, without warranty of any kind**; anyone using them does so
> **at their own risk**. Entries are data only: they can't run programs or
> change anything on your computer.

## Using it

Download the latest signed release:

- https://github.com/SimplyAustinYT/archimedes-gamedb/releases/latest/download/archimedes-games.json
- https://github.com/SimplyAustinYT/archimedes-gamedb/releases/latest/download/archimedes-games.json.sig
  (Ed25519 signature of the file; the public key is in [SECURITY.md](SECURITY.md))

The format is described in [FORMAT.md](FORMAT.md).

## Sharing a layout

- **From Archimedes' Box:** Controls > *Share this layout*. Only the game's
  name and the layout are sent.
- **By hand:** open an issue with the *Share a controller layout* form.

Every layout is checked automatically, then reviewed by a maintainer before
it's added. Nothing reaches players until it has been reviewed, merged and
published as a signed release. See [CONTRIBUTING.md](CONTRIBUTING.md) and
[PRIVACY.md](PRIVACY.md).

## Licence

Everything here is dedicated to the public domain under
[CC0 1.0](LICENSE). Credit is welcome but not required.
