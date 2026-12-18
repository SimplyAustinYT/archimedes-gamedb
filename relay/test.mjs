// node relay/test.mjs - checks the layout filter
import { cleanLayout, cleanReport } from "./src/index.js";
import assert from "node:assert";
const ok = { format: "archimedes-layout", version: 1, title: "Star Fighter 3000", game_id: "star-fighter-3000",
  pad: { mode: "keys", dpup: "'", a: "Space", mouse_stick: "right" } };
assert.deepStrictEqual(cleanLayout(ok).layout, ok);
for (const extra of [{ location: "London" }, { pc: "RTX" }, { user: "me" }, { email: "a@b.c" }])
  assert.ok(cleanLayout({ ...ok, ...extra }).error, JSON.stringify(extra));
assert.ok(cleanLayout({ ...ok, pad: { a: "rm -rf" } }).error);
assert.ok(cleanLayout({ ...ok, pad: { guide: "Space" } }).error);
assert.ok(cleanLayout({ ...ok, title: "<script>" }).error);
assert.ok(cleanLayout({ ...ok, title: "x".repeat(81) }).error);
assert.ok(cleanLayout({ ...ok, pad: { mode: "keys" } }).error);
const rep = { format: "archimedes-report", version: 1, title: "Zool", game_id: "zool", works: "plays", machine: "a3010" };
assert.deepStrictEqual(cleanReport(rep).report, rep);
assert.ok(cleanReport({ ...rep, works: "great" }).error);
assert.ok(cleanReport({ ...rep, comment: "hi" }).error);
assert.ok(cleanReport({ ...rep, sha1: "abc" }).error);
assert.ok(cleanReport({ ...rep, machine: "my-pc" }).error);
console.log("relay filter tests passed");
