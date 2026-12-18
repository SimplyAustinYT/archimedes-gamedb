// Archimedes' Box layout relay (Cloudflare Worker).
//
// Receives a shared controller layout from Archimedes' Box and files it as a
// "submission" issue on SimplyAustinYT/archimedes-gamedb for review. Players
// need no GitHub account, and the GitHub access key stays on the server.
//
// Privacy: a layout may contain only the game's name and its controls
// (anything else is rejected). Nothing about the sender is stored or
// forwarded. To limit abuse, a one-way hash of the sender's address mixed
// with a secret that changes daily is kept for at most an hour, only to
// count submissions; it can't be turned back into the address. Logging is
// off (see wrangler.toml).

const REPO = "SimplyAustinYT/archimedes-gamedb";
const MAX_BODY = 8192;
const PER_SENDER_PER_HOUR = 5;
const PER_DAY = 300;

const PAD_BUTTONS = new Set(["a", "b", "x", "y", "start", "leftstick", "rightstick",
  "leftshoulder", "rightshoulder", "dpup", "dpdown", "dpleft", "dpright", "lefttrigger", "righttrigger"]);
const MODES = new Set(["keys", "rtfm", "serial_port", "a3010", "gamespad"]);
const STICKS = new Set(["left", "right", "none"]);
const STYLES = new Set(["pointer", "steer"]);
const KEYS = new Set([..."ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789", "'", "/", ";", ",", ".", "-", "=", "[", "]",
  "\\", "`", "#", "Space", "Return", "Escape", "Tab", "Backspace", "Delete", "Insert", "Home", "Copy", "PageUp",
  "PageDown", "Up", "Down", "Left", "Right", "Shift", "Ctrl", "Alt", "Right Shift", "Right Ctrl", "Right Alt",
  "CapsLock", "Break", "Print", ...Array.from({ length: 12 }, (_, i) => `F${i + 1}`)]);
const ACTIONS = new Set(["Mouse Select", "Mouse Menu", "Mouse Adjust", "Mouse Select+Adjust", "Joy Up", "Joy Down", "Joy Left", "Joy Right",
  ...Array.from({ length: 8 }, (_, i) => `Joy Fire ${i + 1}`), "none"]);
const TITLE_RE = /^[A-Za-z0-9 '!&:.,()+-]{1,80}$/;
const ID_RE = /^[a-z0-9]+(-[a-z0-9]+)*$/;

// Returns a clean copy holding only allowed fields, or a reason it was refused.
export function cleanLayout(input) {
  if (!input || typeof input !== "object" || Array.isArray(input)) return { error: "not a layout" };
  const allowed = new Set(["format", "version", "title", "game_id", "pad"]);
  for (const k of Object.keys(input)) if (!allowed.has(k)) return { error: "only the game and its controls may be shared" };
  if (input.format !== "archimedes-layout" || input.version !== 1) return { error: "unknown format" };
  if (typeof input.title !== "string" || !TITLE_RE.test(input.title)) return { error: "bad title" };
  if (input.game_id !== undefined && (typeof input.game_id !== "string" || input.game_id.length > 64 || !ID_RE.test(input.game_id)))
    return { error: "bad game id" };
  const pad = input.pad;
  if (!pad || typeof pad !== "object" || Array.isArray(pad)) return { error: "no pad layout" };
  const out = {};
  let buttons = 0;
  for (const [k, v] of Object.entries(pad)) {
    if (k === "mode") { if (!MODES.has(v)) return { error: "bad mode" }; }
    else if (k === "mouse_stick") { if (!STICKS.has(v)) return { error: "bad mouse_stick" }; }
    else if (k === "mouse_style") { if (!STYLES.has(v)) return { error: "bad mouse_style" }; }
    else if (k === "mouse_speed") { if (!Number.isInteger(v) || v < 1 || v > 10) return { error: "bad mouse_speed" }; }
    else if (PAD_BUTTONS.has(k)) { if (typeof v !== "string" || !(KEYS.has(v) || ACTIONS.has(v))) return { error: `bad value for ${k}` }; buttons++; }
    else return { error: `unknown button ${k}` };
    out[k] = v;
  }
  if (!buttons) return { error: "the layout has no buttons" };
  const layout = { format: "archimedes-layout", version: 1, title: input.title };
  if (input.game_id) layout.game_id = input.game_id;
  layout.pad = out;
  return { layout };
}

const WORKS = new Set(["plays", "starts", "problems"]);
const MACHINES = new Set(["a3000", "a3010", "a5000", "a5000-8mb", "a3000-ro2", "a310-arthur"]);

// "How it ran" reports: the game, how it ran and on which emulated machine.
// Nothing else (no file names, checksums, PC details or free text).
export function cleanReport(input) {
  if (!input || typeof input !== "object" || Array.isArray(input)) return { error: "not a report" };
  const allowed = new Set(["format", "version", "title", "game_id", "works", "machine"]);
  for (const k of Object.keys(input)) if (!allowed.has(k)) return { error: "only the game and how it ran may be sent" };
  if (input.format !== "archimedes-report" || input.version !== 1) return { error: "unknown format" };
  if (typeof input.title !== "string" || !TITLE_RE.test(input.title)) return { error: "bad title" };
  if (typeof input.game_id !== "string" || input.game_id.length > 64 || !ID_RE.test(input.game_id)) return { error: "bad game id" };
  if (!WORKS.has(input.works)) return { error: "bad works" };
  if (input.machine !== undefined && !MACHINES.has(input.machine)) return { error: "bad machine" };
  const report = { format: "archimedes-report", version: 1, title: input.title, game_id: input.game_id, works: input.works };
  if (input.machine) report.machine = input.machine;
  return { report };
}

async function sha256Hex(text) {
  const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
  return [...new Uint8Array(d)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

function reply(status, message) {
  return new Response(JSON.stringify({ message }), {
    status, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" },
  });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/health") return reply(200, "ok");
    const isReport = url.pathname === "/v1/reports";
    if ((url.pathname !== "/v1/layouts" && !isReport) || request.method !== "POST") return reply(404, "not found");

    const text = await request.text();
    if (text.length > MAX_BODY) return reply(413, "too large");
    let parsed;
    try { parsed = JSON.parse(text); } catch { return reply(400, "not JSON"); }
    const cleaned = isReport ? cleanReport(parsed) : cleanLayout(parsed);
    if (cleaned.error) return reply(400, `refused: ${cleaned.error}`);
    const layout = isReport ? cleaned.report : cleaned.layout;

    const day = new Date().toISOString().slice(0, 10);
    // Rate limiting with a short-lived, one-way token (see top of file)
    const sender = await sha256Hex(`${request.headers.get("CF-Connecting-IP") || ""}|${env.DAILY_SECRET}|${day}`);
    const senderKey = `rate:${sender.slice(0, 32)}`;
    const count = parseInt((await env.RELAY_KV.get(senderKey)) || "0", 10);
    if (count >= PER_SENDER_PER_HOUR) return reply(429, "please try again later");
    const dayKey = `day:${day}`;
    const dayCount = parseInt((await env.RELAY_KV.get(dayKey)) || "0", 10);
    if (dayCount >= PER_DAY) return reply(429, "please try again tomorrow");

    // The same layout sent again is accepted quietly but not filed twice
    const canonical = JSON.stringify(layout);
    const dupKey = `dup:${(await sha256Hex(canonical)).slice(0, 32)}`;
    if (await env.RELAY_KV.get(dupKey)) return reply(202, "received");

    const body = [
      isReport ? "### Report" : "### Layout", "", "```json", JSON.stringify(layout, null, 2), "```", "",
      isReport ? "_Sent from Archimedes' Box through the relay: the game and how it ran only; nothing about the sender is included._"
        : "_Shared from Archimedes' Box through the layout relay. Controls only; nothing about the sender is included._",
    ].join("\n");
    const res = await fetch(`https://api.github.com/repos/${REPO}/issues`, {
      method: "POST",
      headers: {
        authorization: `Bearer ${env.GITHUB_TOKEN}`,
        accept: "application/vnd.github+json",
        "user-agent": "archimedes-gamedb-relay",
        "x-github-api-version": "2022-11-28",
      },
      body: JSON.stringify(isReport ? { title: `Report: ${layout.title} ${layout.works}`, body, labels: ["report"] }
        : { title: `Layout: ${layout.title}`, body, labels: ["submission"] }),
    });
    if (!res.ok) return reply(502, "couldn't file the layout; please try later");

    await env.RELAY_KV.put(senderKey, String(count + 1), { expirationTtl: 3600 });
    await env.RELAY_KV.put(dayKey, String(dayCount + 1), { expirationTtl: 172800 });
    await env.RELAY_KV.put(dupKey, "1", { expirationTtl: 2592000 });
    return reply(202, "received");
  },
};
