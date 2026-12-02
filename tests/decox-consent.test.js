import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
const src = fs.readFileSync("assets/decox-consent.js", "utf8");
test("consent carga Adsense solo si hay meta y actualiza consent", () => {
  assert.ok(src.includes('meta[name="decox-adsense-consent"]'));
  assert.ok(src.includes("adsbygoogle.js?client="));
  assert.ok(src.includes('gtag("consent", "update"'));
});
