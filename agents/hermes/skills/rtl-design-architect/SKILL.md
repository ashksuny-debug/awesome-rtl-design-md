---
name: rtl-design-architect
description: Use whenever designing, building, styling, or refactoring Persian (fa) or Arabic (ar) RTL web interfaces, DESIGN.md specs, Tailwind CSS/CSS tokens, dashboards, landing pages, or UI components. Enforces logical CSS, zero letter-spacing on cursive scripts, .num-ltr BiDi isolation, license-safe Persian/Arabic fonts, and anti-cliché visual craft.
---

# RTL Design System Architect (Hermes Agent Skill)

> **Installation:** Copy this entire `rtl-design-architect/` folder to `~/.hermes/skills/rtl-design-architect/` (or add the repo's `agents/hermes/skills` path under `skills.external_dirs` in `~/.hermes/config.yaml`). Invoke explicitly via `/rtl-design-architect` or let Hermes auto-trigger on Persian/Arabic UI tasks.

## When to Use
- Creating a new Persian (`fa`) or Arabic (`ar`) web app, landing page, dashboard, or component library.
- Writing or adapting a `DESIGN.md` blueprint or CSS/Tailwind v4 theme tokens.
- Auditing and fixing RTL layout bugs, broken BiDi numbers, or fractured Persian typography.

## 5-Stage Design Workflow
1. **Diagnose Project DNA:** Identify domain, persona, information density, 3 "We Are" traits, 3 "We Are Not" anti-patterns, and locale scope (`fa-IR` Jalali/Toman + optional `ar` Gregorian/AED/SAR).
2. **Synthesize Multi-Reference Structure:** Combine workbench layout discipline, trust hierarchy, and surface warmth without cloning any single brand.
3. **Lock Anti-Cliché Visual Identity:** Ban pitch-black + neon purple defaults and gratuitous glassmorphism. Build a 60/30/10 palette with stepped neutral surfaces, WCAG AA+ ink contrast (`>= 4.5:1`), 1 signature brand accent, and pure semantic status colors (emerald/crimson/amber strictly for data/state).
4. **Enforce Non-Negotiable RTL & Typography Rules:**
   - Root `<html lang="fa" dir="rtl">` (or `lang="ar" dir="rtl"`).
   - 100% logical properties (`ms-*`, `me-*`, `ps-*`, `pe-*`, `start-*`, `end-*`, `text-start`, `text-end`, `border-s`, `border-e`). Zero `ml-*`, `mr-*`, `left-*`, `right-*`, `text-left`, `text-right`.
   - `letter-spacing: 0` on all Persian/Arabic text—never `tracking-tight` or `tracking-wide`.
   - Line-height floors: `1.35–1.45` headings, `1.75` UI body, `1.9` editorial reading.
   - `.num-ltr` (`direction: ltr; unicode-bidi: isolate; display: inline-block; font-variant-numeric: tabular-nums;`) on every signed delta, price delta, phone number, IBAN, and ID.
   - `dir="ltr"` on `<code>`, `<pre>`, and `email`/`tel`/`url` inputs.
   - Mirror only directional arrows/chevrons (`.rtl-flip`); never mirror charts, checkmarks, clocks, or media controls.
   - Default to Open-Source fonts (`Vazirmatn`, `Estedad`, `Sahel` for `fa`; `IBM Plex Sans Arabic`, `Readex Pro`, `Cairo` for `ar`). Provide `@font-face` hooks only for commercial Persian fonts.
   - Use authentic Persian copy with proper `ی`/`ک` and ZWNJ (`می‌شود`, `دیزاین‌سیستم`).
5. **Gated Verification:** Output `DESIGN.md` -> CSS/Tailwind tokens -> components, then run a final diff audit for banned physical classes, banned tracking classes, BiDi isolation, and passing TypeScript/build checks.
