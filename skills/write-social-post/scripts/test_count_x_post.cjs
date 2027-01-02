"use strict";

const assert = require("node:assert/strict");
const { spawnSync } = require("node:child_process");
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");
const { test } = require("node:test");
const vm = require("node:vm");

const script = path.join(__dirname, "count_x_post.cjs");
const parserVersion = require("twitter-text/package.json").version;

function run(args, status, input = "") {
  const result = spawnSync(process.execPath, [script, ...args], { input, encoding: "utf8" });
  assert.ifError(result.error);
  assert.equal(result.status, status, result.stderr);
  if (status === 2) {
    assert.equal(result.stdout, "");
    assert.ok(result.stderr);
    return result.stderr;
  }
  assert.equal(result.stderr, "");
  return result.stdout;
}

function drafts(t, ...texts) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "count-x-"));
  t.after(() => fs.rmSync(dir, { recursive: true, force: true }));
  return texts.map((text, i) => {
    const file = path.join(dir, `原稿 ${i}.txt`);
    fs.writeFileSync(file, text);
    return file;
  });
}

test("a single file or stdin keeps the original object and exact whitespace", t => {
  const text = " あ\r\n";
  const [file] = drafts(t, text);
  const expected = JSON.stringify({
    weightedLength: 5, limit: 5, remaining: 0, withinLimit: true,
    validForConfiguredLimit: true, parser: "twitter-text", parserVersion,
  }, null, 2) + "\n";
  assert.equal(run(["--limit", "5", file], 0), expected);
  assert.equal(run(["--limit", "5", "-"], 0, text), expected);
});

test("batch preserves input order and duplicates and uses the configured limit", t => {
  const [a, b] = drafts(t, "あ".repeat(2000), "👨‍👩‍👧‍👦🇯🇵e\u0301\nhttps://example.org/post");
  const single = file => JSON.parse(run(["--limit", "4000", file], 0));
  const first = single(a);
  const second = single(b);
  assert.equal(first.weightedLength, 4000);
  assert.equal(second.weightedLength, 29);
  const batch = (...files) => JSON.parse(run(["--batch", "--limit", "4000", ...files], 0));
  assert.deepEqual(batch(b, a, b), [second, first, second]);
  assert.deepEqual(batch(a), [first]);
});

test("batch reuses only exact matches within cache bounds and rereads changed paths", t => {
  const boundary = "😀".repeat(2048); // 4096 UTF-16 code units.
  const longer = boundary + "b";
  const others = Array.from({ length: 15 }, (_, i) => String(i));
  const [first, ...files] = drafts(t, boundary, boundary, longer, longer,
    ...others, "extra", "extra", boundary);
  const parsed = [];
  const twitterText = {
    configs: { defaults: {} },
    parseTweet(text) {
      parsed.push(text);
      if (parsed.length === 1) fs.writeFileSync(first, "changed");
      return { weightedLength: text.length, valid: true };
    },
  };
  const cli = {
    argv: [process.execPath, script, "--batch", "--limit", "5000", first, ...files, first],
    stdout: { write() {} }, stderr: process.stderr,
  };
  // Observe parser calls without replacing process globals or starting another CLI.
  vm.runInNewContext(fs.readFileSync(script, "utf8"), {
    process: cli, require: id => id === "twitter-text" ? twitterText : require(id),
  });
  assert.equal(cli.exitCode, 0);
  assert.deepEqual(parsed, [boundary, longer, longer, ...others, "extra", "extra", "changed"]);
});

test("batch returns every count on invalid posts, including invalid ones within the limit", t => {
  const files = drafts(t, "あa", "", "\uFEFF", "あ");
  const results = JSON.parse(run(["--batch", "--limit", "2", ...files], 1));
  assert.deepEqual(results.map(r => r.remaining), [-1, 2, 0, 0]);
  assert.deepEqual(results.map(r => r.withinLimit), [false, true, true, true]);
  assert.deepEqual(results.map(r => r.validForConfiguredLimit), [false, false, false, true]);
  assert.deepEqual(JSON.parse(run(["--limit", "2", files[0]], 1)), results[0]);
});

test("a late missing or malformed file fails the entire batch without partial JSON", t => {
  const [good, bad] = drafts(t, "abc", Buffer.from([0xc3, 0x28]));
  run(["--batch", "--limit", "3", good, bad], 2);
  run(["--batch", "--limit", "3", good, bad + ".missing"], 2);
});

test("multiple files require explicit batch mode and stdin stays single only", () => {
  const usage = "Usage: node count_x_post.cjs --limit <positive-integer> <file|->\n";
  assert.equal(run(["--limit", "1", "a", "b"], 2), usage);
  assert.equal(run(["--limit", "0", "-"], 2), usage);
  for (const args of [["1"], ["1", "a", "-"], ["01", "a"]]) {
    assert.match(run(["--batch", "--limit", ...args], 2), /^Usage: .* --batch /);
  }
  assert.equal(run(["--batch", "--limit", "9007199254740992", "a"], 2),
    "Limit must be a safe positive integer.\n");
});
