# Curated Persian & Arabic Font Pairings (`FONT_PAIRINGS.md`)

> Every pairing below respects optical height balance, crisp dot rendering at small sizes, and `letter-spacing: 0`. Always use **Open-Source** pairings as your immediate default, and swap in **Commercial Upgrades** when you own the license.

---

## 1. Domain-Matched Pairings

### Fintech & Institutional Finance (`fintech-institutional`)
- **Open-Source (`fa`):** Heading `Vazirmatn` (`700–800`) + Body `Vazirmatn` (`400–500`) + Code/Tickers `JetBrains Mono`
- **Commercial Upgrade (`fa`):** Heading `Peyda` (`700`) + Body `IRANSansX` (`400–500`) or `Yekan Bakh` (`400–600`)
- **Arabic (`ar`):** Heading `IBM Plex Sans Arabic` (`600–700`) + Body `IBM Plex Sans Arabic` (`400–500`)
- **Why it works:** Uniform stroke contrast and reliable `tabular-nums` keep high-density balance sheets and order books effortlessly scannable.

### Minimal SaaS & Engineering Workbench (`saas-minimal`)
- **Open-Source (`fa`):** Heading `Estedad` (`600–700`) + Body `Vazirmatn` (`400–500`) + Mono `JetBrains Mono`
- **Commercial Upgrade (`fa`):** Heading `Yekan Bakh` (`600–700`) + Body `IRANSansX` (`400–500`)
- **Arabic (`ar`):** Heading `IBM Plex Sans Arabic` (`600`) + Body `IBM Plex Sans Arabic` (`400`)
- **Why it works:** `Estedad` / `Yekan Bakh` gives crisp geometric structure to sidebar headers and modals while `Vazirmatn` / `IRANSansX` excels in dense 13–14px UI rows.

### Luxury E-Commerce & Fashion (`ecommerce-luxury`)
- **Open-Source (`fa`):** Heading `Sahel` (`700`) or `Estedad` (`600`) + Body `Vazirmatn` (`400`)
- **Commercial Upgrade (`fa`):** Heading `Peyda` (`600–700`) or `Pelak` (`700`) + Body `Dana` (`400–500`)
- **Arabic (`ar`):** Heading `Readex Pro` (`600`) + Body `Readex Pro` (`400`)
- **Why it works:** Controlled stroke modulation feels bespoke and editorial without sacrificing price-tag clarity.

### Editorial Magazine & Long-Form Media (`editorial-magazine`)
- **Open-Source (`fa`):** Display `Lalezar` (`400`, hero only) / H2 `Estedad` (`700`) + Body `Vazirmatn` (`400`, `18px`, `line-height: 1.9`)
- **Commercial Upgrade (`fa`):** Heading `Kalameh` (`700`) or `Peyda` (`700`) + Body `IRANSansX` (`400`)
- **Arabic (`ar`):** Heading `Cairo` (`700`) + Body `Noto Sans Arabic` (`400`, `18px`, `line-height: 1.9`)
- **Why it works:** High readability over 2,000+ word Persian/Arabic articles with strong visual rhythm between headline and body.

### AI Product & Agent Workspace (`ai-product`)
- **Open-Source (`fa`):** Heading `Estedad` (`600–700`) + Body `Vazirmatn` (`400–500`) + Code `JetBrains Mono`
- **Commercial Upgrade (`fa`):** Heading `Dana` (`600–700`) + Body `IRANSansX` (`400`)
- **Arabic (`ar`):** Heading `Cairo` (`600–700`) + Body `IBM Plex Sans Arabic` (`400`)
- **Why it works:** Fast visual scanning across streaming markdown replies, tool cards, and nested LTR code blocks.

---

## 2. Pairing Guardrails for Agents

1. **Max 2 font families** (plus 1 monospace for code/data)—never mix 3+ Persian/Arabic families on one page.
2. **Never pair two display faces** (e.g., `Lalezar` + `Kalameh`) together; keep body copy in a neutral, high-legibility UI face.
3. **Always declare `font-display: swap`** and clean system fallbacks so text renders immediately with zero invisible-text flash (FOIT).
