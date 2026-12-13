# GEMINI.md — Gemini CLI Instructions (`awesome-rtl-design-md`)

> Place this file at your project root as `GEMINI.md` alongside `DESIGN.md`.

## UI & RTL Architecture
This project follows an **RTL-First** design system (`fa-IR` primary, `ar` ready). Always read `DESIGN.md` and `core/` (`RTL_ARCHITECTURE.md`, `RTL_TYPOGRAPHY.md`, `ANTI_CLICHE_RULES.md`) before generating or modifying UI code.

## Non-Negotiable Rules
- **Root Direction:** Always `<html lang="fa" dir="rtl">` (or `lang="ar" dir="rtl"`).
- **Logical CSS / Tailwind Only:** Use `ms-*`, `me-*`, `ps-*`, `pe-*`, `start-*`, `end-*`, `text-start`, `text-end`, `border-s`, `border-e`. Ban `ml-*`, `mr-*`, `pl-*`, `pr-*`, `left-*`, `right-*`, `text-left`, `text-right`, `border-l`, `border-r`.
- **Cursive Typography:** Enforce `letter-spacing: 0` on all Persian and Arabic text (`tracking-tight`/`tracking-wide` banned). Maintain `1.35–1.45` heading line-height, `1.75` UI body, `1.9` editorial reading, and `tabular-nums` for numbers and tables.
- **BiDi Isolation:** Wrap signed numbers (`+12.4%`, `-3.8%`), phone numbers, IBANs, and IDs in `.num-ltr` (`direction: ltr; unicode-bidi: isolate; display: inline-block;`). Keep `<code>`, `<pre>`, and `email/tel/url` inputs in `dir="ltr"`.
- **Icon Mirroring:** Flip only directional arrows/chevrons (`.rtl-flip`); never flip SVG charts, checkmarks, clocks, or media controls.
- **Fonts & Anti-Cliché Craft:** Default to OSS fonts (`Vazirmatn`, `Estedad`, `Sahel` / `IBM Plex Sans Arabic`, `Readex Pro`). Never generate pitch-black + neon-purple AI templates or Lorem Ipsum. Use proper Persian `ی`/`ک` and ZWNJ (`می‌شود`).

## Verification Gate
Before finishing any UI change, verify zero physical directional classes, zero broken tracking on RTL text, clean BiDi isolation, and passing TypeScript/build checks.
