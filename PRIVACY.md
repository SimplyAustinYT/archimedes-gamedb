# Privacy

This project collects **nothing about people**.

**Shared layouts contain only:** the game's name (or its database id) and
the controller layout (which button presses which key or mouse button, the
mouse stick and its speed). Nothing else can be sent: Archimedes' Box builds
the layout from those fields alone, and both the relay and the review
workflow reject anything with extra fields. No names, accounts, locations,
computer details, file names, disc fingerprints, install numbers or program
versions are included.

**The layout relay** (used by Archimedes' Box's Share button) doesn't store
or forward anything about the sender. To stop abuse it counts submissions
with a one-way hash of the sender's internet address mixed with a secret
that changes every day, kept for at most one hour and then deleted
automatically; it can't be turned back into the address. Request logging is
switched off. Submissions appear on GitHub as issues posted by the project,
not by the player.

**Downloading the database** is an ordinary download of a public file from
GitHub, with nothing added to identify the player. (As with any website,
GitHub's own servers see the request; see GitHub's privacy statement.)

**If you share through the GitHub form yourself**, the issue is public and
shows your GitHub user name, as everything on GitHub does.

Shared layouts are public and dedicated to the public domain (CC0).
