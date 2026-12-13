# DESIGN.md — Luxury E-Commerce (`ecommerce-luxury`)

> **Domain:** Fashion, Artisanal Textiles & Scarves, Jewelry, Perfumery, Homeware & Boutique Retail (Persian `fa-IR` primary + Gulf luxury `ar-AE` / `ar-SA` ready).

---

## 1. Identity & Brand DNA

- **We Are:**
  1. **Gallery-Like & Tactile:** Warm alabaster surfaces and generous breathing room let product photography carry the emotional weight.
  2. **Quietly Authoritative:** Espresso-black ink and muted antique brass accents convey craftsmanship without loud discount banners.
  3. **Effortless to Purchase:** Clean size/color swatches, transparent Toman/AED pricing, and distraction-free slide-over cart drawer.
- **We Are Not:**
  1. Not a noisy marketplace covered in flashing red countdown timers and 70% OFF badges.
  2. Not a heavy dark-mode tech storefront that fights against warm product photography.
  3. Not cramped 5-column grids with truncated Persian titles.

---

## 2. Color System & Semantic Tokens

### Light Mode (Primary — Alabaster, Espresso & Antique Brass)
| Token | Hex | Role & Contrast |
| :--- | :--- | :--- |
| `--surface-canvas` | `#FAF8F5` | Warm alabaster page canvas |
| `--surface-elevated` | `#FFFFFF` | Product drawers, checkout summary, quick-view |
| `--surface-recessed` | `#F1ECE4` | Product image backdrops, subtle category pills |
| `--border-hairline` | `rgba(31, 26, 23, 0.10)` | Refined `1px` editorial rules |
| `--ink-primary` | `#1F1A17` | Deep espresso ink (`15.4:1` on canvas) |
| `--ink-secondary` | `#5C534C` | Product descriptions & fabric details (`6.9:1`) |
| `--ink-tertiary` | `#847A71` | Secondary notes & captions (`4.5:1`) |
| `--accent-primary` | `#1F1A17` | Solid espresso CTA button (high-fashion restraint) |
| `--accent-secondary` | `#9A743B` | Muted Antique Brass (exclusivity tags, subtle highlights) |
| `--accent-tint` | `#F5EFE4` | Warm champagne highlight |

### Pure Semantic Status Colors
- **In Stock / Confirmed:** `#2E6F40`
- **Out of Stock / Error:** `#9F1239`
- **Low Stock / Limited Edition:** `#9A743B`

---

## 3. Typography & Font Stack

- **Open-Source Default (`fa`):** Heading `Sahel` (`700`) or `Estedad` (`600`) + Body `Vazirmatn` (`400–500`).
- **Commercial Upgrade (`fa`):** Heading `Peyda` (`600–700`) or `Pelak` (`700`) + Body `Dana` (`400–500`).
- **Arabic Adaptation (`ar`):** `Readex Pro` (`400, 500, 600`).
- **Scale:**
  - Editorial Hero H1: `36px–44px`, `font-weight: 700`, `line-height: 1.35`, `letter-spacing: 0`
  - Product Title (PDP): `24px`, `font-weight: 600`, `line-height: 1.45`
  - Price Display: `18px–20px`, `font-weight: 600`, `tabular-nums`
  - Body / Fabric Care: `15px`, `font-weight: 400`, `line-height: 1.8`

---

## 4. Spatial System, Radius & Elevation

- **Airy Editorial Spacing:** Section gaps `64px–96px`, product grid gutters `24px–32px`.
- **Radius Personality (Architectural Minimal):** Product frames `2px–4px` (sharp editorial edges), buttons `4px` or `9999px` pill, color swatches `9999px`.
- **Elevation:** Zero drop shadows on product cards; rely on crisp photography framing (`aspect-[3/4]`) and subtle hover zoom (`scale-[1.02] duration-500`).

---

## 5. Core Component Specifications

- **Product Card:** `3:4` aspect ratio image on `--surface-recessed`, subtle hover secondary image swap, minimal wishlist icon at `top-3 end-3`, below image: 1-line title (`text-start`), color swatch dots, and clean price (`۱٬۸۵۰٬۰۰۰ تومان`).
- **Slide-Over Cart Drawer:** Opens from `inline-end` (`end-0`), sticky footer with subtotal (`tabular-nums`), free-shipping threshold bar, and full-width espresso CTA (`ادامه و تسویه حساب`).
- **Sticky Header:** Transparent over hero transitioning to `--surface-canvas/95` with `1px` bottom hairline, centered brand wordmark, nav on `inline-start`, search + bag counter on `inline-end`.

---

## 6. RTL, BiDi & Locale Rules

- **Pricing (`fa-IR`):** Always display consumer prices in `تومان` with Persian digits and thousands separators (`۲٬۴۸۰٬۰۰۰ تومان`). Place struck-through original price inline-before sale price with `me-2`.
- **Pricing (`ar-AE` / `ar-SA`):** Format cleanly as `450 د.إ` or `AED 450` with `Readex Pro` and Western numerals.
- **Checkout Forms:** Phone (`+98` / `+971`), postal code, and discount codes use `dir="ltr"` inside RTL labels.

---

## 7. Do / Don't Guardrails for AI Agents

- **DO:** Preserve `3:4` or `4:5` portrait aspect ratios on fashion/lifestyle imagery with `object-cover`.
- **DO:** Keep product cards uncluttered—max 3 data points below the image (Title, Swatches, Price).
- **DON'T:** Add neon gradients, heavy card shadows, or flashy red discount popups.
- **DON'T:** Apply `letter-spacing` to Persian/Arabic luxury headlines (even though English luxury sites often use `tracking-widest`, it destroys Arabic-script ligatures!).

---

## 8. Ready-to-Paste CSS Token Block

```css
:root {
  --surface-canvas: #faf8f5;
  --surface-elevated: #ffffff;
  --surface-recessed: #f1ece4;
  --border-hairline: rgba(31, 26, 23, 0.1);
  --ink-primary: #1f1a17;
  --ink-secondary: #5c534c;
  --ink-tertiary: #847a71;
  --accent-primary: #1f1a17;
  --accent-secondary: #9a743b;
  --accent-tint: #f5efe4;
  --radius-card: 4px;
  --radius-control: 4px;
}
```
