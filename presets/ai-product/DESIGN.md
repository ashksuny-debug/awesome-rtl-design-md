# DESIGN.md — Anti-Cliché AI Product & Agent Workspace (`ai-product`)

> **Domain:** AI Assistants, Agentic Workbenches, RAG Knowledge Tools, Coding Copilots & Prompt Studios (Persian `fa-IR` primary + `ar` ready).

---

## 1. Identity & Brand DNA

- **We Are:**
  1. **Calm, Intelligent & Paper-Warm:** Grounded warm chalk (light) and warm graphite (dark) surfaces that make long AI conversations feel effortless, never fatiguing.
  2. **BiDi-Masterful:** Seamless switching between Persian/Arabic prose, streaming Markdown tables, citations, and crisp LTR syntax-highlighted code blocks.
  3. **Action-Oriented:** Tool-call steps, collapsible reasoning traces, and interactive artifact previews are first-class citizens—not afterthoughts.
- **We Are Not:**
  1. **NOT** a pitch-black `#000` page with neon purple (`#8B5CF6`) glowing orbs and cyan gradient headlines.
  2. Not a sparkly magic-wand gimmick UI that hides real prompt controls.
  3. Not a broken chat window where inline English code scrambles Persian sentences.

---

## 2. Color System & Semantic Tokens

### Light Mode (Default — Warm Chalk & Deep Teal)
| Token | Hex | Role & Contrast |
| :--- | :--- | :--- |
| `--surface-canvas` | `#F9F8F6` | Primary chat & workspace canvas |
| `--surface-elevated` | `#FFFFFF` | Composer box, artifact preview pane, tool cards |
| `--surface-recessed` | `#F0EEE9` | User message bubble, sidebar canvas, inline pills |
| `--border-hairline` | `rgba(24, 24, 27, 0.09)` | Subtle panel & composer borders |
| `--ink-primary` | `#18181B` | Primary assistant prose & headings (`16.9:1`) |
| `--ink-secondary` | `#52525B` | Tool summaries & timestamps (`7.2:1`) |
| `--ink-tertiary` | `#71717A` | Subtle placeholders & shortcuts (`4.6:1`) |
| `--accent-primary` | `#0F766E` | Deep Studio Teal (send button, active tool pulse, focus ring) |
| `--accent-hover` | `#115E59` | Deep teal hover |
| `--accent-tint` | `#F0FDFA` | Active citation / selected thread tint |

### Dark Mode (`[data-mode="dark"]` — Warm Graphite Studio)
| Token | Hex | Role |
| :--- | :--- | :--- |
| `--surface-canvas` | `#141413` | Warm graphite canvas |
| `--surface-elevated` | `#1E1E1C` | Composer & artifact pane |
| `--surface-recessed` | `#272724` | User bubble & code header |
| `--border-hairline` | `rgba(244, 244, 245, 0.09)` | Hairline dividers |
| `--ink-primary` | `#F4F4F2` | Primary prose |
| `--ink-secondary` | `#A1A19A` | Muted UI metadata |
| `--accent-primary` | `#14B8A6` | Calm luminous teal |

### Pure Semantic Status Colors
- **Tool Completed / Verified:** `#0F766E`
- **Tool Failed / Error:** `#BE123C`
- **Running / Streaming:** `#B45309`

---

## 3. Typography & Font Stack

- **Open-Source Default (`fa`):** Heading `Estedad` (`600–700`) + Chat Prose `Vazirmatn` (`400–500`) + Code `JetBrains Mono`.
- **Commercial Upgrade (`fa`):** Heading `Dana` (`600–700`) + Chat Prose `IRANSansX` (`400`).
- **Arabic Adaptation (`ar`):** Heading `Cairo` (`600–700`) + Chat Prose `IBM Plex Sans Arabic` (`400`).
- **Scale:**
  - Assistant Prose: `15.5px–16px`, `line-height: 1.8`, `letter-spacing: 0`, `max-width: 72ch`
  - Markdown H2/H3 in Replies: `18px–20px`, `font-weight: 700`, `line-height: 1.45`
  - Code Blocks (`pre > code`): `13.5px`, `JetBrains Mono`, `line-height: 1.6`, `dir="ltr"`
  - Tool Step Pill: `13px`, `font-weight: 500`

---

## 4. Spatial System, Radius & Elevation

- **Layout:** `260px` collapsible thread sidebar (`inline-start`) + centered `768px` conversation stream + optional `45%` split Artifact Canvas on `inline-end`.
- **Radius Personality (Friendly Precision):** Composer box `16px`, user message bubble `14px`, tool-call accordion `10px`, send button `10px` or `9999px`.
- **Elevation:** Flat bubbles in the stream; subtle `0 4px 20px rgba(24,24,27,0.06)` exclusively on the floating bottom prompt composer.

---

## 5. Core Component Specifications

- **Floating Prompt Composer:** Centered bottom container (`--surface-elevated`), `1px` hairline border that shifts to `--accent-primary` on focus, auto-growing RTL `<textarea>`, attach/model selector on `inline-start`, send/stop button on `inline-end`.
- **Assistant Message vs. User Message:** User prompt sits in a soft `--surface-recessed` rounded bubble (`ms-auto max-w-[82%]`); assistant reply flows full-width on canvas with zero bubble chrome for maximum reading clarity.
- **BiDi Code Block:** Dark slate header bar (`dir="ltr"`) showing language label on left and `کپی کد` button on right; `<pre>` body strictly `dir="ltr" text-left overflow-x-auto`.
- **Tool-Call Accordion:** Compact single-line status pill (`جستجو در مستندات...`) with subtle spinner/checkmark, expandable to inspect JSON inputs/outputs in `dir="ltr"`.

---

## 6. RTL, BiDi & Locale Rules

- **Mixed Persian + Code Protection:** Every inline `<code>` element MUST have `direction: ltr; unicode-bidi: isolate;` so sentences like «تابع `fetchUser()` خروجی `JSON` برمی‌گرداند» never scramble punctuation.
- **Send Icon Orientation:** If using a directional paper-plane/arrow icon inside the send button, mirror it with `rtl-flip` so it points naturally toward the conversation flow.
- **Arabic (`ar`):** Swap prose font to `IBM Plex Sans Arabic` and headings to `Cairo`; all BiDi code and streaming table rules apply identically.

---

## 7. Do / Don't Guardrails for AI Agents

- **DO:** Use Deep Studio Teal (`#0F766E`) and warm chalk/graphite—proving AI products can look timeless without purple neon.
- **DO:** Isolate every `<pre>`, `<code>`, and JSON payload in `dir="ltr"`.
- **DON'T:** Wrap assistant replies in cramped bordered boxes that shrink tables and code blocks.
- **DON'T:** Use `tracking-tight` on Persian/Arabic headings or streaming markdown titles.

---

## 8. Ready-to-Paste CSS Token Block

```css
:root {
  --surface-canvas: #f9f8f6;
  --surface-elevated: #ffffff;
  --surface-recessed: #f0eee9;
  --border-hairline: rgba(24, 24, 27, 0.09);
  --ink-primary: #18181b;
  --ink-secondary: #52525b;
  --ink-tertiary: #71717a;
  --accent-primary: #0f766e;
  --accent-hover: #115e59;
  --accent-tint: #f0fdfa;
  --radius-card: 16px;
  --radius-control: 10px;
}
```
