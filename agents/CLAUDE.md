# CLAUDE.md — Claude Code Instructions (`awesome-rtl-design-md`)

> Place this file at your project root as `CLAUDE.md` alongside `DESIGN.md`.

## UI & RTL Architecture
This project is **RTL-First** (`fa-IR` primary, `ar` ready). Read `DESIGN.md` and `core/` (`RTL_ARCHITECTURE.md`, `RTL_TYPOGRAPHY.md`, `ANTI_CLICHE_RULES.md`) before generating or modifying any frontend code.

## Non-Negotiable Rules
- **Root Direction:** `<html lang="fa" dir="rtl">` (or `lang="ar" dir="rtl"`).
- **Logical Properties Only:** Always use `ms-*`, `me-*`, `ps-*`, `pe-*`, `start-*`, `end-*`, `text-start`, `text-end`, `border-s`, `border-e`. Never use `ml-*`, `mr-*`, `pl-*`, `pr-*`, `left-*`, `right-*`, `text-left`, `text-right`, `border-l`, `border-r`.
- **Typography:** Enforce `letter-spacing: 0` on all Persian/Arabic text (never `tracking-tight`/`tracking-wide`). Use `leading-[1.4]` for headings, `leading-[1.75]` for UI body, `leading-[1.9]` for long-form prose, and `tabular-nums` for numbers and tables.
- **BiDi Safety:** Wrap signed deltas (`+12.4%`, `-3.8%`), phone numbers, IBANs, and IDs in `.num-ltr` (`direction: ltr; unicode-bidi: isolate; display: inline-block;`). Keep `<code>`, `<pre>`, and `email/tel/url` inputs in `dir="ltr"`.
- **Icon Mirroring:** Mirror directional arrows/chevrons (`.rtl-flip`). Never mirror SVG charts, checkmarks, clocks, or media controls.
- **Fonts & Anti-Cliché Craft:** Default to OSS fonts (`Vazirmatn`, `Estedad`, `Sahel` / `IBM Plex Sans Arabic`, `Readex Pro`). Never generate pitch-black + neon-purple AI templates or Lorem Ipsum. Use proper Persian `ی`/`ک` and ZWNJ (`می‌شود`).

## Verification Before Completion
Audit your diff for zero physical directional classes, zero `tracking-*` on RTL text, proper `.num-ltr` wrappers, and passing TypeScript/build checks.
