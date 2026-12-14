# Security

## How releases are protected

- Changes reach `main` only through reviewed pull requests, and every entry
  is checked automatically (`tools/build.py`).
- Each published database is signed with Ed25519 by the release workflow.
  The private key exists only as the `GAMEDB_SIGNING_KEY` repository secret.
- Archimedes' Box only accepts a download whose signature matches the public
  key built into it, and whose release number is newer than the one it has.
  It keeps the previous copy, and always has the database it shipped with.
- Entries are data only: they can't run programs. The worst a bad entry
  could do is give a game unhelpful controls.

Public key (base64, Ed25519):

```
48uhCzceDYRUlyl3hWujKAdjcel1HyOuWdVDDi/7rrM=
```

## For maintainers

- Keep two-factor authentication on for every account with write access.
- Keep branch protection on `main`: pull requests required, the *Check*
  status required, no force pushes, no deletion.
- If the signing key is ever exposed: create a new key, put it in the secret,
  add the new public key to Archimedes' Box (it accepts a list) and
  `tools/sign.py`, release, then remove the old one.

## Reporting a problem

Please open an issue, or for something sensitive use GitHub's
*Report a vulnerability* on this repository.
