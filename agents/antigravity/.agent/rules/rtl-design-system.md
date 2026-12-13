---
description: Non-negotiable RTL-First Persian & Arabic design system rules for Antigravity workspaces.
---

# Antigravity Workspace Rule — `awesome-rtl-design-md`

> **Installation:** Copy this file to `<workspace-root>/.agent/rules/rtl-design-system.md`.

Always obey `DESIGN.md` in the workspace root and the core specifications (`core/RTL_ARCHITECTURE.md`, `core/RTL_TYPOGRAPHY.md`, `core/ANTI_CLICHE_RULES.md`) on every UI edit.

## Mandatory Constraints
1. **HTML Direction:** Always `<html lang="fa" dir="rtl">` (or `lang="ar" dir="rtl"`).
2. **Logical Utilities Only:** Use `ms-*`, `me-*`, `ps-*`, `pe-*`, `start-*`, `end-*`, `text-start`, `text-end`, `border-s`, `border-e`, `rounded-s`, `rounded-e`. Never use `ml-*`, `mr-*`, `pl-*`, `pr-*`, `left-*`, `right-*`, `text-left`, `text-right`, `border-l`, `border-r`.
3. **Zero Letter-Spacing on RTL Scripts:** Keep `letter-spacing: 0` on all Persian and Arabic text. Never apply `tracking-tight` or `tracking-wide`.
4. **Line-Height & Numerals:** Use `1.35–1.45` on headings, `1.75` on UI copy, `1.9` on editorial text, and `tabular-nums` on all prices, KPIs, and table columns.
5. **BiDi Isolation:** Wrap signed numbers (`+12.4%`, `-3.8%`), phone numbers, IBANs, and order IDs in `.num-ltr` (`direction: ltr; unicode-bidi: isolate; display: inline-block;`). Keep `<code>`, `<pre>`, and `email/tel/url` inputs in `dir="ltr"`.
6. **Icon Mirroring:** Flip directional arrows/chevrons (`rtl:-scale-x-100`); never flip SVG charts, checkmarks, clocks, or media playback controls.
7. **Fonts & Anti-Cliché Craft:** Default to open-source fonts (`Vazirmatn`, `Estedad`, `Sahel` / `IBM Plex Sans Arabic`, `Readex Pro`). Never generate pitch-black + neon-purple AI templates or Lorem Ipsum. Use proper Persian `ی`/`ک` and ZWNJ (`می‌شود`).
