#!/usr/bin/env node
/**
 * query-brands.mjs — Zero-dependency RTL Design Intelligence CLI
 * Unifies:
 *   1) 15 real upstream-adapted Brand DESIGN.md systems (VoltAgent/awesome-design-md, MIT)
 *   2) 5 native RTL presets (presets/*)
 *   3) 89 UI styles, 194 semantic palettes, 194 domain reasoning rules & 25 chart types
 *      (adapted from nextlevelbuilder/ui-ux-pro-max-skill, MIT) + Persian/Arabic RTL guardrails.
 *
 * Usage:
 *   node scripts/query-brands.mjs --list
 *   node scripts/query-brands.mjs --brand x.ai
 *   node scripts/query-brands.mjs --design "fintech trading dashboard"
 *   node scripts/query-brands.mjs --style "swiss minimal"
 *   node scripts/query-brands.mjs --chart "trend over time"
 *   node scripts/query-brands.mjs "dark ai"
 */

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, "..");
const CATALOG_PATH = path.join(ROOT, "brands", "catalog.json");
const INTEL_PATH = path.join(ROOT, "data", "design-intelligence.json");
const PRESETS_DIR = path.join(ROOT, "presets");

function loadCatalog() {
  if (!fs.existsSync(CATALOG_PATH)) {
    console.error(`[query-brands] Missing ${CATALOG_PATH}. Run node scripts/sync-brands.mjs first.`);
    process.exit(1);
  }
  const raw = JSON.parse(fs.readFileSync(CATALOG_PATH, "utf8"));
  return Array.isArray(raw) ? raw : raw.brands || [];
}

function loadIntel() {
  if (!fs.existsSync(INTEL_PATH)) return null;
  return JSON.parse(fs.readFileSync(INTEL_PATH, "utf8"));
}

function loadPresets() {
  if (!fs.existsSync(PRESETS_DIR)) return [];
  return fs
    .readdirSync(PRESETS_DIR, { withFileTypes: true })
    .filter((d) => d.isDirectory() && fs.existsSync(path.join(PRESETS_DIR, d.name, "DESIGN.md")))
    .map((d) => ({
      slug: d.name,
      type: "preset",
      path: `presets/${d.name}/DESIGN.md`,
    }));
}

function tokenize(str) {
  return String(str || "")
    .toLowerCase()
    .split(/[^a-z0-9.\u0600-\u06ff]+/)
    .filter((t) => t.length >= 2);
}

function scoreObj(obj, terms, primaryFields = []) {
  let score = 0;
  const full = JSON.stringify(obj).toLowerCase();
  const primaryText = primaryFields.map((f) => String(obj[f] || "").toLowerCase()).join(" ");
  for (const t of terms) {
    if (primaryText.includes(t)) score += 6;
    if (full.includes(t)) score += 2;
  }
  return score;
}

function topMatches(list, terms, primaryFields, limit = 3) {
  return list
    .map((item) => ({ item, score: scoreObj(item, terms, primaryFields) }))
    .filter((x) => x.score > 0)
    .sort((a, b) => b.score - a.score)
    .slice(0, limit)
    .map((x) => x.item);
}

function pickRtlTypography(intel, queryText, reasoningRule) {
  if (!intel || !intel.rtl_typography_map) return null;
  const hay = `${queryText} ${reasoningRule ? reasoningRule.category + " " + reasoningRule.typography_mood : ""}`.toLowerCase();
  if (/fintech|bank|crypto|trading|finance|broker|quant/.test(hay)) return intel.rtl_typography_map.fintech_institutional;
  if (/luxury|editorial|fashion|magazine|beauty|jewelry|hotel|spa/.test(hay)) return intel.rtl_typography_map.editorial_luxury;
  if (/shop|commerce|store|retail|food|restaurant|delivery/.test(hay)) return intel.rtl_typography_map.consumer_commerce;
  return intel.rtl_typography_map.technical_saas_ai;
}

function formatBrand(b) {
  const slug = b.slug || b.id;
  const designPath = b.design_md || `brands/${slug}/DESIGN.md`;
  const previewPath = `brands/${slug}/preview.html`;
  const hasPreview = fs.existsSync(path.join(ROOT, previewPath));
  return {
    slug,
    name: b.name || slug,
    category: b.category || "brand",
    theme: b.theme || "adaptive",
    button_style: b.btnStyle || null,
    radius: b.radius || null,
    lines: b.lines || null,
    design_md: designPath,
    faithful_preview: hasPreview ? previewPath : null,
    palette: b.palette || b.tokens || {},
    next_step: `Read ${designPath} in full + core/RTL_TYPOGRAPHY.md before writing UI code.`,
  };
}

const args = process.argv.slice(2);
const brands = loadCatalog();
const presets = loadPresets();
const intel = loadIntel();

if (args.length === 0 || args.includes("--help") || args.includes("-h")) {
  console.log("Usage:");
  console.log("  node scripts/query-brands.mjs --list");
  console.log("  node scripts/query-brands.mjs --brand <slug>");
  console.log('  node scripts/query-brands.mjs --design "<domain or product>"');
  console.log('  node scripts/query-brands.mjs --style "<style keywords>"');
  console.log('  node scripts/query-brands.mjs --chart "<data or chart type>"');
  console.log('  node scripts/query-brands.mjs "<brand keywords>"');
  process.exit(0);
}

if (args.includes("--list")) {
  console.log(
    JSON.stringify(
      {
        brands: brands.map((b) => ({
          slug: b.slug || b.id,
          name: b.name || b.slug,
          theme: b.theme || "adaptive",
          has_preview: fs.existsSync(path.join(ROOT, "brands", b.slug || b.id, "preview.html")),
        })),
        presets,
        design_intelligence: intel ? intel.meta.counts : null,
      },
      null,
      2
    )
  );
  process.exit(0);
}

const brandIdx = args.indexOf("--brand");
if (brandIdx !== -1 && args[brandIdx + 1]) {
  const target = args[brandIdx + 1].toLowerCase();
  const match = brands.find(
    (b) => (b.slug || "").toLowerCase() === target || (b.name || "").toLowerCase() === target
  );
  if (!match) {
    console.error(`[query-brands] Brand "${target}" not found. Run --list to see available slugs.`);
    process.exit(1);
  }
  console.log(JSON.stringify(formatBrand(match), null, 2));
  process.exit(0);
}

const designIdx = args.indexOf("--design");
if (designIdx !== -1) {
  const q = args.slice(designIdx + 1).join(" ").trim();
  const terms = tokenize(q);
  if (!intel) {
    console.error("[query-brands] Missing data/design-intelligence.json");
    process.exit(1);
  }
  const brandHits = topMatches(brands, terms, ["slug", "name", "category", "theme"], 2).map(formatBrand);
  const reasoningHits = topMatches(intel.reasoning, terms, ["category", "style_priority", "color_mood"], 2);
  const paletteHits = topMatches(intel.palettes, terms, ["product_type", "notes"], 2);
  const styleHits = topMatches(intel.styles, terms, ["name", "keywords", "best_for"], 2);
  const chartHits = topMatches(intel.charts, terms, ["data_type", "keywords", "best_chart"], 2);

  console.log(
    JSON.stringify(
      {
        query: q,
        rtl_typography: pickRtlTypography(intel, q, reasoningHits[0]),
        mandatory_rtl_guardrails: [
          '<html lang="fa" dir="rtl"> (or lang="ar")',
          "letter-spacing: 0 on all Persian/Arabic text",
          "Logical CSS only (ms-*, me-*, ps-*, pe-*, text-start, border-s)",
          "Isolate numbers/hex/prices in .num-ltr + tabular-nums",
          "Run node scripts/rtl-lint.mjs before claiming done",
        ],
        recommended_reasoning: reasoningHits[0] || null,
        recommended_palette: paletteHits[0] || null,
        recommended_styles: styleHits.map((s) => ({
          name: s.name,
          preferred_mode: s.preferred_mode,
          best_for: s.best_for,
          avoid_for: s.avoid_for,
        })),
        closest_brand_systems: brandHits,
        chart_hint: chartHits[0]
          ? {
              data_type: chartHits[0].data_type,
              best_chart: chartHits[0].best_chart,
              rtl_rule: "Never mirror SVG chart X-axis or time-series direction in RTL; isolate tick values in .num-ltr.",
            }
          : null,
      },
      null,
      2
    )
  );
  process.exit(0);
}

const styleIdx = args.indexOf("--style");
if (styleIdx !== -1) {
  const q = args.slice(styleIdx + 1).join(" ").trim();
  const terms = tokenize(q);
  const hits = intel ? topMatches(intel.styles, terms, ["name", "keywords", "best_for"], 5) : [];
  console.log(JSON.stringify({ query: q, styles: hits, rtl_note: "Always enforce letter-spacing: 0 and logical CSS regardless of style." }, null, 2));
  process.exit(0);
}

const chartIdx = args.indexOf("--chart");
if (chartIdx !== -1) {
  const q = args.slice(chartIdx + 1).join(" ").trim();
  const terms = tokenize(q);
  const hits = intel ? topMatches(intel.charts, terms, ["data_type", "keywords", "best_chart"], 3) : [];
  console.log(
    JSON.stringify(
      {
        query: q,
        charts: hits,
        rtl_chart_rules: [
          "Never apply scale-x(-1) / rtl:-scale-x-100 to data charts or sparklines.",
          "Keep time-series axes left-to-right (chronological) and isolate axis numbers/deltas in .num-ltr with tabular-nums.",
        ],
      },
      null,
      2
    )
  );
  process.exit(0);
}

// Default: backward-compatible brand keyword search
const terms = tokenize(args.join(" "));
const ranked = topMatches(brands, terms, ["slug", "name", "category", "theme"], 5).map(formatBrand);
console.log(
  JSON.stringify(
    {
      query: terms.join(" "),
      matches: ranked,
      presets_available: presets.map((p) => p.slug),
    },
    null,
    2
  )
);
