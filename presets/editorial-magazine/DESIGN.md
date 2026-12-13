# DESIGN.md — Editorial Magazine & Media (`editorial-magazine`)

> **Domain:** Digital Magazines, Technical & Cultural Blogs, Newsletters, Research Publications & Long-Form Journalism (Persian `fa-IR` primary + `ar` ready).

---

## 1. Identity & Brand DNA

- **We Are:**
  1. **Typography-Led & Unhurried:** Generous reading measure (`62ch–70ch`), comfortable `1.9` line-height, and warm archival paper tones engineered for 15-minute reading sessions.
  2. **Structured Like Print:** Crisp `1px` column rules, clear datelines, editorial pull-quotes (`border-s-2`), and disciplined photo captions.
  3. **Zero Distraction:** No floating chat bubbles, sticky ad banners, or neon popups interrupting prose.
- **We Are Not:**
  1. Not a clickbait news aggregator with 4 competing sidebars.
  2. Not a sterile SaaS documentation wiki with cramped `14px` text.
  3. Not a dark-mode cyberpunk blog that strains eyes during long Persian reading.

---

## 2. Color System & Semantic Tokens

### Light Mode (Default — Warm Newsprint & Terracotta)
| Token | Hex | Role & Contrast |
| :--- | :--- | :--- |
| `--surface-canvas` | `#FBF9F5` | Warm archival paper canvas |
| `--surface-elevated` | `#FFFFFF` | Featured essay cards, newsletter box |
| `--surface-recessed` | `#F2EDE4` | Pull-quote callouts, footnote trays, code blocks |
| `--border-hairline` | `#DDD6C9` | Classic editorial column rules (`1px`) |
| `--ink-primary` | `#1A1918` | Rich print ink (`16.5:1` on paper) |
| `--ink-secondary` | `#4E4A45` | Subheads, leads, deck copy (`8.1:1`) |
| `--ink-tertiary` | `#756F68` | Bylines, Jalali dates, reading time (`4.7:1`) |
| `--accent-primary` | `#B4432C` | Editorial Terracotta (category kicker, links, pull-quote rule) |
| `--accent-hover` | `#923421` | Deep terracotta link hover |
| `--accent-tint` | `#FBF0ED` | Highlighted term / callout tint |

### Dark Mode (`[data-mode="dark"]` — Evening Reading Lamp)
| Token | Hex | Role |
| :--- | :--- | :--- |
| `--surface-canvas` | `#161513` | Warm charcoal reading surface |
| `--surface-elevated` | `#1F1D1A` | Cards & callouts |
| `--ink-primary` | `#ECE7DF` | Warm ivory ink (reduced glare) |
| `--ink-secondary` | `#B0A89E` | Muted reading metadata |
| `--accent-primary` | `#E06D53` | Softened terracotta |

---

## 3. Typography & Font Stack

- **Open-Source Default (`fa`):** Hero Display `Lalezar` (`400`, optional for feature covers) / Section Headings `Estedad` (`700`) + Body `Vazirmatn` (`400`, `18px`).
- **Commercial Upgrade (`fa`):** Headlines `Kalameh` (`700`) or `Peyda` (`700`) + Body `IRANSansX` (`400`).
- **Arabic Adaptation (`ar`):** Headlines `Cairo` (`700`) + Body `Noto Sans Arabic` (`400`, `18px`, `line-height: 1.9`).
- **Scale:**
  - Feature Headline (H1): `34px–42px`, `font-weight: 800`, `line-height: 1.35`, `letter-spacing: 0`
  - Deck / Lead Paragraph: `19px–20px`, `font-weight: 400`, `line-height: 1.8`, `--ink-secondary`
  - Article Body: `17px–18px`, `font-weight: 400`, `line-height: 1.9`, `max-width: 68ch`
  - Section Subhead (H2): `24px`, `font-weight: 700`, `line-height: 1.45`, `mt-10 mb-4`
  - Caption / Byline: `13px`, `font-weight: 500`, `line-height: 1.6`

---

## 4. Spatial System, Radius & Elevation

- **Reading Column:** Centered `680px` (`max-w-[68ch]`) prose container; full-bleed figures may expand to `960px`.
- **Radius:** Minimal `2px–4px` on images and boxes—print-inspired geometry.
- **Elevation:** Zero drop shadows; rely purely on horizontal/vertical hairline rules and negative space.

---

## 5. Core Component Specifications

- **Masthead:** Centered publication wordmark, top utility line with Jalali date (`۲۲ آذر ۱۴۰۵`) on `inline-start` and newsletter CTA on `inline-end`, separated by a crisp `1px` rule.
- **Pull-Quote (`<blockquote>`):** `border-s-2 border-[var(--accent-primary)] ps-5 py-1 my-8`, `20px` medium weight, proper Persian guillemets `« ... »`.
- **Byline Bar:** Author avatar (`36px`), name, Jalali publish date, and reading time (`زمان مطالعه: ۶ دقیقه`) aligned `text-start`.
- **Footnote / Reference Box:** Recessed warm tray at article end with `tabular-nums` indices.

---

## 6. RTL, BiDi & Locale Rules

- **Strict Persian Orthography:** Always use ZWNJ (`می‌شود`, `کتاب‌های`), Persian `ی`/`ک`, and guillemets `« »` instead of straight ASCII quotes `" "`.
- **No Justified Text:** Always use `text-start` on article paragraphs to avoid ugly word gaps on mobile screens.
- **Arabic (`ar`):** Use `Noto Sans Arabic` body, `Cairo` headings, and `text-start` alignment without Kashida distortion.

---

## 7. Do / Don't Guardrails for AI Agents

- **DO:** Enforce `line-height: 1.9` and `17px–18px` body size for long-form readability.
- **DO:** Use `border-s-2` and `ps-5` for blockquotes so the accent rule anchors cleanly on the right edge in RTL.
- **DON'T:** Drop article body text below `16px` or stretch lines beyond `75ch`.
- **DON'T:** Add SaaS-style card shadows or glossy gradients around articles.

---

## 8. Ready-to-Paste CSS Token Block

```css
:root {
  --surface-canvas: #fbf9f5;
  --surface-elevated: #ffffff;
  --surface-recessed: #f2ede4;
  --border-hairline: #ddd6c9;
  --ink-primary: #1a1918;
  --ink-secondary: #4e4a45;
  --ink-tertiary: #756f68;
  --accent-primary: #b4432c;
  --accent-hover: #923421;
  --accent-tint: #fbf0ed;
  --radius-card: 4px;
  --radius-control: 4px;
}
```
