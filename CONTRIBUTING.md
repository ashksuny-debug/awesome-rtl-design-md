# Contributing to `awesome-rtl-design-md`

Thank you for helping raise the bar for Persian (`fa`), Arabic (`ar`), and RTL web engineering in the AI-agent era.

<div dir="rtl">

### راهنمای مشارکت (فارسی)

از مشارکت شما برای ارتقای کیفیت دیزاین‌سیستم‌های فارسی و راست‌به‌چپ (RTL) سپاسگزاریم. می‌توانید در موارد زیر مشارکت کنید:
- افزودن پریست جدید در پوشه `presets/<preset-name>/DESIGN.md`
- بهبود قوانین فنی در `core/` (مانند نکات جدید BiDi، تایپوگرافی فارسی یا عربی)
- تکمیل بانک فونت‌های آزاد یا افزودن دستورالعمل کانفیگ فونت‌های تجاری (بدون آپلود فایل فونت)
- افزودن آداپتور جدید برای ایجنت‌های کدنویسی دیگر در پوشه `agents/`

</div>

---

## Rules for Submitting a New Preset (`presets/<name>/DESIGN.md`)

Every new preset PR **must** pass these non-negotiable quality gates:

1. **Zero Physical Direction Properties:** No `ml-*`, `mr-*`, `pl-*`, `pr-*`, `left-*`, `right-*`, `text-left`, `text-right`, `border-l`, or `border-r` in any code snippet or rule. Use CSS logical properties (`ms-*`, `me-*`, `ps-*`, `pe-*`, `start-*`, `end-*`, `text-start`, `text-end`, `border-s`, `border-e`).
2. **Zero Negative Letter-Spacing on RTL Text:** Never specify `tracking-tight` or non-zero `letter-spacing` for Persian/Arabic text (`letter-spacing: 0` is mandatory).
3. **Anti-Cliché Identity:** No generic "pure black + neon purple gradient" AI defaults. Define a deliberate surface hierarchy, 1 primary brand hue, and pure semantic status colors (green/red/amber strictly reserved for data and state).
4. **License-Clean Fonts:** Default to an open-source font from `fonts/FONT_REGISTRY.md` (`Vazirmatn`, `Estedad`, `Sahel`, `IBM Plex Sans Arabic`, `Readex Pro`, etc.). Commercial fonts (`IRANSansX`, `Yekan Bakh`, `Peyda`, `Dana`) may be listed as optional drop-in upgrades, **never** bundled as binary files (`.woff2`, `.ttf`, `.otf`).
5. **BiDi & Numeric Discipline:** Specify `.num-ltr` isolation for signed numbers/percentages and `font-variant-numeric: tabular-nums` for KPIs, prices, and tables.
6. **RTL-First + Arabic Readiness:** Include primary Persian (`fa`) examples and a brief `ar` adaptation note (font fallback, numeral/currency conventions).

---

## Required Sections in Every `DESIGN.md`

```markdown
1. Identity & Brand DNA (3 "We Are" / 3 "We Are Not")
2. Color System & Semantic Tokens (Light / Dark if applicable + WCAG contrast)
3. Typography & Font Stack (OSS Default + Commercial Upgrade + Arabic Fallback)
4. Spatial System, Radius & Elevation
5. Core Component Specifications (Buttons, Cards, Inputs, Tables, Navigation)
6. RTL, BiDi & Locale Rules (Persian primary + Arabic adaptation)
7. Do / Don't Guardrails for AI Agents
8. Ready-to-Paste CSS / Tailwind v4 Token Block
```

---

## Pull Request Checklist

- [ ] Preset folder uses lowercase `kebab-case` (e.g., `presets/corporate-trust/DESIGN.md`).
- [ ] All CSS/Tailwind examples use logical properties only.
- [ ] No commercial font binaries or copyrighted brand assets are committed.
- [ ] Contrast ratios for body text meet WCAG AA (`>= 4.5:1`).
- [ ] Preset is added to the catalog table in `README.md`.
