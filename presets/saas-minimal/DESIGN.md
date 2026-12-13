---
version: "1.0"
name: saas-minimal
direction: rtl
locales: ["fa-IR", "ar-AE", "ar-SA"]
inspiration_dna: ["Linear (keyboard-first workbench)", "Vercel (crisp neutral borders)", "Raycast (command palette clarity)"]
description: >
  Precision B2B SaaS and engineering workbench built RTL-first. Crisp slate surfaces, 1px borders,
  compact 40px data rows, Cmd+K command palette, and restrained Deep Indigo accents that keep
  user workflows and operational data front and center.
colors:
  primary: "#4338CA"
  primary-dark: "#6366F1"
  primary-hover: "#3730A3"
  canvas: "#F8FAFC"
  surface-card: "#FFFFFF"
  surface-recessed: "#F1F5F9"
  hairline: "#E2E8F0"
  ink: "#0F172A"
  body: "#475569"
  muted: "#64748B"
  dark-canvas: "#0B0E14"
  dark-surface: "#12161F"
  dark-recessed: "#1A202C"
  dark-ink: "#F1F5F9"
  positive: "#059669"
  negative: "#DC2626"
  warning: "#D97706"
typography:
  heading-lg:
    fontFamily: "'Estedad', 'Vazirmatn', system-ui, sans-serif"
    fontSize: "22px"
    fontWeight: 700
    lineHeight: 1.4
    letterSpacing: "0"
  heading-sm:
    fontFamily: "'Estedad', 'Vazirmatn', system-ui, sans-serif"
    fontSize: "16px"
    fontWeight: 600
    lineHeight: 1.45
    letterSpacing: "0"
  body-md:
    fontFamily: "'Vazirmatn', 'Inter', system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.65
    letterSpacing: "0"
  code-id:
    fontFamily: "'JetBrains Mono', monospace"
    fontSize: "12px"
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: "0"
---

# DESIGN.md — Minimal Engineering SaaS (`saas-minimal`)

> **Domain:** B2B SaaS, Issue Trackers, Developer Tools, Operations Dashboards & CRM Workbenches (`fa-IR` primary + `ar` ready).

---

## 1. Identity & Brand DNA

- **We Are:** Fast & keyboard-first (`⌘K` command palette), crisp architectural slate (`{colors.canvas}`), high-density without visual chaos.
- **We Are Not:** Not a bloated multi-color enterprise portal, not a purple-glow AI landing page, not oversized consumer cards.

---

## 2. Color System & Semantic Tokens

- Use `{colors.canvas}` for the workspace rail, `{colors.surface-card}` for active panes, and `1px solid {colors.hairline}` instead of drop shadows.
- Reserve `{colors.primary}` (Deep Indigo) strictly for primary CTAs, active tabs, and focus rings; `{colors.positive}`, `{colors.negative}`, and `{colors.warning}` strictly for issue/system state.

---

## 3. Typography & Font Stack

- **Open-Source Default (`fa`):** Heading `Estedad` (`600–700`) + Body `Vazirmatn` (`400–500`) + Mono `JetBrains Mono`.
- **Commercial Upgrade (`fa`):** Heading `Yekan Bakh` (`600–700`) + Body `IRANSansX` (`400–500`).
- **Arabic Adaptation (`ar`):** `IBM Plex Sans Arabic` (`400–600`) + `JetBrains Mono`.

---

## 4. Core Component Specifications

- **App Shell:** `240px` collapsible `inline-start` sidebar (`border-e`) + `52px` sticky top bar with breadcrumb (`text-start`) and `<kbd class="num-ltr">⌘K</kbd>` trigger.
- **Data Rows:** `40px–44px` height, status dot (`me-2.5`), monospace ID (`.num-ltr`), truncated Persian/Arabic title, Jalali/Gregorian date on `inline-end`.
- **Slide-Over Detail Drawer:** Opens on `inline-end` (`end-0 border-s`), supports `Escape` close.

---

## 5. RTL, BiDi & Guardrails

- Isolate issue IDs (`ENG-412`), git branches, and `<kbd>` shortcuts in `.num-ltr` / `dir="ltr"`.
- Mirror sidebar collapse and breadcrumb chevrons with `.rtl-flip`. Zero `ml-*`/`mr-*`/`left-*`/`right-*`/`tracking-tight`.

---

## 6. Ready-to-Paste CSS Token Block

```css
:root {
  --surface-canvas: #f8fafc;
  --surface-elevated: #ffffff;
  --surface-recessed: #f1f5f9;
  --border-hairline: #e2e8f0;
  --ink-primary: #0f172a;
  --ink-secondary: #475569;
  --accent-primary: #4338ca;
  --accent-hover: #3730a3;
}
```
