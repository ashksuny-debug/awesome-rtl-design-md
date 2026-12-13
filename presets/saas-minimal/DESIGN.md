# DESIGN.md — Minimal Engineering SaaS (`saas-minimal`)

> **Domain:** B2B SaaS, Issue Trackers, Developer Tools, Operations Dashboards & CRM Workbenches (Persian `fa-IR` primary + `ar` ready).

---

## 1. Identity & Brand DNA

- **We Are:**
  1. **Fast & Keyboard-First:** Compact navigation, `Cmd/Ctrl + K` command palette, instant inline filtering, zero wasted chrome.
  2. **Crisp & Neutral:** Cool architectural slate surfaces let user data, status pills, and code snippets take center stage.
  3. **High-Density Without Chaos:** Disciplined `4px` spatial rhythm keeps 12+ rows of operational data effortlessly legible.
- **We Are Not:**
  1. Not a bloated enterprise portal with nested multi-color sidebars.
  2. Not a dark-mode-only purple-glow landing page masquerading as a web app.
  3. Not oversized consumer cards with `32px` padding around 2 words.

---

## 2. Color System & Semantic Tokens

### Light Mode (Crisp Slate Workspace)
| Token | Hex | Role & Contrast |
| :--- | :--- | :--- |
| `--surface-canvas` | `#F8FAFC` | Workspace shell / sidebar canvas |
| `--surface-elevated` | `#FFFFFF` | Main content pane, cards, modals |
| `--surface-recessed` | `#F1F5F9` | Hover rows, keyboard shortcuts, segmented controls |
| `--border-hairline` | `#E2E8F0` | Crisp `1px` panel and row dividers |
| `--ink-primary` | `#0F172A` | Primary headings & titles (`16.7:1`) |
| `--ink-secondary` | `#475569` | Body copy & descriptions (`7.5:1`) |
| `--ink-tertiary` | `#64748B` | IDs, timestamps, hints (`4.7:1`) |
| `--accent-primary` | `#4338CA` | Deep Indigo (primary CTA, active tab, focus ring) |
| `--accent-hover` | `#3730A3` | Indigo hover |
| `--accent-tint` | `#EEF2FF` | Active nav item & selection highlight |

### Dark Mode (`[data-mode="dark"]` — Graphite Workbench)
| Token | Hex | Role |
| :--- | :--- | :--- |
| `--surface-canvas` | `#0B0E14` | Shell canvas |
| `--surface-elevated` | `#12161F` | Elevated panes & cards |
| `--surface-recessed` | `#1A202C` | Hover & recessed controls |
| `--border-hairline` | `rgba(226, 232, 240, 0.08)` | Hairline borders |
| `--ink-primary` | `#F1F5F9` | Primary ink |
| `--ink-secondary` | `#94A3B8` | Secondary ink |
| `--accent-primary` | `#6366F1` | Soft Indigo |

### Pure Semantic Status Colors
- **Done / Healthy:** `#059669` (tint `#ECFDF5`)
- **Blocked / Error:** `#DC2626` (tint `#FEF2F2`)
- **In Progress / Warning:** `#D97706` (tint `#FFFBEB`)
- **Backlog / Neutral:** `#64748B` (tint `#F1F5F9`)

---

## 3. Typography & Font Stack

- **Open-Source Default (`fa`):** Heading `Estedad` (`600–700`) + Body `Vazirmatn` (`400–500`) + Mono `JetBrains Mono`.
- **Commercial Upgrade (`fa`):** Heading `Yekan Bakh` (`600–700`) + Body `IRANSansX` (`400–500`).
- **Arabic Adaptation (`ar`):** `IBM Plex Sans Arabic` (`400, 500, 600`) + `JetBrains Mono`.
- **Scale:**
  - Page H1: `20px–22px`, `font-weight: 700`, `line-height: 1.4`, `letter-spacing: 0`
  - Panel H2: `16px`, `font-weight: 600`, `line-height: 1.45`
  - Body / List Row: `14px`, `font-weight: 400`, `line-height: 1.65`
  - Issue ID / Kbd Shortcut: `12px`, `JetBrains Mono`, `.num-ltr`

---

## 4. Spatial System, Radius & Elevation

- **Compact Density:** Row heights `40px–44px`, card padding `16px–20px`, modal padding `24px`.
- **Radius:** Cards/Modals `10px`, Buttons/Inputs `6px`, Tags `9999px` (pill) or `4px` (code/ID).
- **Elevation:** Flat `1px` borders inside the workbench; soft `0 10px 30px rgba(15,23,42,0.12)` for the Command Palette (`Cmd+K`) and popovers.

---

## 5. Core Component Specifications

- **App Shell:** `240px` collapsible `inline-start` sidebar (`--surface-canvas`) + `52px` sticky top bar with breadcrumb (`text-start`) and search trigger (`جستجو...` + `<kbd class="num-ltr">⌘K</kbd>`).
- **Command Palette:** Centered `560px` modal, instant Persian/English search, logical keyboard arrows, grouped sections.
- **Data List / Issue Row:** Status dot (`me-2.5`), monospace ID (`.num-ltr text-tertiary`), Persian title (`truncate`), assignee avatar & Jalali date on `inline-end`.
- **Filter Bar:** Inline segmented pills with clear active ring, zero page reload.

---

## 6. RTL, BiDi & Locale Rules

- **Issue IDs & Branch Names:** Always isolate `ENG-412`, `feat/rtl-sidebar`, and API paths with `.num-ltr` / `bidi-code`.
- **Keyboard Shortcuts:** Render `<kbd>` combos (`Ctrl + K`) in `dir="ltr"` so keys never invert.
- **Arabic (`ar`):** Switch root font to `IBM Plex Sans Arabic`, dates to Gregorian, and keep all logical utilities unchanged.

---

## 7. Do / Don't Guardrails for AI Agents

- **DO:** Build compact, realistic interactive tables, filter bars, and slide-over detail drawers (`end-0`).
- **DO:** Mirror sidebar collapse and breadcrumb chevron icons with `rtl-flip`.
- **DON'T:** Use `left-0` / `right-0` on drawers or popovers—always use `start-0` / `end-0`.
- **DON'T:** Add decorative gradients behind dashboard headers.

---

## 8. Ready-to-Paste CSS Token Block

```css
:root {
  --surface-canvas: #f8fafc;
  --surface-elevated: #ffffff;
  --surface-recessed: #f1f5f9;
  --border-hairline: #e2e8f0;
  --ink-primary: #0f172a;
  --ink-secondary: #475569;
  --ink-tertiary: #64748b;
  --accent-primary: #4338ca;
  --accent-hover: #3730a3;
  --accent-tint: #eef2ff;
  --radius-card: 10px;
  --radius-control: 6px;
}
```
