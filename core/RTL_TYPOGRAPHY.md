# Core Specification: Persian & Arabic Typography (`RTL_TYPOGRAPHY.md`)

> **Status:** Non-negotiable core rule. Connected Arabic-script glyphs (Persian & Arabic) follow fundamentally different optical rules than Latin scripts.

---

## 1. The Golden Rule: `letter-spacing: 0` (ALWAYS)

Persian and Arabic are **cursive, connected scripts**. Applying any non-zero `letter-spacing` (`tracking-tight`, `tracking-wide`, `-0.02em`, `0.05em`) physically breaks the ligatures between letters and makes text look corrupted and unreadable.

```css
/* MANDATORY on all Persian & Arabic text elements */
[dir="rtl"] h1,
[dir="rtl"] h2,
[dir="rtl"] h3,
[dir="rtl"] h4,
[dir="rtl"] p,
[dir="rtl"] span,
[dir="rtl"] button,
[dir="rtl"] a {
  letter-spacing: 0 !important;
}
```

- **Never** port Tailwind's `tracking-tight` on headings or `tracking-widest uppercase` on eyebrow badges from English presets into Persian/Arabic.
- **Exception:** Pure Latin/numeric sub-elements explicitly marked with `dir="ltr"` (such as ticker symbols `BTC-USD`, monospace code, or Latin brand marks) may use tracking.

---

## 2. Line-Height Standards (Vertical Rhythm)

Arabic-script glyphs have tall ascenders (`ا، ل، ک، گ`), deep descenders (`ق، ی، ن، ص`), and stacked diacritics/dots (`پ، چ، ژ، ث، ش`). Latin line-heights (`1.1`–`1.4`) cause lines to collide vertically.

| Role | Latin Typical | **Persian / Arabic Mandatory** | Tailwind Utility |
| :--- | :--- | :--- | :--- |
| **Display / Hero H1** | `1.05 – 1.15` | **`1.30 – 1.40`** | `leading-[1.35]` |
| **Section Headings (H2–H3)** | `1.20` | **`1.40 – 1.50`** | `leading-[1.45]` |
| **UI Labels, Buttons, Nav** | `1.25` | **`1.45 – 1.55`** | `leading-normal` |
| **Body Copy (UI / Cards)** | `1.50` | **`1.70 – 1.80`** | `leading-[1.75]` |
| **Long-Form Editorial / Articles** | `1.65` | **`1.85 – 2.00`** | `leading-[1.9]` |
| **Compact Table Cells** | `1.25` | **`1.50`** | `leading-6` |

---

## 3. Mandatory `tabular-nums` for Data & Commerce

All KPIs, financial figures, prices (Toman, Rial, AED, SAR, USD), countdowns, and table columns MUST use tabular figures so digits align vertically and never jitter during live updates:

```css
.tabular-nums {
  font-variant-numeric: tabular-nums;
}
```

---

## 4. Font Sizing & Optical Balance

Arabic-script fonts optically appear ~8–12% smaller than Latin fonts at the same `px` size due to shorter x-height (medial glyph height):

- **Body text floor:** `15px`–`16px` (`0.9375rem`–`1rem`) for UI; `17px`–`18px` for long-form reading. Never drop body copy below `14px`.
- **Micro-labels / Captions:** Minimum `12px` (`0.75rem`) with `font-weight: 500` so dots (`نقطه‌ها`) remain crisp on non-Retina screens.
- **Avoid `font-weight: 300` (Light)** below `20px`—thin strokes vanish on Windows ClearType displays.

---

## 5. Script-Specific Orthography & Rendering

### Persian (`fa`)
- **Zero-Width Non-Joiner (نیم‌فاصله / ZWNJ `‌`, U+200C):** Always use ZWNJ in prefixes (`می‌تواند`, `نمی‌شود`), plural suffixes (`سیستم‌ها`, `کارت‌های`), and compound nouns (`دیزاین‌سیستم`, `راست‌به‌چپ`). Never replace ZWNJ with a full space or merge words without it.
- **Correct Persian Characters:** Always use Persian `ی` (U+06CC) and `ک` (U+06A9)—never Arabic `ي` (U+064A) or `ك` (U+0643) in Persian UI copy.
- **Line Measure:** Optimal reading width for Persian prose is `60ch–72ch` (`max-w-prose` or `~680px`).

### Arabic (`ar` — Structural Support)
- **Correct Arabic Characters:** Use `ي` (U+064A), `ك` (U+0643), and `ة` (Taa Marbuta) properly—never reuse Persian `ی/ک` in Arabic copy.
- **Text Alignment:** Prefer `text-start` (ragged end) over `text-justify` on web UI to prevent awkward Kashida stretching or giant word gaps.
- **Font Fallback Stack:** Always pair Arabic UI with an Arabic-native face (`IBM Plex Sans Arabic`, `Readex Pro`, `Cairo`, `Noto Sans Arabic`) rather than falling back to Persian-only display faces.

---

## 6. Mixed-Script (BiDi) Font Stack

When Persian/Arabic text contains inline English terms (e.g., `React`, `API`, `Stripe`), define a clean fallback stack where the RTL font sits first and a crisp geometric Latin sans sits right behind it (or use `unicode-range` in `@font-face`):

```css
:root {
  --font-sans-fa: "Vazirmatn", "Inter", system-ui, -apple-system, sans-serif;
  --font-sans-ar: "IBM Plex Sans Arabic", "Inter", system-ui, -apple-system, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
}
```

---

## 6. Mobile & Cross-OS Visual QA Guardrails (Hard-Won Rules)

1. **Zero Private-Use Unicode Glyphs:** Never use OS-specific characters such as `` (U+F8FF) or inconsistent color emojis for UI navigation icons — they render as missing-glyph tofu boxes (`▯`) on Android/Linux. Always use inline monochrome `<svg>` icons.
2. **Isolate Inline Hex Codes & Technical Metadata:** Inline `#RRGGBB` values or parenthetical English metadata like `(578 lines)` inside Persian/Arabic prose will flip `#` or `)` in BiDi reordering unless wrapped in `<span class="num-ltr mono">...</span>`.
3. **Single-Row Mobile Sticky Bars:** Keep mobile sticky headers `flex-wrap: nowrap` and hide verbose file paths below `820px` so sticky bars never consume 3 rows of mobile viewport height.
