import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { transform } from "./web/logic.js";
test("quarantine and outlier", () => {
  const r = transform(readFileSync("web/sample.csv", "utf8"));
  assert.equal(r.units, 90);
  assert.deepEqual(r.flagged, ["A05"]);
  assert.deepEqual(r.rejected, [
    [8, "duplicate"],
    [9, "format"],
    [10, "format"],
  ]);
  assert.throws(() => transform("broken"));
  assert.deepEqual(transform("id,units\nX,0").rows, [["X", 0]]);
});
