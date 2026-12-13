---
version: "1.0"
name: editorial-magazine
direction: rtl
locales: ["fa-IR", "ar-AE", "ar-EG"]
inspiration_dna: ["Anthropic Editorial (warm ivory paper)", "Print Journalism (1px column rules & pull-quotes)"]
description: >
  Typography-led long-form Persian and Arabic reading system. Warm archival paper canvas,
  generous 1.9 line-height, 68ch reading measure, crisp print rules, and warm terracotta accents
  engineered for 15-minute reading comfort.
colors:
  primary: "#B4432C"
  primary-hover: "#923421"
  canvas: "#FBF9F5"
  surface-card: "#FFFFFF"
  surface-recessed: "#F2EDE4"
  hairline: "#DDD6C9"
  ink: "#1A1918"
  body: "#4E4A45"
  muted: "#756F68"
  dark-canvas: "#161513"
  dark-surface: "#1F1D1A"
  dark-ink: "#ECE7DF"
typography:
  feature-headline:
    fontFamily: "'Estedad', 'Vazirmatn', sans-serif"
    fontSize: "38px"
    fontWeight: 800
    lineHeight: 1.35
    letterSpacing: "0"
  deck-lead:
    fontFamily: "'Vazirmatn', sans-serif"
    fontSize: "20px"
    fontWeight: 400
    lineHeight: 1.8
    letterSpacing: "0"
  article-body:
    fontFamily: "'Vazirmatn', sans-serif"
    fontSize: "18px"
    fontWeight: 400
    lineHeight: 1.9
    letterSpacing: "0"
  caption:
    fontFamily: "'Vazirmatn', sans-serif"
    fontSize: "13px"
    fontWeight: 500
    lineHeight: 1.6
    letterSpacing: "0"
---

# DESIGN.md — Editorial Magazine & Media (`editorial-magazine`)

> **Domain:** Digital Magazines, Technical & Cultural Blogs, Newsletters, Research Publications & Long-Form Journalism (`fa-IR` primary + `ar` ready).

---

## 1. Identity & Brand DNA

- **We Are:** Typography-led and unhurried (`{colors.canvas}`), structured like print with `1px` rules (`{colors.hairline}`) and `{colors.primary}` pull-quotes, zero distraction.
- **We Are Not:** Not a clickbait news portal with competing sidebars, not a cramped `14px` wiki, not a glaring neon blog.

---

## 2. Typography & Font Stack

- **Open-Source Default (`fa`):** Display `Lalezar` (hero optional) / Subheads `Estedad` (`700`) + Body `Vazirmatn` (`400`, `18px`, `line-height: 1.9`).
- **Commercial Upgrade (`fa`):** Headlines `Kalameh` or `Peyda` (`700`) + Body `IRANSansX` (`400`).
- **Arabic Adaptation (`ar`):** Headlines `Cairo` (`700`) + Body `Noto Sans Arabic` (`400`, `18px`, `line-height: 1.9`).

---

## 3. Core Component Specifications

- **Reading Column:** Centered `680px` (`max-w-[68ch]`), `text-start` (never `text-justify` on web RTL).
- **Pull-Quote (`<blockquote>`):** `border-s-2 border-[var(--accent-primary)] ps-5 py-1 my-8`, Persian guillemets `« ... »`.
- **Byline Bar:** Avatar (`36px`), author name, Jalali date, and reading time (`زمان مطالعه: ۶ دقیقه`).

---

## 4. RTL Orthography Guardrails

- Strict Persian `ی`/`ک` and ZWNJ (`می‌شود`, `کتاب‌های`); Arabic `ي`/`ك`/`ة` in `lang="ar"`.
- Zero drop shadows; rely on negative space and `1px` rules.

---

## 5. Ready-to-Paste CSS Token Block

```css
:root {
  --surface-canvas: #fbf9f5;
  --surface-elevated: #ffffff;
  --surface-recessed: #f2ede4;
  --border-hairline: #ddd6c9;
  --ink-primary: #1a1918;
  --ink-secondary: #4e4a45;
  --accent-primary: #b4432c;
  --accent-hover: #923421;
}
```
