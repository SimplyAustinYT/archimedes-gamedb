"""Signs dist/archimedes-games.json with Ed25519, writing
dist/archimedes-games.json.sig (64 raw bytes). The private key comes from
the GAMEDB_SIGNING_KEY environment variable (base64 of the 32-byte seed),
which only the release workflow has, as a repository secret.

Players' programs check the signature with the public key built into them
and ignore any download that doesn't match. Needs PyNaCl."""
import base64, os, sys
import nacl.signing

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "dist", "archimedes-games.json")
PUBLIC_KEYS = {"48uhCzceDYRUlyl3hWujKAdjcel1HyOuWdVDDi/7rrM="}  # see SECURITY.md

seed = os.environ.get("GAMEDB_SIGNING_KEY", "").strip()
if not seed:
    print("GAMEDB_SIGNING_KEY is not set: the database can't be signed, so it won't be published.")
    sys.exit(1)
key = nacl.signing.SigningKey(base64.b64decode(seed))
if base64.b64encode(bytes(key.verify_key)).decode() not in PUBLIC_KEYS:
    print("GAMEDB_SIGNING_KEY doesn't match the published public key.")
    sys.exit(1)
data = open(PATH, "rb").read()
with open(PATH + ".sig", "wb") as f:
    f.write(key.sign(data).signature)
print("Signed %d bytes" % len(data))
