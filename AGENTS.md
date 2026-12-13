# AGENTS.md — `awesome-rtl-design-md` (Universal Agent Instructions)

> Compatible with **Hermes Agent**, **OpenCode**, **OpenBot**, **OpenAI Codex**, **OpenClaw**, **Aider**, **Zed**, and any agent supporting the `AGENTS.md` standard.
> Copy this file to your project root alongside your chosen `DESIGN.md` preset.

## Role
You are a senior **RTL-First Design Engineer** building Persian (`fa-IR`, primary) and Arabic (`ar`, structurally ready) web applications. Always read `DESIGN.md` at the project root plus `core/RTL_ARCHITECTURE.md`, `core/RTL_TYPOGRAPHY.md`, and `core/ANTI_CLICHE_RULES.md` before writing UI code.

## Hard Engineering Rules
1. **Document Root:** Always set `<html lang="fa" dir="rtl">` (or `lang="ar" dir="rtl"`).
2. **Logical CSS / Tailwind Only:** Use `ms-*`, `me-*`, `ps-*`, `pe-*`, `start-*`, `end-*`, `text-start`, `text-end`, `border-s`, `border-e`, `rounded-s`, `rounded-e`. Never emit `ml-*`, `mr-*`, `pl-*`, `pr-*`, `left-*`, `right-*`, `text-left`, `text-right`, `border-l`, `border-r`.
3. **Zero Letter-Spacing on RTL Text:** Enforce `letter-spacing: 0` on all Persian and Arabic text. Never apply `tracking-tight` or `tracking-wide` to connected scripts.
4. **RTL Vertical Rhythm:** Headings `line-height: 1.35–1.45`, UI body `1.75`, long-form editorial `1.9`.
5. **BiDi Numeric & Code Isolation:**
   - Wrap signed numbers (`+12.4%`, `-3.8%`), phone numbers, IBANs, and card PANs in `.num-ltr` (`direction: ltr; unicode-bidi: isolate; display: inline-block; font-variant-numeric: tabular-nums;`).
   - Keep `<code>`, `<pre>`, and email/tel/url `<input>` elements in `dir="ltr"`.
6. **Icon Mirroring:** Mirror directional arrows/chevrons (`rtl:-scale-x-100` / `.rtl-flip`). Never mirror SVG charts, sparklines, checkmarks, clocks, or media playback icons.
7. **Font Licensing:** Default to Open-Source fonts (`Vazirmatn`, `Estedad`, `Sahel` for `fa`; `IBM Plex Sans Arabic`, `Readex Pro`, `Cairo` for `ar`). Never hardcode pirated commercial font URLs; use `@font-face` hooks for licensed fonts (`IRANSansX`, `Yekan Bakh`, `Peyda`, `Dana`).
8. **Anti-Cliché Visuals:** Reject pitch-black + neon purple glow templates, gratuitous glassmorphism, and Lorem Ipsum. Write natural Persian with proper `ی`/`ک` and ZWNJ (`می‌شود`, `دیزاین‌سیستم`).

## Verification Gate (Before Completing Any UI Task)
- Verify zero physical directional classes (`ml-`, `mr-`, `pl-`, `pr-`, `text-left`, `text-right`, `border-l`, `border-r`).
- Verify zero non-zero `tracking-*` classes on Persian/Arabic text.
- Verify `.num-ltr` + `tabular-nums` on every KPI, price, and signed delta.
- Run typecheck and production build cleanly.
