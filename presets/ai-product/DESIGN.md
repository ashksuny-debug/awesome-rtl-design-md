---
version: "1.0"
name: ai-product
direction: rtl
locales: ["fa-IR", "ar-AE", "ar-SA"]
inspiration_dna: ["Claude (warm paper & calm prose)", "Perplexity (teal-ink answer workspace)", "OpenAI (clean full-width stream)"]
description: >
  Anti-cliché AI assistant and agentic workspace built RTL-first. Warm chalk light canvas and
  warm graphite dark mode anchored by Deep Studio Teal—replacing neon-purple AI tropes with
  flawless BiDi prose, streaming tables, tool-call accordions, and isolated LTR code blocks.
colors:
  primary: "#0F766E"
  primary-dark: "#14B8A6"
  primary-hover: "#115E59"
  canvas: "#F9F8F6"
  surface-card: "#FFFFFF"
  surface-recessed: "#F0EEE9"
  hairline: "rgba(24, 24, 27, 0.09)"
  ink: "#18181B"
  body: "#52525B"
  muted: "#71717A"
  dark-canvas: "#141413"
  dark-surface: "#1E1E1C"
  dark-recessed: "#272724"
  dark-ink: "#F4F4F2"
  positive: "#0F766E"
  negative: "#BE123C"
  warning: "#B45309"
typography:
  chat-prose:
    fontFamily: "'Vazirmatn', 'Inter', system-ui, sans-serif"
    fontSize: "15.5px"
    fontWeight: 400
    lineHeight: 1.8
    letterSpacing: "0"
  markdown-h2:
    fontFamily: "'Estedad', 'Vazirmatn', sans-serif"
    fontSize: "20px"
    fontWeight: 700
    lineHeight: 1.45
    letterSpacing: "0"
  code-block:
    fontFamily: "'JetBrains Mono', monospace"
    fontSize: "13.5px"
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: "0"
---

# DESIGN.md — Anti-Cliché AI Product & Agent Workspace (`ai-product`)

> **Domain:** AI Assistants, Agentic Workbenches, RAG Knowledge Tools, Coding Copilots & Prompt Studios (`fa-IR` primary + `ar` ready).

---

## 1. Identity & Brand DNA

- **We Are:** Calm, paper-warm (`{colors.canvas}` / `{colors.dark-canvas}`), BiDi-masterful across Persian prose + LTR code, action-oriented with clean tool-call accordions.
- **We Are Not:** **NOT** pitch-black with neon purple glowing orbs, not a sparkly gimmick UI, not a broken chat where inline English code scrambles Persian sentences.

---

## 2. Typography & Font Stack

- **Open-Source Default (`fa`):** Heading `Estedad` (`600–700`) + Prose `Vazirmatn` (`400–500`) + Code `JetBrains Mono`.
- **Commercial Upgrade (`fa`):** Heading `Dana` (`600–700`) + Prose `IRANSansX` (`400`).
- **Arabic Adaptation (`ar`):** Heading `Cairo` (`600–700`) + Prose `IBM Plex Sans Arabic` (`400`).

---

## 3. Core Component Specifications

- **Layout:** `260px` collapsible thread sidebar (`inline-start`) + centered `768px` conversation stream + optional `45%` split Artifact Canvas on `inline-end`.
- **Message Hierarchy:** User prompt in a soft `{colors.surface-recessed}` bubble (`ms-auto max-w-[82%]`); assistant reply flows full-width on canvas for maximum reading clarity.
- **BiDi Code Block:** Dark slate header (`dir="ltr"`) + `<pre>` strictly `dir="ltr" text-left overflow-x-auto`.
- **Floating Composer:** `16px` radius, `1px` border shifting to `{colors.primary}` on focus, subtle `0 4px 20px rgba(24,24,27,0.06)` elevation.

---

## 4. RTL & BiDi Guardrails

- Wrap every inline `<code>` in `direction: ltr; unicode-bidi: isolate;` so mixed sentences never scramble punctuation.
- Mirror directional send icons with `.rtl-flip`. Zero `tracking-tight` on streaming Markdown headings.

---

## 5. Ready-to-Paste CSS Token Block

```css
:root {
  --surface-canvas: #f9f8f6;
  --surface-elevated: #ffffff;
  --surface-recessed: #f0eee9;
  --border-hairline: rgba(24, 24, 27, 0.09);
  --ink-primary: #18181b;
  --ink-secondary: #52525b;
  --accent-primary: #0f766e;
  --accent-hover: #115e59;
}
```
