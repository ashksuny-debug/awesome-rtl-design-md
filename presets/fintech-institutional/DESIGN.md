# DESIGN.md — Institutional Fintech (`fintech-institutional`)

> **Domain:** Wealth Management, Neobanks, Quant Analytics, Payment Gateways, B2B Treasury & Crypto/FX Exchanges (Persian `fa-IR` primary + Gulf `ar-AE` / `ar-SA` ready).

---

## 1. Identity & Brand DNA

- **We Are:**
  1. **Institutional & Calm:** Surfaces feel like warm architectural stone and precision carbon ink—conveying solvency and fiduciary trust.
  2. **Numerically Surgical:** Every figure, yield, delta, and ledger row is tabular-aligned, BiDi-isolated, and scannable in under 200ms.
  3. **Restrained & High-Signal:** Hairline borders and deliberate hierarchy replace loud gradients and promotional banners.
- **We Are Not:**
  1. Not a neon-purple crypto casino with glowing blur blobs.
  2. Not a cluttered retail brokerage packed with flashing tickers.
  3. Not a flat, sterile pure-white form template with zero tactile depth.

---

## 2. Color System & Semantic Tokens

### Light Mode (Default — Warm Stone & Cobalt)
| Token | Hex | Role & Contrast |
| :--- | :--- | :--- |
| `--surface-canvas` | `#F6F5F1` | Primary warm stone canvas |
| `--surface-elevated` | `#FFFFFF` | Cards, ledger panels, modal sheets |
| `--surface-recessed` | `#ECEAE3` | Input wells, table header bands, active tabs |
| `--border-hairline` | `rgba(19, 23, 28, 0.09)` | `1px` crisp structural dividers |
| `--ink-primary` | `#13171C` | Deep carbon headings & primary figures (`15.8:1` on canvas) |
| `--ink-secondary` | `#4A525D` | Body copy & table labels (`7.1:1`) |
| `--ink-tertiary` | `#6E7782` | Timestamps, secondary metadata (`4.5:1`) |
| `--accent-primary` | `#1D4ED8` | Institutional Cobalt (primary CTA, active state, focus ring) |
| `--accent-hover` | `#1E40AF` | Cobalt hover state |
| `--accent-tint` | `#EFF4FF` | Selected row / subtle active pill fill |

### Dark Mode (`[data-mode="dark"]` — Deep Carbon Trading Desk)
| Token | Hex | Role |
| :--- | :--- | :--- |
| `--surface-canvas` | `#0E1115` | Deep carbon canvas (never pure `#000000`) |
| `--surface-elevated` | `#161B22` | Elevated panels & KPI cards |
| `--surface-recessed` | `#1F2630` | Input wells & hover rows |
| `--border-hairline` | `rgba(241, 245, 249, 0.09)` | Subtle panel borders |
| `--ink-primary` | `#F3F4F6` | Primary text & figures |
| `--ink-secondary` | `#9CA3AF` | Secondary labels |
| `--accent-primary` | `#3B82F6` | Luminous institutional cobalt |

### Pure Semantic Status Colors (Data & State ONLY)
- **Positive / Profit / Settled:** `#0F766E` (Light) / `#2DD4BF` (Dark), tint `#F0FDFA`
- **Negative / Loss / Failed:** `#BE123C` (Light) / `#FB7185` (Dark), tint `#FFF1F2`
- **Pending / Warning:** `#B45309` (Light) / `#FBBF24` (Dark), tint `#FFFBEB`

---

## 3. Typography & Font Stack

- **Open-Source Default (`fa`):** `Vazirmatn` (`400, 500, 600, 700, 800`) + `JetBrains Mono` for tickers/IBANs.
- **Commercial Upgrade (`fa`):** Heading `Peyda` (`700`) + Body `IRANSansX` (`400–600`) or `Yekan Bakh`.
- **Arabic Adaptation (`ar`):** `IBM Plex Sans Arabic` (`400, 500, 600, 700`).
- **Scale & Rhythm:**
  - KPI Hero Number: `32px` (`2rem`), `font-weight: 700`, `line-height: 1.25`, `tabular-nums`, `.num-ltr`
  - Page Title (H1): `24px` (`1.5rem`), `font-weight: 700`, `line-height: 1.4`, `letter-spacing: 0`
  - Section Title (H2): `18px` (`1.125rem`), `font-weight: 600`, `line-height: 1.45`, `letter-spacing: 0`
  - Body / Table Cell: `14px–15px`, `font-weight: 400`, `line-height: 1.7`
  - Micro-label / Badge: `12px`, `font-weight: 500`, `line-height: 1.5`

---

## 4. Spatial System, Radius & Elevation

- **Base Grid:** `4px` increments (`8, 12, 16, 20, 24, 32px`).
- **Radius Personality (Sharp Institutional):** Cards `12px`, Inputs/Buttons `8px`, Badges `6px`.
- **Elevation:** Prefer `1px solid var(--border-hairline)` + `0 1px 2px rgba(19,23,28,0.04)`. Reserve larger shadows strictly for floating dropdowns and modals.

---

## 5. Core Component Specifications

- **KPI Summary Card:** Top row has label (`text-start`) + subtle icon (`me-0`); middle displays primary balance (`tabular-nums`) with currency unit (`تومان` or `AED`) in `13px` muted ink; bottom row shows period delta pill wrapped in `.num-ltr` (`+۴.۲۵٪` or `+4.25%`).
- **Ledger / Transaction Table:** Sticky header on `--surface-recessed`, `48px` row height, text columns `text-start`, numeric/amount columns `text-end tabular-nums`, status badge with `6px` dot.
- **Primary Button:** `height: 40px`, `px-4`, `rounded-lg`, `--accent-primary` fill, crisp `2px` cobalt focus-visible ring.
- **Navigation:** Fixed `248px` collapsible RTL sidebar on `inline-start` (`border-e`), active item uses `--accent-tint` background + `2px` `border-s-2` cobalt indicator.

---

## 6. RTL, BiDi & Locale Rules

- **Persian (`fa-IR`):** Use Jalali dates (`۱۴۰۵/۰۹/۲۲`) via `Intl.DateTimeFormat('fa-IR')`. Display consumer amounts in `تومان` (e.g., `۱۲۴٬۵۰۰٬۰۰۰ تومان`) and banking/regulatory settlements in `ریال`.
- **Arabic (`ar-AE` / `ar-SA`):** Switch to `IBM Plex Sans Arabic`, Gregorian dates, Western digits (`0-9`), and `AED` / `SAR` currency formatting.
- **Signed Numbers & IBANs:** Every `+` / `-` percentage, Sheba (`IR...`), card PAN, and timestamp MUST use `.num-ltr`.
- **Charts:** Never CSS-flip line/candlestick charts in RTL.

---

## 7. Do / Don't Guardrails for AI Agents

- **DO:** Use `ms-*`, `me-*`, `ps-*`, `pe-*`, `text-start`, `text-end`, `border-s`, `border-e`.
- **DO:** Show a real interactive portfolio/ledger preview above the fold instead of generic marketing cards.
- **DON'T:** Apply `tracking-tight` on Persian/Arabic headings.
- **DON'T:** Use green/red for decorative icons—reserve them strictly for profit/loss and settlement status.

---

## 8. Ready-to-Paste CSS Token Block

```css
:root {
  --surface-canvas: #f6f5f1;
  --surface-elevated: #ffffff;
  --surface-recessed: #eceae3;
  --border-hairline: rgba(19, 23, 28, 0.09);
  --ink-primary: #13171c;
  --ink-secondary: #4a525d;
  --ink-tertiary: #6e7782;
  --accent-primary: #1d4ed8;
  --accent-hover: #1e40af;
  --accent-tint: #eff4ff;
  --status-positive: #0f766e;
  --status-negative: #be123c;
  --status-warning: #b45309;
  --radius-card: 12px;
  --radius-control: 8px;
}
```
