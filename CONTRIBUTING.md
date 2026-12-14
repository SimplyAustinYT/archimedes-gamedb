# Contributing

Thank you for helping. Two ways:

**Share a layout** you've play-tested (Archimedes' Box: Controls > Share
this layout, or the issue form). Only the game and its controls.

**Add or correct a game** in `games/<id>.json` (see [FORMAT.md](FORMAT.md))
and open a pull request. Please only add what you've checked against the
game's manual, its readme or actual play, and say where it came from in
`sources`. The Archimedes version of a game often differs from its BBC
Micro, Amiga or PC versions.

Before a pull request: `python3 tools/build.py --check`.

## Reviewing submissions (maintainers)

1. A submission arrives as an issue labelled **submission**; the bot comments
   whether it's valid.
2. If it looks sensible, add the **approved** label: the bot puts the layout
   on its own branch and comments a link. Close the issue (or label it
   **rejected**) if not.
3. Open the pull request from that link and merge it when its check passes. The release workflow then
   publishes a new signed database, and players get it automatically.
