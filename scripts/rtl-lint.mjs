#!/usr/bin/env node
/**
 * awesome-rtl-design-md — Zero-Dependency RTL & Persian/Arabic Typography Linter
 *
 * Usage:
 *   node scripts/rtl-lint.mjs [target-dir]
 *
 * Exit codes:
 *   0 = Clean (no banned physical classes or broken RTL tracking found)
 *   1 = Violations detected (prints file:line:rule for CI / AI Agent QA Gates)
 */

import fs from "node:fs";
import path from "node:path";

const targetDir = process.argv[2] || "src";
const ALLOWED_EXTS = new Set([".tsx", ".ts", ".jsx", ".js", ".html", ".vue", ".svelte", ".astro"]);
const IGNORED_DIRS = new Set(["node_modules", ".next", "dist", "build", ".git", ".turbo"]);

const RULES = [
  {
    id: "no-physical-margin-padding",
    regex: /\b(?:ml|mr|pl|pr)-\[?[\w.-]+\]?/g,
    message: "Physical margin/padding class found — use logical ms-*, me-*, ps-*, pe-* instead.",
  },
  {
    id: "no-physical-inset",
    regex: /\b(?:left|right)-(?:0|px|0\.5|1|1\.5|2|2\.5|3|3\.5|4|5|6|8|10|12|16|auto|full|1\/2)\b/g,
    message: "Physical inset class (left-*/right-*) found — use logical start-* or end-* instead.",
  },
  {
    id: "no-physical-text-align",
    regex: /\btext-(?:left|right)\b/g,
    message: "Physical text alignment found — use text-start or text-end (unless inside an explicit dir='ltr' code block).",
  },
  {
    id: "no-physical-border",
    regex: /\bborder-(?:l|r)(?:-\d+|-\[[\w.-]+\])?\b/g,
    message: "Physical border class (border-l/border-r) found — use border-s or border-e instead.",
  },
  {
    id: "no-physical-rounded",
    regex: /\brounded-(?:l|r|tl|tr|bl|br)(?:-[\w]+)?\b/g,
    message: "Physical border-radius class found — use rounded-s-*, rounded-e-*, rounded-ss-*, rounded-se-* instead.",
  },
  {
    id: "no-rtl-letter-spacing",
    regex: /\btracking-(?:tighter|tight|wide|wider|widest)\b/g,
    message: "Non-zero tracking-* class fractures connected Persian/Arabic glyphs — remove or set letter-spacing: 0.",
  },
];

function walk(dir, results = []) {
  if (!fs.existsSync(dir)) return results;
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (IGNORED_DIRS.has(entry.name)) continue;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      walk(full, results);
    } else if (ALLOWED_EXTS.has(path.extname(entry.name))) {
      results.push(full);
    }
  }
  return results;
}

if (!fs.existsSync(targetDir)) {
  console.error(`[rtl-lint] Target path not found: ${targetDir}`);
  process.exit(1);
}

const files = fs.statSync(targetDir).isDirectory() ? walk(targetDir) : [targetDir];
let totalViolations = 0;

for (const file of files) {
  const lines = fs.readFileSync(file, "utf8").split(/\r?\n/);
  lines.forEach((line, idx) => {
    // Allow explicit opt-out comment for intentional LTR code/input islands
    if (line.includes("rtl-lint-ignore")) return;
    for (const rule of RULES) {
      rule.regex.lastIndex = 0;
      let match;
      while ((match = rule.regex.exec(line)) !== null) {
        totalViolations++;
        console.log(`${file}:${idx + 1} [${rule.id}] "${match[0]}" — ${rule.message}`);
      }
    }
  });
}

if (totalViolations > 0) {
  console.error(`\n[rtl-lint] FAILED with ${totalViolations} violation(s) across ${files.length} file(s).`);
  process.exit(1);
}

console.log(`[rtl-lint] PASS — 0 RTL/Typography violations across ${files.length} file(s).`);
process.exit(0);
