#!/usr/bin/env python3
"""Rewrites the "At a glance" table in README.md from games/*.json.

The table sits between <!-- stats --> and <!-- /stats -->. The Release
workflow runs this after each published database and commits README.md when
the figures change, so the numbers on the project page are never out of date.
"""
import collections
import glob
import json
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')


def n(x):
    return f'{x:,}'


def main():
    games = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'games', '*.json'))):
        games.append(json.load(open(f, encoding='utf-8')))
    cat = collections.Counter(g.get('category') for g in games)
    status = collections.Counter(g.get('status') for g in games)
    works = collections.Counter(g.get('works') for g in games)
    machine = collections.Counter(g.get('machine') for g in games)
    req = [g['requires'] for g in games if isinstance(g.get('requires'), dict)]
    risc_pc = sum(1 for r in req if r.get('cpu') in ('risc-pc', 'strongarm'))
    a3010_port = sum(1 for g in games if isinstance(g.get('input'), dict)
                     and 'a3010' in (g['input'].get('joystick') or []))
    dumps = sum(len((g.get('match') or {}).get('dumps') or []) for g in games)
    pads = sum(1 for g in games if g.get('pad'))
    playable = cat['game'] + cat['game-demo']

    rows = [
        ('Entries', f"{n(len(games))}: {n(cat['game'])} games, {n(cat['game-demo'])} playable demos, "
                    f"{n(cat['demo'])} demos, {n(cat['magazine'])} magazine cover discs, "
                    f"{n(cat['educational'])} educational titles, {n(cat['application'])} applications and more"),
        ('Known copies', f"{n(dumps)} disc images, each with CRC32 and SHA-1"),
        ('Controller layouts', f"{n(pads)} entries"),
        ('Game controls checked', f"{n(status['tested'])} played and tested, {n(status['from-manual'])} from the "
                                  f"original manuals, {n(status['from-reference'])} from published sources"),
        ('Tested in an emulator', f"{n(works['plays'])} play well, {n(works['starts'])} start and reach their title (not played yet), "
                                  f"{n(works['problems'])} have a known problem (and say what), out of "
                                  f"{n(playable)} games and playable demos"),
        ('Machine needs', f"{n(machine['a5000'])} games want the A5000, {n(machine['a5000-8mb'])} the 8MB A5000, "
                          f"{n(a3010_port)} the A3010's joystick port, {n(risc_pc)} a Risc PC"),
        ('Updates', 'Signed and published automatically with every reviewed change; this table updates itself'),
    ]
    table = '<!-- stats -->\n| | |\n|---|---|\n' + ''.join(f'| **{a}** | {b} |\n' for a, b in rows) + '<!-- /stats -->'
    path = os.path.join(ROOT, 'README.md')
    text = open(path, encoding='utf-8').read()
    new, k = re.subn(r'<!-- stats -->.*?<!-- /stats -->', lambda m: table, text, flags=re.S)
    if not k:
        raise SystemExit('README.md has no <!-- stats --> section')
    if new != text:
        open(path, 'w', encoding='utf-8').write(new)
        print('README.md: figures updated')
    else:
        print('README.md: figures unchanged')


if __name__ == '__main__':
    main()
