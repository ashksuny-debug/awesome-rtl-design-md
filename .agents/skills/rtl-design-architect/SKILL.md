---
name: rtl-design-architect
description: RTL-First Persian (fa-IR) and Arabic (ar) Design System Architect. Combines 15+ real brand DESIGN.md systems with 89 UI styles, 194 semantic palettes, 194 domain reasoning rules, 25 chart rules, zero-guessing live inspection, and strict RTL/BiDi verification.
---

# RTL Design Architect (`awesome-rtl-design-md`)

## 1. Token-Efficient Design Intelligence (Query Before Reading)
Never load all `brands/*/DESIGN.md` files into context. Always query the unified RTL Design Intelligence CLI first:

```bash
# Full RTL design synthesis (reasoning + palette + style + Persian/Arabic typography + closest brand)
node scripts/query-brands.mjs --design "fintech trading dashboard"

# Exact brand system lookup
node scripts/query-brands.mjs --brand x.ai

# Search 89 UI styles or 25 chart types with RTL rules
node scripts/query-brands.mjs --style "swiss minimal"
node scripts/query-brands.mjs --chart "trend over time"

# List all 15 brands, 5 presets, and intelligence counts
node scripts/query-brands.mjs --list
```

Then read **the entire** matched `brands/<slug>/DESIGN.md` (or `presets/<slug>/DESIGN.md`) plus `core/RTL_TYPOGRAPHY.md` before writing UI code.

## 2. Zero-Guessing Brand Faithfulness Protocol
When adapting or previewing a real brand in RTL:
1. **Read Full `DESIGN.md`:** Never rely only on hex summaries. Honor weight rules (e.g., `x.ai` weight `400` only), radius rules (`9999px` pills vs `8px` cards), elevation rules (zero shadows when hairline-only), and accent restraint.
2. **Extract Real Live Structure:** Before writing a brand showcase or landing page, extract the real live site's navigation, sections, copy structure, metrics, and footer (e.g., via `npx defuddle <url>` or live browsing). Never fabricate generic placeholder layouts.
3. **Local Visual Side-by-Side QA:** When running in a local agent with Chrome access (e.g., `browser-use/browser-harness` or Playwright), inspect both the live target site and the local RTL preview at `390px` (mobile) and `1280px` (desktop).

## 3. Non-Negotiable RTL & BiDi Rules
- Root element: `<html lang="fa" dir="rtl">` (or `lang="ar" dir="rtl"`).
- **Logical CSS / Tailwind Only:** `ms-*`, `me-*`, `ps-*`, `pe-*`, `start-*`, `end-*`, `text-start`, `text-end`, `border-s`, `border-e`. Never emit `ml-*`, `mr-*`, `pl-*`, `pr-*`, `left-*`, `right-*`, `text-left`, `text-right`.
- **Zero Letter-Spacing on RTL Text:** Enforce `letter-spacing: 0` on all Persian and Arabic text (connected cursive scripts break under negative or positive tracking).
- **BiDi Isolation:** Wrap numbers, percentages, hex codes (`#0a0a0a`), version tags, and English metadata in `.num-ltr` (`direction: ltr; unicode-bidi: isolate; display: inline-block;`).
- **Cross-OS Icon & Chart Safety:** Never use private-use glyphs (``, `U+F8FF`) or color emojis for UI navigation icons; use inline monochrome `<svg>`. Mirror directional arrows (`rtl:-scale-x-100`), **never** mirror data charts, sparklines, or checkmarks.
- **Natural Persian / Arabic Copy:** Use proper `ی`/`ک` and ZWNJ (`می‌شود`, `طراحی‌شده`), free of robotic AI filler phrases.

## 4. Mandatory Verification Gate (Before Claiming Done)
Run and pass every check before reporting completion:

```bash
node scripts/rtl-lint.mjs <target-file-or-dir>
```

For HTML files with inline `<script>`, extract and verify with `node --check`. Never report a task complete while any lint violation, syntax error, or unverified layout assumption remains.
