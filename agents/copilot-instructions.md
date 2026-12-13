# GitHub Copilot Instructions — `awesome-rtl-design-md`

Place this file at `.github/copilot-instructions.md` in your repository.

## Project UI Standard
This repository follows an **RTL-First** design architecture (Persian `fa-IR` primary, Arabic `ar` ready) governed by `DESIGN.md` and `core/`.

## Hard Rules for All Generated UI & CSS
1. **Direction & Locale:** Root document uses `<html lang="fa" dir="rtl">` (or `lang="ar" dir="rtl"`).
2. **Logical CSS / Tailwind Only:** Use `ms-*`, `me-*`, `ps-*`, `pe-*`, `start-*`, `end-*`, `text-start`, `text-end`, `border-s`, `border-e`, `rounded-s`, `rounded-e`. Never emit `ml-*`, `mr-*`, `pl-*`, `pr-*`, `left-*`, `right-*`, `text-left`, `text-right`, `border-l`, `border-r`.
3. **Typography:**
   - Never add `tracking-tight`, `tracking-wide`, or non-zero `letter-spacing` to Persian/Arabic text (`letter-spacing: 0` is mandatory).
   - Use `leading-[1.4]` for headings, `leading-[1.75]` for UI body, and `tabular-nums` for all numbers, KPIs, and prices.
   - Default to Open-Source fonts (`Vazirmatn` / `Estedad` for Persian; `IBM Plex Sans Arabic` for Arabic).
4. **BiDi Isolation:**
   - Wrap signed deltas (`+12.5%`, `-4.1%`), phone numbers, IBANs, and IDs in `.num-ltr` (`direction: ltr; unicode-bidi: isolate; display: inline-block; font-variant-numeric: tabular-nums;`).
   - Keep `<code>`, `<pre>`, and email/tel/url `<input>` elements `dir="ltr"`.
5. **Icon Mirroring:** Mirror directional arrows/chevrons with `rtl:-scale-x-100`. Never mirror SVG charts, checkmarks, clocks, or media controls.
6. **Anti-Cliché Visuals:** Follow `DESIGN.md` tokens strictly. Never introduce neon-purple-on-black gradients, random glassmorphism, or Lorem Ipsum. Use authentic Persian copy with proper `ی`/`ک` and ZWNJ (`می‌شود`).
