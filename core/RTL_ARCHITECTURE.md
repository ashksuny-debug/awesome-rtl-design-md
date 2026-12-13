# Core Specification: RTL & BiDi Architecture (`RTL_ARCHITECTURE.md`)

> **Status:** Non-negotiable core rule. Every preset, component, and AI agent adapter in `awesome-rtl-design-md` MUST enforce these rules without exception.

---

## 1. Document-Level Direction & Locale

Always declare both `dir` and `lang` on the root `<html>` element so browsers, screen readers, and font shaping engines behave predictably:

```html
<!-- Persian (Primary MVP) -->
<html lang="fa" dir="rtl">

<!-- Arabic (Structural RTL Readiness) -->
<html lang="ar" dir="rtl">
```

Never rely on CSS `direction: rtl` alone on `<body>` without `dir="rtl"` in HTML—native form controls, scrollbars, and BiDi algorithms depend on the HTML attribute.

---

## 2. Strict Logical Properties Only (Zero Physical Classes)

Physical directional properties break layouts when switching between RTL and LTR or when composing nested BiDi blocks. **Ban all physical directional utilities** in CSS and Tailwind.

| Banned (Physical) | Mandatory (Logical) | CSS Equivalent |
| :--- | :--- | :--- |
| `ml-*` / `mr-*` | `ms-*` / `me-*` | `margin-inline-start` / `margin-inline-end` |
| `pl-*` / `pr-*` | `ps-*` / `pe-*` | `padding-inline-start` / `padding-inline-end` |
| `left-*` / `right-*` | `start-*` / `end-*` | `inset-inline-start` / `inset-inline-end` |
| `text-left` / `text-right` | `text-start` / `text-end` | `text-align: start` / `text-align: end` |
| `border-l-*` / `border-r-*` | `border-s-*` / `border-e-*` | `border-inline-start` / `border-inline-end` |
| `rounded-l-*` / `rounded-r-*` | `rounded-s-*` / `rounded-e-*` | `border-start-start-radius`, etc. |
| `scroll-ml-*` / `scroll-mr-*` | `scroll-ms-*` / `scroll-me-*` | `scroll-margin-inline-start` / `end` |

### Directional Transforms & Animations

Never hardcode `translate-x-4` for forward motion without RTL awareness. Use `rtl:-translate-x-*` or logical CSS variables (`--dir-factor: -1` in `[dir="rtl"]`).

---

## 3. BiDi Number, Sign & Code Isolation (`.num-ltr`)

In RTL paragraphs, signed numbers, percentages, phone numbers, IBANs, credit cards, and version strings get visually scrambled by the Unicode BiDi algorithm (e.g., `-14.2%` displays as `14.2%-` or `%14.2-`).

**Mandatory Utility:**

```css
.num-ltr {
  direction: ltr;
  unicode-bidi: isolate;
  display: inline-block;
  font-variant-numeric: tabular-nums;
}
```

**Always wrap with `.num-ltr` (or `<bdi dir="ltr">`):**
- Signed percentages and deltas (`+12.4%`, `-3.8%`, `+$1,250`)
- Phone numbers (`+98 912 345 6789`, `+971 50 123 4567`)
- Bank cards, IBANs (`IR...`, `AE...`), tracking codes, order IDs
- Email addresses, URLs, API keys, and inline code snippets (`<code>` should always enforce `direction: ltr; unicode-bidi: isolate;`)

**Never** rely on manual Unicode control characters (`\u200E`) scattered in JSX when semantic CSS isolation (`.num-ltr` or `<bdi>`) solves it cleanly.

---

## 4. Iconography & Media Mirroring Rules

Not everything flips in RTL. Apply mirroring strictly by semantic meaning:

### MUST Flip (`rtl:-scale-x-100` or `.rtl-flip`)
- Directional navigation arrows (`ArrowRight`, `ChevronLeft`, `ArrowUpRight` indicating "next/back")
- Progress/flow icons representing reading order (reply, forward, redo/undo, logout door, sidebar collapse)
- Text alignment icons and bulleted list icons

### MUST NOT Flip (Keep Original Orientation)
- **Charts, sparklines, and time-series graphs** (time flows left-to-right on financial/analytics axes unless explicitly localized otherwise; never CSS-flip an SVG chart!)
- **Media playback controls** (`Play`, `Pause`, `FastForward`, `Rewind`, volume sliders)
- **Checkmarks (`✓`)**, search magnifying glasses, clocks, locks, stars, hearts, and brand logos
- **Question marks:** Use the proper Persian/Arabic glyph `؟` (U+061F) in text, not a mirrored Latin `?`

---

## 5. Locale Matrix: Persian (`fa`) vs. Arabic (`ar`)

Because `awesome-rtl-design-md` is **RTL-First (Persian MVP + Arabic-ready)**, agents must respect the subtle differences between `fa` and `ar`—never treat them as identical:

| Dimension | Persian (`fa-IR`) | Arabic (`ar-AE` / `ar-SA`) |
| :--- | :--- | :--- |
| **Numerals** | Persian digits `۰ ۱ ۲ ۳ ۴ ۵ ۶ ۷ ۸ ۹` (via `fa-IR` locale or Persian-numeral font feature) for prose/UI; Western `0-9` acceptable in dense code/quant terminals if consistent | Western Arabic digits `0-9` are standard in Gulf fintech/SaaS (`ar-AE`, `ar-SA`); Eastern Arabic `٠١٢٣` optional in editorial (`ar-EG`) |
| **Calendar** | **Jalali (Solar Hijri)** (`۱۴۰۵/۰۹/۲۲`) via `Intl.DateTimeFormat('fa-IR')` | **Gregorian** (primary for Gulf business/fintech) or **Hijri** (optional toggle) |
| **Currency** | `تومان` (Toman — default for consumer UX) or `ریال` (Rial — banking/regulatory); unit placed **after** number: `۱٬۲۵۰٬۰۰۰ تومان` | `د.إ` / `AED`, `ر.س` / `SAR`, or `$`; keep symbol and amount cleanly isolated |
| **Thousands Separator** | Persian comma `٬` (U+066C) or standard `,` via `Intl.NumberFormat('fa-IR')` | Standard `,` (Gulf) or `٬` via `Intl.NumberFormat('ar-AE')` |
| **Punctuation** | `،` (comma), `؛` (semicolon), `؟` (question mark), `« »` (guillemets for quotes) | `،`, `؛`, `؟`, `« »` |
| **Word Joiner** | **Half-space (ZWNJ `‌`, U+200C)** is mandatory in compound words (`می‌شود`, `برنامه‌نویسی`, `طراحی‌ها`) | No ZWNJ in standard Arabic orthography |

---

## 6. Forms, Inputs & BiDi UX

- **Email, URL, Password, OTP, and Numeric Inputs:** Set `dir="ltr"` on the `<input>` element while keeping its `<label>` and helper text `dir="rtl"` and `text-start`.
- **Placeholders in LTR Inputs:** If the placeholder is Persian/Arabic (e.g., `شماره موبایل خود را وارد کنید`), align placeholder `text-start` or use an example format (`0912 345 6789`) in LTR to avoid jarring cursor jumps.
- **Input Prefix/Suffix Icons:** Place icons using `start-3` / `end-3` and matching `ps-10` / `pe-10`.
