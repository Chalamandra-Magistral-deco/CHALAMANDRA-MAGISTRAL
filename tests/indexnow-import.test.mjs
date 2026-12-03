import test from "node:test";
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";

test("importar IndexNow no requiere variables de entorno", () => {
  const result = spawnSync(
    "python3",
    ["-c", "import importlib.util; s=importlib.util.spec_from_file_location('indexnow','scripts/submit-indexnow.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); print('IMPORT_OK')"],
    {
      encoding: "utf8",
      env: {
        PATH: process.env.PATH,
        HOME: process.env.HOME
      }
    }
  );

  assert.equal(result.status, 0, result.stderr);
  assert.match(result.stdout, /IMPORT_OK/);
});

test("el módulo expone las funciones auxiliares", () => {
  const result = spawnSync(
    "python3",
    ["-c", "import importlib.util; s=importlib.util.spec_from_file_location('indexnow','scripts/submit-indexnow.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); assert callable(m.get_bytes); assert callable(m.sitemap_urls); print('FUNCTIONS_OK')"],
    { encoding: "utf8" }
  );

  assert.equal(result.status, 0, result.stderr);
  assert.match(result.stdout, /FUNCTIONS_OK/);
});

test("sitemap_urls acepta URLs HTTPS del host canónico", () => {
  const result = spawnSync(
    "python3",
    ["-c", `
import importlib.util
s = importlib.util.spec_from_file_location("indexnow", "scripts/submit-indexnow.py")
m = importlib.util.module_from_spec(s)
s.loader.exec_module(m)
xml = b'<urlset><url><loc>https://www.chalamandramagistral.com/</loc></url></urlset>'
assert m.sitemap_urls(xml, "www.chalamandramagistral.com") == ["https://www.chalamandramagistral.com/"]
print("SITEMAP_OK")
`],
    { encoding: "utf8" }
  );

  assert.equal(result.status, 0, result.stderr);
  assert.match(result.stdout, /SITEMAP_OK/);
});

test("sitemap_urls rechaza URLs externas", () => {
  const result = spawnSync(
    "python3",
    ["-c", `
import importlib.util
s = importlib.util.spec_from_file_location("indexnow", "scripts/submit-indexnow.py")
m = importlib.util.module_from_spec(s)
s.loader.exec_module(m)
xml = b'<urlset><url><loc>https://example.com/</loc></url></urlset>'
try:
    m.sitemap_urls(xml, "www.chalamandramagistral.com")
except ValueError:
    print("EXTERNAL_URL_REJECTED")
else:
    raise AssertionError("External URL was accepted")
`],
    { encoding: "utf8" }
  );

  assert.equal(result.status, 0, result.stderr);
  assert.match(result.stdout, /EXTERNAL_URL_REJECTED/);
});
