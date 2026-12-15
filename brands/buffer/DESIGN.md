---
brand: Buffer
slug: buffer
category: Social Media & Creator SaaS
theme: light
rtl_ready: true
languages: [fa, ar]
source_reference: buffer.com (2026 Refresh)
---

# Buffer — RTL-First Design System (`DESIGN.md`)

## 1. Visual Theme & Atmosphere
Buffer's 2026 visual language is **calm, warm, spacious, and unpretentiously playful**. It replaces corporate SaaS chrome with a warm off-white paper canvas (`#FEFDFB`), soft neutral cards (`#F1F1EA`), hairline warm borders (`#E4E3DD`), deep forest-slate ink (`#213130`), and Buffer's signature vibrant green (`#B0EC9C`) paired with subtle pastel moments.

## 2. Color Tokens

| Role | Token | Hex | Usage |
| :--- | :--- | :--- | :--- |
| Canvas / Surface | `--canvas` | `#FEFDFB` | Primary page background |
| Neutral Surface | `--neutral-50` | `#F1F1EA` | Recessed cards, panels, calm bands |
| Hairline Outline | `--outline` | `#E4E3DD` | 1px card borders & section dividers |
| Primary Brand Green | `--primary` | `#B0EC9C` | Primary pill CTA, positive emphasis |
| Ink / On-Primary | `--ink` | `#213130` | All headlines, primary text, text on green CTA |
| Secondary Text | `--ink-muted` | `#4A4A45` | Body paragraphs, captions |
| Deep Slate | `--neutral-800` | `#222929` | Dark contrast pills / footer accent |
| Pastel Yellow Accent | `--pastel-yellow` | `#FEF08A` | Highlight accents & badges |
| Pastel Lilac Accent | `--pastel-lilac` | `#E9D5FF` | Secondary creator feature cards |
| Pastel Sky Accent | `--pastel-sky` | `#BAE6FD` | Analytics & engagement moments |

## 3. RTL Typography (Persian & Arabic)
- **Primary (`fa-IR`):** `Vazirmatn` (weights `400`, `500`) — mirroring Stolzl + Figtree's calm, light-handed weight-400 display posture.
- **Secondary (`ar`):** `IBM Plex Sans Arabic` (weights `400`, `500`).
- **Monospace / Metrics:** `Geist Mono` with `.num-ltr` and `tabular-nums`.
- **Hard RTL Rule:** `letter-spacing: 0` on all Persian and Arabic text. Display headings `line-height: 1.22–1.30`, body `1.70–1.75`.

## 4. Shape, Spacing & Motion
- **Border Radius Scale:** `0px` (none), `4px` (sm), `10px` (md inputs/tiles), `20px` (lg feature cards), `9999px` (all pill CTAs).
- **Hero Signature:** Symmetrical floating social-channel tiles arranged around the centered headline and email signup form, gently pulled toward the cursor on desktop (`prefers-reduced-motion` respected).
- **RTL Mirroring:** Keep decorative icon grid symmetrical across center; never mirror brand channel logos or analytics charts.
