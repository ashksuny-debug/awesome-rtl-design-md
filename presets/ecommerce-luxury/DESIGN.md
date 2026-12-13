---
version: "1.0"
name: ecommerce-luxury
direction: rtl
locales: ["fa-IR", "ar-AE", "ar-SA"]
inspiration_dna: ["Apple Store (gallery whitespace)", "Editorial Fashion Houses (sharp frames & restraint)"]
description: >
  Gallery-like Persian and Gulf luxury retail design system. Warm alabaster canvas, espresso-black
  ink, muted antique brass highlights, sharp 3:4 photography framing, and zero noisy discount clutter.
colors:
  primary: "#1F1A17"
  secondary-accent: "#9A743B"
  canvas: "#FAF8F5"
  surface-card: "#FFFFFF"
  surface-recessed: "#F1ECE4"
  hairline: "rgba(31, 26, 23, 0.10)"
  ink: "#1F1A17"
  body: "#5C534C"
  muted: "#847A71"
  positive: "#2E6F40"
  negative: "#9F1239"
  warning: "#9A743B"
typography:
  display-hero:
    fontFamily: "'Sahel', 'Estedad', 'Vazirmatn', sans-serif"
    fontSize: "40px"
    fontWeight: 700
    lineHeight: 1.35
    letterSpacing: "0"
  product-title:
    fontFamily: "'Sahel', 'Vazirmatn', sans-serif"
    fontSize: "24px"
    fontWeight: 600
    lineHeight: 1.45
    letterSpacing: "0"
  price-tag:
    fontFamily: "'Vazirmatn', sans-serif"
    fontSize: "19px"
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: "0"
    fontVariantNumeric: "tabular-nums"
  body-md:
    fontFamily: "'Vazirmatn', sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.8
    letterSpacing: "0"
---

# DESIGN.md — Luxury E-Commerce (`ecommerce-luxury`)

> **Domain:** Fashion, Artisanal Textiles & Scarves, Jewelry, Perfumery, Homeware & Boutique Retail (`fa-IR` primary + Gulf `ar-AE` / `ar-SA` ready).

---

## 1. Identity & Brand DNA

- **We Are:** Gallery-like and tactile (`{colors.canvas}`), quietly authoritative (`{colors.primary}` + `{colors.secondary-accent}`), effortless to browse and purchase.
- **We Are Not:** Not a noisy marketplace with flashing red countdown timers, not a dark-mode tech storefront, not cramped 5-column grids.

---

## 2. Typography & Font Stack

- **Open-Source Default (`fa`):** Heading `Sahel` (`700`) or `Estedad` (`600`) + Body `Vazirmatn` (`400–500`).
- **Commercial Upgrade (`fa`):** Heading `Peyda` (`600–700`) or `Pelak` (`700`) + Body `Dana` (`400–500`).
- **Arabic Adaptation (`ar`):** `Readex Pro` (`400–600`).
- **Critical RTL Warning:** Even though English luxury sites use `tracking-widest`, NEVER apply non-zero `letter-spacing` to Persian or Arabic luxury headings.

---

## 3. Core Component Specifications

- **Product Card:** `aspect-[3/4]` image on `{colors.surface-recessed}`, sharp `2px–4px` corners, zero drop shadow, max 3 data points below image (Title, Color Swatches, Price).
- **Slide-Over Bag Drawer:** Anchored to `inline-end` (`end-0`), sticky subtotal (`tabular-nums`), free-shipping progress bar, solid espresso CTA (`ادامه و تسویه حساب`).

---

## 4. RTL, BiDi & Locale Rules

- **Persian (`fa-IR`):** Prices in `تومان` (`۲٬۴۸۰٬۰۰۰ تومان`) with `tabular-nums`; struck-through original price placed `me-2`.
- **Arabic (`ar-AE` / `ar-SA`):** `Readex Pro` with `450 د.إ` or `AED 450`.
- **Checkout Forms:** Phone (`+98`/`+971`), postal code, and promo code inputs use `dir="ltr"` inside RTL labels.

---

## 5. Ready-to-Paste CSS Token Block

```css
:root {
  --surface-canvas: #faf8f5;
  --surface-elevated: #ffffff;
  --surface-recessed: #f1ece4;
  --border-hairline: rgba(31, 26, 23, 0.1);
  --ink-primary: #1f1a17;
  --ink-secondary: #5c534c;
  --accent-primary: #1f1a17;
  --accent-secondary: #9a743b;
}
```
