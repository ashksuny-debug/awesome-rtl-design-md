#!/usr/bin/env node
/**
 * awesome-rtl-design-md — Upstream Brand Sync & RTL Adaptation Pipeline
 *
 * Reads curated brand DESIGN.md specs from VoltAgent/awesome-design-md (MIT),
 * adapts each file into an RTL-First Persian & Arabic DESIGN.md under brands/<slug>/,
 * and builds brands/catalog.json with authentic extracted color palettes & metadata.
 *
 * Usage:
 *   node scripts/sync-brands.mjs [--source /path/to/awesome-design-md/design-md]
 */

import fs from "node:fs";
import path from "node:path";
import { execSync } from "node:child_process";
import os from "node:os";

const CURATED_BRANDS = [
  { slug: "vercel",     name: "Vercel",     category: "Developer Tools", theme: "light", btnStyle: "sharp",   radius: "6px",  desc_fa: "دقت معماری سیاه و سفید با خطوط ۱ پیکسلی و کنتراست بالا", desc_ar: "دقة معمارية بالأبيض والأسود مع حدود 1px وتباين حاد" },
  { slug: "linear.app", name: "Linear",     category: "Developer Tools", theme: "dark",  btnStyle: "soft",    radius: "8px",  desc_fa: "میز کار تاریک فوق‌مینیمال با تاکید نیلی و سرعت کیبورد", desc_ar: "مساحة عمل داكنة فائقة البساطة مع لمسة نيلية واختصارات" },
  { slug: "stripe",     name: "Stripe",     category: "Fintech",         theme: "light", btnStyle: "pill",    radius: "10px", desc_fa: "پلتفرم مالی مدرن با بنفش شاخص، سرمه‌ای عمیق و سایه‌های نرم", desc_ar: "منصة مالية حديثة بلون بنفسجي مميز وكحلي عميق وظلال ناعمة" },
  { slug: "apple",      name: "Apple",      category: "Consumer",        theme: "light", btnStyle: "pill",    radius: "18px", desc_fa: "گالری مینیمال، فضای سفید سخاوتمند و دکمه‌های کپسولی آبی", desc_ar: "بساطة المعرض، مساحات بيضاء رحبة وأزرار زرقاء كبسولية" },
  { slug: "claude",     name: "Claude",     category: "AI & LLM",        theme: "light", btnStyle: "soft",    radius: "12px", desc_fa: "کاغذ گرم و رنگ آجری آرام برای تجربه خوانش و گفتگوی هوش مصنوعی", desc_ar: "ورق دافئ ولمسة طينية هادئة لتجربة محادثة ذكاء اصطناعي مريحة" },
  { slug: "anthropic",  name: "Anthropic",  category: "AI & LLM",        theme: "light", btnStyle: "pill",    radius: "10px", desc_fa: "زیبایی‌شناسی تحریریه با کاغذ عاجی گرم و ترکیب تیتر کلاسیک", desc_ar: "جمالية تحريرية بورق عاجي دافئ وتوازن طباعي هادئ" },
  { slug: "notion",     name: "Notion",     category: "Productivity",    theme: "light", btnStyle: "soft",    radius: "6px",  desc_fa: "فضای مستندات و دانش با سلسله‌مراتب تمیز و تگ‌های رنگی ملایم", desc_ar: "مساحة مستندات ومعرفة بتسلسل واضح ووسوم هادئة" },
  { slug: "airbnb",     name: "Airbnb",     category: "E-Commerce",      theme: "light", btnStyle: "pill",    radius: "14px", desc_fa: "بازار اقامت و سفر تصویرمحور با رنگ مرجانی گرم و کارت‌های نرم", desc_ar: "منصة سفر وإقامة بصرية بلون مرجاني دافئ وبطاقات ناعمة" },
  { slug: "figma",      name: "Figma",      category: "Design",          theme: "light", btnStyle: "sharp",   radius: "8px",  desc_fa: "استودیو طراحی پویا با خطوط سیاه پررنگ و پالت پاستلی چندرنگ", desc_ar: "استوديو تصميم حيوي بحدود سوداء واضحة وألوان باستيل متناغمة" },
  { slug: "supabase",   name: "Supabase",   category: "Developer Tools", theme: "dark",  btnStyle: "soft",    radius: "6px",  desc_fa: "کنسول دیتابیس تاریک با سبز زمردی درخشان و جداول فنی دقیق", desc_ar: "لوحة قواعد بيانات داكنة بأخضر زمردي وجداول تقنية دقيقة" },
  { slug: "raycast",    name: "Raycast",    category: "Productivity",    theme: "dark",  btnStyle: "soft",    radius: "10px", desc_fa: "پالت فرمان سریع تاریک با سطح‌های شیشه‌ای ظریف و میانبرهای کیبورد", desc_ar: "منصة أوامر سريعة داكنة مع اختصارات لوحة مفاتيح واضحة" },
  { slug: "x.ai",       name: "x.ai",       category: "AI & LLM",        theme: "dark",  btnStyle: "outline", radius: "8px",  desc_fa: "بوم مشکی عمیق با دکمه‌های کپسولی دورخط سفید و صفر سایه", desc_ar: "خلفية سوداء عميقة مع أزرار كبسولية بإطار أبيض وبلا ظلال" },
  { slug: "cal",        name: "Cal.com",    category: "Productivity",    theme: "light", btnStyle: "soft",    radius: "12px", desc_fa: "تقویم و زمان‌بندی مدرن روی بوم سفید با دکمه‌های مشکی یکدست", desc_ar: "نظام جدولة حديث على خلفية بيضاء وأزرار سوداء نقية" },
  { slug: "cursor",     name: "Cursor",     category: "AI & LLM",        theme: "light", btnStyle: "soft",    radius: "8px",  desc_fa: "محیط کدنویسی هوشمند با بوم کرم گرم، جوهر زیتونی و نارنجی آتشین", desc_ar: "بيئة برمجة ذكية بخلفية دافئة وحبر زيتوني ولمسة برتقالية" },
  { slug: "spotify",    name: "Spotify",    category: "Consumer",        theme: "dark",  btnStyle: "pill",    radius: "8px",  desc_fa: "پلتفرم پخش موسیقی تاریک با دکمه‌های کپسولی سبز شاخص", desc_ar: "منصة موسيقى داكنة بأزرار تشغيل كبسولية خضراء مميزة" }
];

const REPO_ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");
const BRANDS_DIR = path.join(REPO_ROOT, "brands");

const FONT_MAP = [
  [/\b(?:Inter|Geist|SF Pro(?: Display| Text)?|Plus Jakarta Sans|DM Sans|Söhne|Sohne|Cal Sans|Mona Sans|Circular|Helvetica Neue|Helvetica|Roboto|Open Sans|Montserrat|Universal Sans)\b/gi, "Vazirmatn, 'IBM Plex Sans Arabic'"],
  [/\b(?:Newsreader|Playfair Display|Georgia|Merriweather|Reckless|Tiempos|Charter)\b/gi, "Amiri, Vazirmatn"],
  [/\b(?:Geist Mono|Fira Code|SF Mono|IBM Plex Mono|Menlo|Consolas)\b/gi, "JetBrains Mono"]
];

const PHYSICAL_MAP = [
  [/\bml-([\w.\[\]-]+)/g, "ms-$1"],
  [/\bmr-([\w.\[\]-]+)/g, "me-$1"],
  [/\bpl-([\w.\[\]-]+)/g, "ps-$1"],
  [/\bpr-([\w.\[\]-]+)/g, "pe-$1"],
  [/\btext-left\b/g, "text-start"],
  [/\btext-right\b/g, "text-end"],
  [/\bborder-l(?=\b|-)/g, "border-s"],
  [/\bborder-r(?=\b|-)/g, "border-e"],
  [/\brounded-l(?=\b|-)/g, "rounded-s"],
  [/\brounded-r(?=\b|-)/g, "rounded-e"],
  [/\btracking-(?:tighter|tight|wide|wider|widest)\b/g, "tracking-normal"]
];

function extractYamlColors(md) {
  const colors = {};
  const m = md.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (m) {
    const fm = m[1];
    const colorBlock = fm.match(/^colors:\s*\n((?:[ \t]+.+\n?)*)/m);
    if (colorBlock) {
      for (const line of colorBlock[1].split("\n")) {
        const kv = line.match(/^\s+([\w-]+):\s*["']?(#[0-9a-fA-F]{6})["']?/);
        if (kv) colors[kv[1].toLowerCase()] = kv[2].toLowerCase();
      }
    }
  }
  const allHex = [...new Set((md.match(/#[0-9a-fA-F]{6}\b/g) || []).map(h => h.toLowerCase()))];
  return { named: colors, allHex };
}

function pickPalette(meta, { named, allHex }) {
  const isDark = meta.theme === "dark";
  const get = (...keys) => {
    for (const k of keys) if (named[k]) return named[k];
    return null;
  };
  const fallbackCanvas = isDark ? "#0d0e11" : "#ffffff";
  const fallbackSurface = isDark ? "#17181c" : "#f7f7f5";
  const fallbackInk = isDark ? "#f5f5f5" : "#171717";
  const fallbackAccent = allHex.find(h => h !== "#ffffff" && h !== "#000000") || "#2563eb";

  // Explicit brand-faithful picks grounded in upstream DESIGN.md tokens
  const OVERRIDES = {
    "vercel":     { canvas: "#ffffff", surface: "#fafafa", recessed: "#f5f5f5", ink: "#171717", sec: "#4d4d4d", accent: "#171717", accentInk: "#ffffff", border: "#ebebeb" },
    "linear.app": { canvas: "#010102", surface: "#0f1011", recessed: "#18191d", ink: "#f7f8f8", sec: "#d0d6e0", accent: "#5e6ad2", accentInk: "#ffffff", border: "rgba(255,255,255,0.09)" },
    "stripe":     { canvas: "#ffffff", surface: "#f6f9fc", recessed: "#eef2f7", ink: "#0d253d", sec: "#273951", accent: "#533afd", accentInk: "#ffffff", border: "rgba(13,37,61,0.1)" },
    "apple":      { canvas: "#ffffff", surface: "#f5f5f7", recessed: "#e8e8ed", ink: "#1d1d1f", sec: "#515154", accent: "#0071e3", accentInk: "#ffffff", border: "rgba(29,29,31,0.1)" },
    "claude":     { canvas: "#faf9f5", surface: "#ffffff", recessed: "#e6dfd8", ink: "#141413", sec: "#3d3d3a", accent: "#cc785c", accentInk: "#ffffff", border: "rgba(20,20,19,0.1)" },
    "anthropic":  { canvas: "#faf9f5", surface: "#f5f4ed", recessed: "#e8e6dc", ink: "#141413", sec: "#30302e", accent: "#141413", accentInk: "#faf9f5", border: "#dedcd1" },
    "notion":     { canvas: "#ffffff", surface: "#f7f6f3", recessed: "#efeee9", ink: "#0a1530", sec: "#37352f", accent: "#0075de", accentInk: "#ffffff", border: "rgba(55,53,47,0.12)" },
    "airbnb":     { canvas: "#ffffff", surface: "#ffffff", recessed: "#f7f7f7", ink: "#222222", sec: "#595959", accent: "#ff385c", accentInk: "#ffffff", border: "#dddddd" },
    "figma":      { canvas: "#ffffff", surface: "#f7f7f5", recessed: "#dceeb1", ink: "#000000", sec: "#333333", accent: "#000000", accentInk: "#ffffff", border: "#000000", extra: ["#dceeb1", "#c5b0f4", "#f4ecd6"] },
    "supabase":   { canvas: "#171717", surface: "#212121", recessed: "#2a2a2a", ink: "#ededed", sec: "#9a9a9a", accent: "#3ecf8e", accentInk: "#111111", border: "rgba(255,255,255,0.1)" },
    "raycast":    { canvas: "#07080a", surface: "#101111", recessed: "#1b1d1e", ink: "#ffffff", sec: "#a8aeb5", accent: "#ff6363", accentInk: "#ffffff", border: "#242728" },
    "x.ai":       { canvas: "#0a0a0a", surface: "#191919", recessed: "#212327", ink: "#ffffff", sec: "#a1a6ad", accent: "#ffffff", accentInk: "#0a0a0a", border: "rgba(255,255,255,0.16)" },
    "cal":        { canvas: "#ffffff", surface: "#f8f9fa", recessed: "#f3f4f6", ink: "#111111", sec: "#374151", accent: "#111111", accentInk: "#ffffff", border: "#e5e7eb" },
    "cursor":     { canvas: "#f7f7f4", surface: "#ffffff", recessed: "#e6e5e0", ink: "#26251e", sec: "#5a5852", accent: "#f54e00", accentInk: "#ffffff", border: "rgba(38,37,30,0.12)" },
    "spotify":    { canvas: "#121212", surface: "#181818", recessed: "#242424", ink: "#ffffff", sec: "#b3b3b3", accent: "#1ed760", accentInk: "#000000", border: "rgba(255,255,255,0.08)" }
  };

  if (OVERRIDES[meta.slug]) return OVERRIDES[meta.slug];
  return {
    canvas: get("canvas", "background") || fallbackCanvas,
    surface: get("surface-card", "surface") || fallbackSurface,
    recessed: get("surface-soft", "surface-recessed") || fallbackSurface,
    ink: get("ink", "text-primary") || fallbackInk,
    sec: get("body", "muted") || fallbackInk,
    accent: get("primary", "brand-accent", "accent") || fallbackAccent,
    accentInk: "#ffffff",
    border: get("hairline", "border") || "rgba(128,128,128,0.18)"
  };
}

function adaptDesignMd(raw, meta) {
  let out = raw;
  // 1. Inject RTL metadata into YAML frontmatter or prepend one
  const rtlHeader = [
    `direction: rtl`,
    `locales: ["fa-IR", "ar-AE", "ar-SA"]`,
    `upstream_source: "VoltAgent/awesome-design-md/design-md/${meta.slug}/DESIGN.md"`,
    `rtl_adapted_by: "awesome-rtl-design-md (scripts/sync-brands.mjs)"`
  ].join("\n");

  if (out.startsWith("---\n") || out.startsWith("---\r\n")) {
    out = out.replace(/^---\r?\n/, `---\n${rtlHeader}\n`);
  } else {
    out = `---\nname: ${meta.slug}\n${rtlHeader}\n---\n\n${out}`;
  }

  // 2. Zero out negative/positive letterSpacing in YAML & CSS
  out = out.replace(/(letterSpacing:\s*["']?)(-?[\d.]+(?:px|em|rem))(["']?)/gi, "$10$3");
  out = out.replace(/(letter-spacing:\s*)(-?[\d.]+(?:px|em|rem))/gi, "$10");

  // 3. Map proprietary LTR fonts to Persian/Arabic OSS stacks
  for (const [rx, rep] of FONT_MAP) out = out.replace(rx, rep);

  // 4. Convert physical classes to logical equivalents
  for (const [rx, rep] of PHYSICAL_MAP) out = out.replace(rx, rep);

  // 5. Append mandatory RTL & BiDi guardrails
  out += `

---

## RTL-First Adaptation Rules (Persian & Arabic)

- **Document Direction:** Always set \`<html lang="fa" dir="rtl">\` (or \`lang="ar" dir="rtl"\`).
- **Zero Letter-Spacing:** Connected Arabic/Persian script MUST keep \`letter-spacing: 0\` across all headings, labels, and buttons.
- **Logical Layout Only:** Use CSS logical properties (\`margin-inline-start\`, \`padding-inline-end\`, \`text-align: start\`) and Tailwind logical classes (\`ms-*\`, \`me-*\`, \`ps-*\`, \`pe-*\`, \`start-*\`, \`end-*\`).
- **BiDi & Tabular Numbers:** Wrap signed percentages, currency deltas, phone numbers, and code snippets in \`.num-ltr { direction: ltr; unicode-bidi: isolate; font-variant-numeric: tabular-nums; }\`.
- **Attribution:** Adapted under the MIT License from \`VoltAgent/awesome-design-md/design-md/${meta.slug}/DESIGN.md\`.
`;
  return out;
}

// Parse --source arg or clone upstream into temp dir
const srcIdx = process.argv.indexOf("--source");
let sourceDir = srcIdx !== -1 ? process.argv[srcIdx + 1] : null;
let tmpDir = null;

if (!sourceDir) {
  tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), "upstream-design-md-"));
  execSync(`git clone --depth 1 --filter=blob:none --sparse https://github.com/VoltAgent/awesome-design-md.git "${tmpDir}"`, { stdio: "inherit" });
  execSync(`git -C "${tmpDir}" sparse-checkout set design-md`, { stdio: "inherit" });
  sourceDir = path.join(tmpDir, "design-md");
}

fs.mkdirSync(BRANDS_DIR, { recursive: true });
const catalog = [];

for (const meta of CURATED_BRANDS) {
  const upstreamFile = path.join(sourceDir, meta.slug, "DESIGN.md");
  if (!fs.existsSync(upstreamFile)) {
    console.warn(`[sync-brands] Skipping missing upstream brand: ${meta.slug}`);
    continue;
  }
  const raw = fs.readFileSync(upstreamFile, "utf8");
  const extracted = extractYamlColors(raw);
  const palette = pickPalette(meta, extracted);
  const adapted = adaptDesignMd(raw, meta);

  const outDir = path.join(BRANDS_DIR, meta.slug);
  fs.mkdirSync(outDir, { recursive: true });
  fs.writeFileSync(path.join(outDir, "DESIGN.md"), adapted, "utf8");

  catalog.push({
    slug: meta.slug,
    name: meta.name,
    category: meta.category,
    theme: meta.theme,
    btnStyle: meta.btnStyle,
    radius: meta.radius,
    desc_fa: meta.desc_fa,
    desc_ar: meta.desc_ar,
    palette,
    upstream_hexes: extracted.allHex.slice(0, 6),
    lines: adapted.split(/\r?\n/).length,
    design_md: `brands/${meta.slug}/DESIGN.md`
  });
}

fs.writeFileSync(path.join(BRANDS_DIR, "catalog.json"), JSON.stringify(catalog, null, 2), "utf8");

if (tmpDir) fs.rmSync(tmpDir, { recursive: true, force: true });

console.log(`[sync-brands] SUCCESS — Adapted ${catalog.length} brands into brands/ and generated brands/catalog.json.`);
