import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
const src = fs.readFileSync("assets/form-decox.js", "utf8");
test("Worker es fire-and-forget y no bloquea Formspree", () => {
  assert.ok(src.includes("chalamandra-leads.brasdefer1597.workers.dev"));
  assert.ok(src.includes("Fire-and-forget"));
  assert.ok(src.includes("fetch(form.action"));
  assert.ok(src.includes(".catch(function () { /* silencioso */ })"));
});
