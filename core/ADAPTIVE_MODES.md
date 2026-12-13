# Core Specification: 3-in-1 Adaptive Experience Modes (`ADAPTIVE_MODES.md`)

> **Battle-tested Pattern:** Distilled from production Persian quantitative fintech & B2B SaaS architecture. Instead of forcing beginners, power users, and executives into one compromised layout density, a single design system adapts via `data-mode` CSS variables.

---

## 1. The Three Experience Modes (`data-mode`)

| Mode | Attribute | Default Theme | Target Persona | Card Padding | Grid Gap | Table Row Height | Vocabulary & Disclosure |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Guided** (راهنما) | `data-mode="guided"` | Warm Light | Retail / New Users | `24px` (`1.5rem`) | `24px` (`1.5rem`) | `48px` (`3rem`) | Plain-language Persian/Arabic takeaways, progressive disclosure for technical metrics |
| **Pro** (حرفه‌ای) | `data-mode="pro"` | Deep Carbon Dark | Analysts, Traders, Engineers | `14px` (`0.875rem`) | `12px` (`0.75rem`) | `38px` (`2.375rem`) | High-density sortable tables, sensitivity sliders, keyboard shortcuts (`⌘K` / `/`) |
| **Executive** (سازمانی) | `data-mode="executive"` | Crisp Editorial Light | Decision-Makers, C-Suite, IC | `24px` (`1.5rem`) | `20px` (`1.25rem`) | `44px` (`2.75rem`) | Structured editorial KPI strips, summary tables, print & PDF-export ready |

---

## 2. CSS Variable Implementation

Attach `data-mode` to your dashboard shell (`<div data-mode={mode}>`) and consume semantic layout variables across all cards, grids, and tables:

```css
:root,
[data-mode="guided"] {
  --card-padding: 1.5rem;      /* 24px */
  --grid-gap: 1.5rem;          /* 24px */
  --table-row-height: 3rem;    /* 48px */
}

[data-mode="pro"] {
  --card-padding: 0.875rem;    /* 14px */
  --grid-gap: 0.75rem;         /* 12px */
  --table-row-height: 2.375rem;/* 38px */
}

[data-mode="executive"] {
  --card-padding: 1.5rem;      /* 24px */
  --grid-gap: 1.25rem;         /* 20px */
  --table-row-height: 2.75rem; /* 44px */
}
```

---

## 3. UI Component Adaptation Rules

1. **Tables & Screeners:**
   - In `guided`, hide secondary quantitative columns (e.g., forward ratios) and show a 1-line plain Persian/Arabic summary column.
   - In `pro`, reveal full numeric columns, inline sort toggles, and monospace IDs with `tabular-nums`.
   - In `executive`, emphasize macro KPI summary cards above the table and expose a one-click `چاپ / خروجی PDF` action.
2. **Pricing Grids (4+1 Enterprise Pattern):**
   - Never cram 5 pricing tiers into 5 narrow unreadable RTL columns on desktop. Render **4 primary tiers** in a clean `grid-cols-1 md:grid-cols-2 xl:grid-cols-4` grid, followed by **1 full-width Enterprise / B2B API banner** directly below.
3. **Motion Curve:**
   - Use a crisp, non-bouncy institutional easing curve: `--ease-snappy: cubic-bezier(0.16, 1, 0.3, 1);`.
