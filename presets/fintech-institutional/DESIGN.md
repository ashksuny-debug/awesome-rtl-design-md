---
version: "1.0"
name: fintech-institutional
direction: rtl
locales: ["fa-IR", "ar-AE", "ar-SA"]
inspiration_dna: ["Linear (workbench precision)", "Mercury + Ramp (institutional trust)", "Anthropic (warm stone light mode)", "3-in-1 Adaptive Density Modes (Guided / Pro / Executive)"]
description: >
  Engineered Warmth x Institutional Precision for Persian and Arabic fintech, quantitative analytics,
  neobanks, and B2B treasury platforms. Tactile warm-stone light canvas for landing/guided/executive
  surfaces paired with deep-carbon dark mode for high-density pro workbenches, anchored by a single
  Institutional Cobalt accent and strictly data-only financial semantics.
colors:
  primary: "#2563EB"
  primary-dark: "#3B82F6"
  primary-hover: "#1D4ED8"
  canvas: "#FAFAF9"
  surface-card: "#FFFFFF"
  surface-recessed: "#F5F5F4"
  hairline: "rgba(28, 25, 23, 0.08)"
  ink: "#111827"
  body: "#4B5563"
  muted: "#6B7280"
  dark-canvas: "#090A0D"
  dark-surface: "#111317"
  dark-recessed: "#181B21"
  dark-ink: "#F3F4F6"
  bullish: "#059669"
  bearish: "#E11D48"
  caution: "#D97706"
typography:
  display-lg:
    fontFamily: "'Vazirmatn', 'Inter', system-ui, sans-serif"
    fontSize: "32px"
    fontWeight: 800
    lineHeight: 1.35
    letterSpacing: "0"
  heading-md:
    fontFamily: "'Vazirmatn', 'Inter', system-ui, sans-serif"
    fontSize: "20px"
    fontWeight: 700
    lineHeight: 1.4
    letterSpacing: "0"
  body-md:
    fontFamily: "'Vazirmatn', 'Inter', system-ui, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.75
    letterSpacing: "0"
  data-cell:
    fontFamily: "'Vazirmatn', 'JetBrains Mono', monospace"
    fontSize: "13px"
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: "0"
    fontVariantNumeric: "tabular-nums"
---

# DESIGN.md — Institutional Fintech (`fintech-institutional`)

> **Domain:** Wealth Management, Quantitative Decision-Support, Neobanks, Payment Gateways & B2B Treasury (`fa-IR` primary + Gulf `ar-AE` / `ar-SA` ready).
> **Battle-tested Architecture:** Built on production Persian quant fintech patterns + the `VoltAgent/awesome-design-md` YAML spec.

---

## 1. Visual Philosophy & Multi-Reference DNA

- **Core Workbench (`Linear` DNA):** High-density precision, `1px` hairline dividers, surface-luminance stepping (zero heavy drop shadows), keyboard-first navigation (`⌘K` / `/`).
- **Trust, Landing & Executive Surfaces (`Mercury` + `Ramp` DNA):** Calm institutional authority, monochrome-first chrome, generous architectural spacing.
- **Tactile Light Mode (`Anthropic` DNA):** Warm stone canvas (`{colors.canvas}`) instead of sterile clinical white.
- **We Are Not:** Not a neon-purple crypto casino, not a flashing retail signal-seller, not a flat clinical form template.

---

## 2. Color System & Semantic Purity

- **Monochrome Chrome, Chromatic Data:** Keep the UI shell strictly neutral (`{colors.canvas}` / `{colors.dark-canvas}`) with `{colors.primary}` exclusively for primary CTAs, active nav states, sliders, and focus rings.
- **Data-Only Semantics:** `{colors.bullish}` (profit/inflow), `{colors.bearish}` (loss/outflow), and `{colors.caution}` (transition/queue-lock) are **forbidden** on decorative buttons or marketing banners.

---

## 3. Adaptive 3-in-1 Experience Modes (`data-mode`)

1. **`Guided` (`data-mode="guided"`, Warm Stone Light Default):** `p-6`, `gap-6`, `48px` table rows, plain-language Persian/Arabic takeaways, progressive disclosure for complex formulas.
2. **`Pro` (`data-mode="pro"`, Deep Carbon Dark Default):** `p-3.5`, `gap-3`, `38px` table rows, sortable multi-column screener, sensitivity sliders, `/` search shortcut.
3. **`Executive` (`data-mode="executive"`, Editorial Light Default):** Macro KPI strips, summary tables, one-click print/PDF brief ready.

---

## 4. Typography & Font Stack

- **Open-Source Default (`fa`):** `Vazirmatn` (`400–800`) + `JetBrains Mono` for tickers/API keys.
- **Commercial Upgrade (`fa`):** Heading `Peyda` (`700`) + Body `IRANSansX` (`400–600`) or `Yekan Bakh`.
- **Arabic Adaptation (`ar`):** `IBM Plex Sans Arabic` (`400–700`).
- **Mandatory:** `letter-spacing: 0` on all Persian/Arabic text, `tabular-nums` (`.tnum`) on every price/ratio/KPI.

---

## 5. Core Component & Layout Rules

- **Interactive Product-First Hero:** Show a live interactive widget (e.g., sensitivity slider or KPI preview) above the fold—never stock illustrations.
- **5-Tier Pricing Grid (`4+1` Rule):** Never cram 5 tiers into 5 narrow columns; use a 4-column primary grid + 1 full-width Enterprise/B2B API banner below.
- **Detail Drawer:** Slide-over panel anchored to `inline-end` (`border-s`), closable via `Escape` key and backdrop click.

---

## 6. RTL, BiDi & Locale Rules

- **Persian (`fa-IR`):** Jalali dates (`Intl.DateTimeFormat('fa-IR')`), consumer pricing in `تومان` (`۱٬۲۹۰٬۰۰۰ تومان`), regulatory/exchange pricing in `ریال`.
- **Arabic (`ar-AE` / `ar-SA`):** `IBM Plex Sans Arabic`, Gregorian dates, Western numerals (`0-9`), `AED` / `SAR`.
- **BiDi Isolation:** Wrap every signed number (`+14.8%`, `-2.45%`), IBAN, and phone in `.num-ltr`. Never flip financial charts or sparklines.

---

## 7. Ready-to-Paste CSS Token Block

```css
:root {
  --brand-primary: #2563eb;
  --brand-hover: #1d4ed8;
  --bg-canvas: #fafaf9;
  --bg-surface-1: #ffffff;
  --bg-surface-2: #f5f5f4;
  --border-subtle: rgba(28, 25, 23, 0.08);
  --text-primary: #111827;
  --text-secondary: #4b5563;
  --bullish-fg: #059669;
  --bearish-fg: #e11d48;
  --caution-fg: #d97706;
  --ease-snappy: cubic-bezier(0.16, 1, 0.3, 1);
}
```
