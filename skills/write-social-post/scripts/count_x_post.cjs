#!/usr/bin/env node
"use strict";

// Count the exact UTF-8 publication payload. The caller supplies the policy limit.
const fs = require("node:fs");
const { TextDecoder } = require("node:util");

function main() {
  const batch = process.argv[2] === "--batch";
  const [flag, rawLimit, ...files] = process.argv.slice(batch ? 3 : 2);
  if (flag !== "--limit" || !/^[1-9][0-9]*$/.test(rawLimit) ||
      (batch ? !files.length || files.includes("-") : files.length !== 1)) {
    throw new Error(batch
      ? "Usage: node count_x_post.cjs --batch --limit <positive-integer> <file> [<file> ...]"
      : "Usage: node count_x_post.cjs --limit <positive-integer> <file|->");
  }
  const limit = Number(rawLimit);
  if (!Number.isSafeInteger(limit)) throw new Error("Limit must be a safe positive integer.");

  let twitterText;
  try {
    twitterText = require("twitter-text");
  } catch (error) {
    if (error.code !== "MODULE_NOT_FOUND") throw error;
    throw new Error("twitter-text is unavailable. See the skill's dependency instructions or use a verified equivalent counter.");
  }

  // Finish all reads and counts before writing any output.
  const results = files.map(file => countPost(file, limit, twitterText));
  process.stdout.write(JSON.stringify(batch ? results : results[0], null, 2) + "\n");
  // This checks parser validity and length, not account permissions or publication.
  process.exitCode = results.every(result => result.validForConfiguredLimit) ? 0 : 1;
}

function countPost(file, limit, twitterText) {
  const bytes = fs.readFileSync(file === "-" ? 0 : file);
  // Do not trim, normalize newlines, strip a BOM, or remove code fences silently.
  const text = new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(bytes);
  const result = twitterText.parseTweet(text, {
    ...twitterText.configs.defaults,
    maxWeightedTweetLength: limit,
  });
  const withinLimit = result.weightedLength <= limit;
  return {
    weightedLength: result.weightedLength,
    limit,
    remaining: limit - result.weightedLength,
    withinLimit,
    validForConfiguredLimit: result.valid,
    parser: "twitter-text",
    parserVersion: require("twitter-text/package.json").version,
  };
}

try {
  main();
} catch (error) {
  process.stderr.write(error.message + "\n");
  process.exitCode = 2;
}
