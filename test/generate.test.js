import { test } from "node:test";
import assert from "node:assert/strict";
import { PNG } from "pngjs";
import { generateImage, hashSeed } from "../src/generate.js";

test("hashSeed is deterministic and stable across calls", () => {
  assert.equal(hashSeed("hello"), hashSeed("hello"));
  assert.notEqual(hashSeed("hello"), hashSeed("world"));
});

test("generateImage returns a valid PNG buffer", () => {
  const buf = generateImage("cursor cloud agent", { width: 64, height: 64 });
  assert.ok(Buffer.isBuffer(buf));
  // PNG magic number.
  assert.equal(buf.subarray(0, 8).toString("hex"), "89504e470d0a1a0a");

  const decoded = PNG.sync.read(buf);
  assert.equal(decoded.width, 64);
  assert.equal(decoded.height, 64);
});

test("same prompt yields identical bytes; different prompt differs", () => {
  const a = generateImage("same", { width: 32, height: 32 });
  const b = generateImage("same", { width: 32, height: 32 });
  const c = generateImage("different", { width: 32, height: 32 });
  assert.ok(a.equals(b));
  assert.ok(!a.equals(c));
});
