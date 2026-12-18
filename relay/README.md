# Layout relay

A tiny Cloudflare Worker that lets Archimedes' Box players share a
controller layout, or say how a game ran, with one click, without a GitHub account. It checks the
layout (only a game name and button layout are allowed) and files it as a
`submission` issue here for review. It never changes the database itself.

What it keeps: nothing about senders. To limit abuse it counts submissions
using a one-way hash of the sender's address mixed with a secret that
changes daily, kept for at most an hour. Request logging is switched off.

## Setting it up (once, about 10 minutes)

You need a free Cloudflare account and Node.js on your PC.

1. **A GitHub access key for the relay** (it can only create issues here):
   GitHub > Settings > Developer settings > Personal access tokens >
   Fine-grained tokens > Generate new token.
   - Repository access: *Only select repositories* > `archimedes-gamedb`
   - Permissions: *Issues: Read and write* (nothing else)
   - Expiration: up to a year (put a reminder in your calendar to renew it)
2. In a terminal, in this `relay` folder:
   ```
   npx wrangler login
   npx wrangler kv namespace create RELAY_KV
   ```
   Copy the `id` it prints into `wrangler.toml` (replace `REPLACE_WITH_KV_NAMESPACE_ID`).
3. Store the secrets (they're typed in, never saved in files):
   ```
   npx wrangler secret put GITHUB_TOKEN     (paste the token from step 1)
   npx wrangler secret put DAILY_SECRET     (type any long random text)
   ```
4. Deploy: `npx wrangler deploy`. It prints the relay's address, like
   `https://archimedes-layout-relay.<your-name>.workers.dev`.
5. Check it: open `<address>/health` in a browser; it should say `ok`.
6. Put the address in Archimedes' Box: in `user\settings.cfg`, set
   `share_url = <address>/v1/layouts` (later builds will have it built in).

To stop sharing at any time, delete the token on GitHub or run
`npx wrangler delete`; Archimedes' Box then falls back to opening the
GitHub form in the browser.

Test the filter with `node test.mjs`.

## How-it-ran reports

`POST /v1/reports` takes `{"format": "archimedes-report", "version": 1,
"title", "game_id", "works": "plays" | "starts" | "problems", "machine"}`
and nothing else, and files a `report` issue. Archimedes' Box only sends one
when the player has switched reports on and answered its question.
