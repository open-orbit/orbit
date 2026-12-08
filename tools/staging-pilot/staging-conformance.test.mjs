import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import { validateExchange } from "./staging-consumer.mjs";

const root = new URL("../../", import.meta.url);
const read = path => readFileSync(new URL(path, root), "utf8");
const manifest = JSON.parse(read("orbit.json"));
const fixtures = manifest.specifications.filter(spec => spec.check === "staging-exchange")
  .flatMap(spec => spec.fixtures);
for (const fixture of fixtures) {
  test(fixture.path, () => {
    const result = validateExchange(read(fixture.path));
    assert.deepEqual(result.errors.map(error => error.code).sort(), [...fixture.errors].sort());
    if (!fixture.errors.length) {
      assert.deepEqual(result.view.links[0].position.eastNorthMetres, [499996, 4500003]);
      assert.equal(result.view.links[0].activityUid, "20");
      assert.equal(result.view.precedence[0].predecessorUid, "10");
      assert.equal(result.view.precedence[0].successorUid, "20");
      assert.equal(result.view.precedence[0].elapsedLagMinutes, 60);
    }
  });
}

test("escaped duplicate member names are rejected", () => {
  const source = read("examples/staging-exchange/staging-area.json");
  const duplicate = source.replace('"version":', '"versi\\u006fn": "duplicate", "version":');
  assert.deepEqual(validateExchange(duplicate).errors, [{ code: "json.invalid", pointer: "" }]);
});

test("an unsupported profile version is rejected", () => {
  const document = JSON.parse(read("examples/staging-exchange/staging-area.json"));
  document.version = "99.0.0";
  assert.deepEqual(validateExchange(JSON.stringify(document)).errors, [{ code: "schema.const", pointer: "/version" }]);
});
