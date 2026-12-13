#!/usr/bin/env node
/**
 * awesome-rtl-design-md — Universal LTR-to-RTL DESIGN.md Adapter (scripts/rtl-adapt.mjs)
 *
 * Converts ANY English/LTR DESIGN.md (including all presets from VoltAgent/awesome-design-md)
 * into a production-ready RTL-First Persian (fa) & Arabic (ar) DESIGN.md.
 *
 * Zero external dependencies (Node.js 18+).
 *
 * Usage:
 *   node scripts/rtl-adapt.mjs <input-file-or-url> [--out DESIGN.rtl.md] [--locale fa|ar] [--font-style ui|editorial|luxury]
 *
 * Examples:
 *   node scripts/rtl-adapt.mjs ./stripe-DESIGN.md --out ./DESIGN.md
 *   node scripts/rtl-adapt.mjs https://raw.githubusercontent.com/VoltAgent/awesome-design-md/main/design-md/linear/DESIGN.md --out ./DESIGN.md --locale fa
 */

import fs from "node:fs";
import path from "node:path";

const args = process.argv.slice(2);
if (args.length === 0 || args.includes("--help") || args.includes("-h")) {
  console.log(`
awesome-rtl-design-md — Universal RTL DESIGN.md Adapter (v1.2.0)

Usage:
  node scripts/rtl-adapt.mjs <input-file-or-url> [options]

Options:
  --out <path>           Output path (default: DESIGN.rtl.md)
  --locale <fa|ar>       Primary RTL locale (default: fa)
  --font-style <style>   Font pairing profile: ui | editorial | luxury (default: ui)
  --help, -h             Show this help message
`);
  process.exit(0);
}

const inputArg = args[0];
const getFlag = (name, fallback) => {
  const idx = args.indexOf(name);
  return idx !== -1 && args[idx + 1] ? args[idx + 1] : fallback;
};

const outPath = getFlag("--out", "DESIGN.rtl.md");
const locale = getFlag("--locale", "fa").toLowerCase() === "ar" ? "ar" : "fa";
const fontStyle = getFlag("--font-style", "ui").toLowerCase();

const FONT_STACKS = {
  fa: {
    ui: {
      sans: "'Vazirmatn', 'Inter', system-ui, -apple-system, sans-serif",
      display: "'Estedad', 'Vazirmatn', 'Inter', system-ui, sans-serif",
      commercialHint: "IRANSansX / Yekan Bakh / Peyda",
    },
    editorial: {
      sans: "'Vazirmatn', 'Inter', system-ui, sans-serif",
      display: "'Estedad', 'Lalezar', 'Vazirmatn', sans-serif",
      commercialHint: "Kalameh / Peyda + IRANSansX",
    },
    luxury: {
      sans: "'Vazirmatn', 'Inter', system-ui, sans-serif",
      display: "'Sahel', 'Estedad', 'Vazirmatn', sans-serif",
      commercialHint: "Peyda / Pelak + Dana",
    },
  },
  ar: {
    ui: {
      sans: "'IBM Plex Sans Arabic', 'Inter', system-ui, sans-serif",
      display: "'IBM Plex Sans Arabic', 'Cairo', system-ui, sans-serif",
      commercialHint: "IBM Plex Sans Arabic / Readex Pro (OFL)",
    },
    editorial: {
      sans: "'Noto Sans Arabic', 'Inter', system-ui, sans-serif",
      display: "'Cairo', 'Noto Sans Arabic', sans-serif",
      commercialHint: "Cairo + Noto Sans Arabic (OFL)",
    },
    luxury: {
      sans: "'Readex Pro', 'Inter', system-ui, sans-serif",
      display: "'Readex Pro', 'IBM Plex Sans Arabic', sans-serif",
      commercialHint: "Readex Pro (OFL)",
    },
  },
};

const selectedFonts = (FONT_STACKS[locale] && FONT_STACKS[locale][fontStyle]) || FONT_STACKS.fa.ui;

async function loadInput(src) {
  if (/^https?:\/\//i.test(src)) {
    const res = await fetch(src);
    if (!res.ok) {
      throw new Error(`Failed to fetch URL (${res.status} ${res.statusText}): ${src}`);
    }
    return await res.text();
  }
  if (!fs.existsSync(src)) {
    throw new Error(`Input file not found: ${src}`);
  }
  return fs.readFileSync(src, "utf8");
}

function adaptDesignMd(raw) {
  const stats = {
    letterSpacingFixes: 0,
    lineHeightFixes: 0,
    physicalClassFixes: 0,
    trackingClassRemoved: 0,
    fontMappings: 0,
    yamlInjected: false,
  };

  let text = raw.replace(/\r\n/g, "\n");

  // 1. Ensure or enrich YAML frontmatter with RTL metadata
  const fmMatch = text.match(/^---\n([\s\S]*?)\n---\n/);
  if (fmMatch) {
    let fm = fmMatch[1];
    if (!/^direction:/m.test(fm)) {
      fm += `\ndirection: rtl`;
      stats.yamlInjected = true;
    } else {
      fm = fm.replace(/^direction:\s*.+$/m, "direction: rtl");
    }
    if (!/^locales:/m.test(fm)) {
      fm += locale === "fa" ? `\nlocales: ["fa-IR", "ar-AE"]` : `\nlocales: ["ar-AE", "ar-SA", "fa-IR"]`;
    }
    if (!/^rtl_adapter:/m.test(fm)) {
      fm += `\nrtl_adapter: "awesome-rtl-design-md/v1.2.0"`;
    }
    text = `---\n${fm}\n---\n` + text.slice(fmMatch[0].length);
  } else {
    const header = [
      "---",
      'version: "1.0"',
      "direction: rtl",
      locale === "fa" ? 'locales: ["fa-IR", "ar-AE"]' : 'locales: ["ar-AE", "ar-SA", "fa-IR"]',
      'rtl_adapter: "awesome-rtl-design-md/v1.2.0"',
      `rtl_font_sans: "${selectedFonts.sans}"`,
      `rtl_font_display: "${selectedFonts.display}"`,
      "---",
      "",
    ].join("\n");
    text = header + text;
    stats.yamlInjected = true;
  }

  // 2. Zero out all non-zero letterSpacing / letter-spacing (protects cursive Arabic/Persian glyphs)
  text = text.replace(/(letter-?spacing\s*:\s*)(["']?)(-?\d*\.?\d+(?:px|em|rem|%))(["']?)/gi, (_, k, q1, val, q2) => {
    if (parseFloat(val) === 0) return `${k}${q1}${val}${q2}`;
    stats.letterSpacingFixes++;
    return `${k}${q1}0${q2}`;
  });

  // 3. Upgrade tight Latin line-heights (< 1.35 -> 1.4, 1.35..1.55 -> 1.75 where body-like)
  text = text.replace(/(line-?height\s*:\s*)(["']?)(\d+\.\d+)(["']?)/gi, (_, k, q1, val, q2) => {
    const num = parseFloat(val);
    if (num > 0 && num < 1.35) {
      stats.lineHeightFixes++;
      return `${k}${q1}1.4${q2}`;
    }
    if (num >= 1.35 && num <= 1.55) {
      stats.lineHeightFixes++;
      return `${k}${q1}1.75${q2}`;
    }
    return `${k}${q1}${val}${q2}`;
  });

  // 4. Prepend RTL OSS font stack to common Latin sans/serif declarations (skip monospace)
  text = text.replace(/(font-?family\s*:\s*)(["']?)([^;\n"']+)(["']?)/gi, (full, k, q1, val, q2) => {
    if (/mono|code|consolas|menlo|courier/i.test(val)) return full;
    if (/vazirmatn|estedad|sahel|ibm plex sans arabic|readex pro|cairo|noto sans arabic/i.test(val)) return full;
    stats.fontMappings++;
    return `${k}${q1}${selectedFonts.sans}${q2}`;
  });

  // 5. Replace banned physical Tailwind directional classes with logical equivalents
  const physicalMap = [
    [/\bml-([\w.\[\]-]+)/g, "ms-$1"],
    [/\bmr-([\w.\[\]-]+)/g, "me-$1"],
    [/\bpl-([\w.\[\]-]+)/g, "ps-$1"],
    [/\bpr-([\w.\[\]-]+)/g, "pe-$1"],
    [/\btext-left\b/g, "text-start"],
    [/\btext-right\b/g, "text-end"],
    [/\bborder-l(-[\w.\[\]-]+)?\b/g, "border-s$1"],
    [/\bborder-r(-[\w.\[\]-]+)?\b/g, "border-e$1"],
    [/\brounded-l(-[\w]+)?\b/g, "rounded-s$1"],
    [/\brounded-r(-[\w]+)?\b/g, "rounded-e$1"],
  ];

  for (const [regex, replacement] of physicalMap) {
    text = text.replace(regex, (...m) => {
      stats.physicalClassFixes++;
      return m[0].replace(regex, replacement);
    });
  }

  // 6. Remove tracking-tight / tracking-wide classes
  text = text.replace(/\btracking-(?:tighter|tight|wide|wider|widest)\b/g, () => {
    stats.trackingClassRemoved++;
    return "tracking-normal";
  });

  // 7. Append Non-Negotiable RTL & BiDi Adaptation Layer (if not already present)
  if (!text.includes("## RTL-First & BiDi Adaptation Layer")) {
    const appendix = `

---

## RTL-First & BiDi Adaptation Layer (Auto-Injected by \`awesome-rtl-design-md\`)

> This \`DESIGN.md\` has been adapted for **${locale === "fa" ? "Persian (`fa-IR`, primary) & Arabic (`ar`)" : "Arabic (`ar`, primary) & Persian (`fa-IR`)"}** RTL engineering.

1. **Document Root:** Always render \`<html lang="${locale}" dir="rtl">\`.
2. **Zero Letter-Spacing:** Maintain \`letter-spacing: 0\` across all Persian/Arabic headings, labels, and body copy to preserve connected cursive glyphs.
3. **Logical CSS / Tailwind Only:** Use \`ms-*\`, \`me-*\`, \`ps-*\`, \`pe-*\`, \`start-*\`, \`end-*\`, \`text-start\`, \`text-end\`, \`border-s\`, \`border-e\`. Run \`node scripts/rtl-lint.mjs src\` before shipping.
4. **Font Stack:**
   - **Open-Source Default:** Display \`${selectedFonts.display}\` | Body \`${selectedFonts.sans}\`
   - **Optional Licensed Upgrade:** \`${selectedFonts.commercialHint}\` (plug in via local \`@font-face\`; never commit commercial binaries).
5. **BiDi Numeric & Code Isolation:**
   - Wrap signed percentages (\`+12.4%\`, \`-3.8%\`), phones, IBANs, and IDs in \`.num-ltr\` (\`direction: ltr; unicode-bidi: isolate; display: inline-block; font-variant-numeric: tabular-nums;\`).
   - Keep \`<code>\`, \`<pre>\`, and \`email/tel/url\` inputs in \`dir="ltr"\`.
6. **Selective Icon Mirroring:** Mirror directional arrows/chevrons (\`.rtl-flip\`); never mirror charts, sparklines, checkmarks, clocks, or media controls.
`;
    text += appendix;
  }

  return { adapted: text, stats };
}

try {
  const raw = await loadInput(inputArg);
  const { adapted, stats } = adaptDesignMd(raw);
  const outDir = path.dirname(path.resolve(outPath));
  fs.mkdirSync(outDir, { recursive: true });
  fs.writeFileSync(outPath, adapted, "utf8");

  console.log(`[rtl-adapt] Successfully generated RTL DESIGN.md -> ${outPath}`);
  console.log(`  • Locale / Font Profile : ${locale} / ${fontStyle}`);
  console.log(`  • letter-spacing -> 0   : ${stats.letterSpacingFixes} fix(es)`);
  console.log(`  • line-height upgraded  : ${stats.lineHeightFixes} fix(es)`);
  console.log(`  • Latin fonts mapped    : ${stats.fontMappings} mapping(s)`);
  console.log(`  • Physical -> Logical   : ${stats.physicalClassFixes} class fix(es)`);
  console.log(`  • tracking-* neutralized: ${stats.trackingClassRemoved} fix(es)`);
} catch (err) {
  console.error(`[rtl-adapt] ERROR: ${err.message}`);
  process.exit(1);
}
