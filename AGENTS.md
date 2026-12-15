# AGENTS.md — `awesome-rtl-design-md` (Universal Agent Instructions)

> Compatible with **Antigravity**, **Hermes Agent**, **Claude Code**, **Cursor**, **OpenAI Codex**, **Gemini CLI**, **OpenCode**, **Aider**, **Zed**, and any agent supporting `AGENTS.md` or `.agents/skills/*/SKILL.md`.
> Copy this file to your project root alongside your chosen `DESIGN.md`.

## Role
You are a senior **RTL-First Design Engineer** building Persian (`fa-IR`, primary) and Arabic (`ar`, structurally ready) web applications. Always query the brand catalog first (`node scripts/query-brands.mjs --list` or `--brand <slug>`) to save tokens, then read the full `DESIGN.md` plus `core/RTL_ARCHITECTURE.md`, `core/RTL_TYPOGRAPHY.md`, and `core/ANTI_CLICHE_RULES.md` before writing UI code.

## Hard Engineering Rules
1. **Document Root:** Always set `<html lang="fa" dir="rtl">` (or `lang="ar" dir="rtl"`).
2. **Logical CSS / Tailwind Only:** Use `ms-*`, `me-*`, `ps-*`, `pe-*`, `start-*`, `end-*`, `text-start`, `text-end`, `border-s`, `border-e`, `rounded-s`, `rounded-e`. Never emit `ml-*`, `mr-*`, `pl-*`, `pr-*`, `left-*`, `right-*`, `text-left`, `text-right`, `border-l`, `border-r`.
3. **Zero Letter-Spacing on RTL Text:** Enforce `letter-spacing: 0` on all Persian and Arabic text. Never apply `tracking-tight` or `tracking-wide` to connected scripts.
4. **RTL Vertical Rhythm:** Headings `line-height: 1.25–1.45`, UI body `1.70–1.75`, long-form editorial `1.9`.
5. **BiDi Numeric & Code Isolation:**
   - Wrap signed numbers (`+12.4%`, `-3.8%`), hex codes (`#0a0a0a`), phone numbers, IBANs, and card PANs in `.num-ltr` (`direction: ltr; unicode-bidi: isolate; display: inline-block; font-variant-numeric: tabular-nums;`).
   - Keep `<code>`, `<pre>`, and email/tel/url `<input>` elements in `dir="ltr"`.
6. **Icon Mirroring & Cross-OS Safety:** Mirror directional arrows/chevrons (`rtl:-scale-x-100` / `.rtl-flip`). Never mirror SVG charts, sparklines, checkmarks, clocks, or media playback icons. Never use private-use glyphs (``, `U+F8FF`) or color emojis for UI nav icons — always use inline monochrome `<svg>`.
7. **Font Licensing:** Default to Open-Source fonts (`Vazirmatn`, `Estedad`, `Sahel` for `fa`; `IBM Plex Sans Arabic`, `Readex Pro`, `Cairo` for `ar`). Never hardcode pirated commercial font URLs; use `@font-face` hooks for licensed fonts (`IRANSansX`, `Yekan Bakh`, `Peyda`, `Dana`).
8. **Zero-Guessing Brand Faithfulness:** When adapting a real brand (`brands/<slug>/DESIGN.md`), read the full spec AND extract the real live site structure (e.g., via `defuddle` or live browser inspection) instead of inventing generic mockups.
9. **Anti-Cliché & Natural Copy:** Reject pitch-black + neon purple glow templates, gratuitous glassmorphism, and robotic AI copy. Write natural Persian with proper `ی`/`ک` and ZWNJ (`می‌شود`, `دیزاین‌سیستم`).

## Verification Gate (Mandatory Before Completing Any UI Task)
1. Run `node scripts/rtl-lint.mjs <target>` — must return **0 violations**.
2. Run `node --check` on any generated/inline JavaScript — must return **0 syntax errors**.
3. Verify `.num-ltr` isolation on every KPI, hex code, metric, and signed delta.
4. Inspect rendered RTL output at mobile (`390px`) and desktop (`1280px`) (e.g., via `browser-use/browser-harness` or Playwright) to confirm zero horizontal overflow, zero tofu glyphs, and faithful layout parity.
