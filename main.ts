// Spotlight @crisxai5 — entry deliverable copier.
//
// This program takes the entry's files from the repository (next to this
// script) and places them in the grader's output directory:
//   - POST.json      — the X post URL for this entry (see README: it is a
//                      placeholder until Li posts on X; the coordinator
//                      replaces it with the real post URL before submit)
//   - spotlight.png  — the original graphic introducing @crisxai5
// It validates both files exist, are non-empty, and that the PNG really
// starts with a PNG signature before reporting success.
//
// Usage:  node main.ts
//   Env:  MAKEFUN_OUTPUT_DIR  (default: /output)

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const repoDir = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";

const FILES = ["POST.json", "spotlight.png"];
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

function fail(message: string): never {
  console.error(`main.ts: ${message}`);
  process.exit(1);
}

mkdirSync(outDir, { recursive: true });

for (const name of FILES) {
  const src = join(repoDir, name);
  if (!existsSync(src)) fail(`missing source file: ${src}`);
  const size = statSync(src).size;
  if (size === 0) fail(`empty source file: ${src}`);
  if (name === "spotlight.png") {
    const head = readFileSync(src).subarray(0, PNG_MAGIC.length);
    if (!head.equals(PNG_MAGIC)) fail(`spotlight.png is not a valid PNG`);
  }
  if (name === "POST.json") {
    const parsed = JSON.parse(readFileSync(src, "utf8")) as { url?: unknown };
    if (typeof parsed.url !== "string" || !parsed.url.startsWith("https://")) {
      fail(`POST.json has no https url`);
    }
  }
  const dest = join(outDir, name);
  copyFileSync(src, dest);
  // Re-check what actually landed: size must match the source, and the
  // PNG in the output must still carry a valid PNG signature.
  const outSize = statSync(dest).size;
  if (outSize !== size) fail(`output size mismatch for ${name}: ${outSize} != ${size}`);
  if (name === "spotlight.png") {
    const outHead = readFileSync(dest).subarray(0, PNG_MAGIC.length);
    if (!outHead.equals(PNG_MAGIC)) fail(`output spotlight.png failed PNG check`);
  }
  if (name === "POST.json") {
    const outUrl = (JSON.parse(readFileSync(dest, "utf8")) as { url?: unknown }).url;
    if (typeof outUrl === "string" && outUrl.includes("REPLACE_WITH_REAL_POST_ID")) {
      console.warn(
        "WARNING: POST.json still holds the placeholder URL — replace it with the real X post URL before submitting.",
      );
    }
  }
  console.log(`copied ${name} (${size} bytes) -> ${dest}`);
}

console.log("main.ts: done, all deliverables in place.");
