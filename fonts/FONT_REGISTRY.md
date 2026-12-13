# Persian & Arabic Font Registry (`FONT_REGISTRY.md`)

> **License Policy:** This repository strictly separates **Open-Source / Free CDN fonts** (used as defaults across all presets) from **Commercial Persian fonts** (config-only recipes; NO commercial font binaries are ever hosted or redistributed here).

---

## 1. Open-Source Persian Fonts (Default & CDN-Ready)

| Font Family | Persian Name | License | Weights / Variable | Best For | Google Fonts / CDN |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Vazirmatn** | وزیرمتن | SIL OFL 1.1 | Variable (`100–900`) | Universal UI, Fintech, SaaS, Editorial body | [Google Fonts](https://fonts.google.com/specimen/Vazirmatn) |
| **Estedad** | استعداد | SIL OFL 1.1 | Variable (`100–900`) | Modern SaaS, Tech products, Geometric headings | `cdn.jsdelivr.net/gh/aminabedi68/Estedad` |
| **Sahel** | ساحل | SIL OFL 1.1 | `300, 400, 600, 700, 900` | Friendly consumer apps, Luxury e-commerce | `cdn.jsdelivr.net/gh/rastikerdar/sahel-font` |
| **Shabnam** | شبنم | SIL OFL 1.1 | `100, 300, 400, 500, 700` | Clean dashboards, minimal forms | `cdn.jsdelivr.net/gh/rastikerdar/shabnam-font` |
| **Samim** | صمیم | SIL OFL 1.1 | `400, 500, 700` | Warm editorial & community platforms | `cdn.jsdelivr.net/gh/rastikerdar/samim-font` |
| **Lalezar** | لاله‌زار | SIL OFL 1.1 | `400` (Display) | Bold campaign banners, editorial display titles | [Google Fonts](https://fonts.google.com/specimen/Lalezar) |

### Quick Google Fonts Import (`Vazirmatn` + `Inter`)

```html
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link
  href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Vazirmatn:wght@400;500;600;700;800&display=swap"
  rel="stylesheet"
/>
```

---

## 2. Open-Source Arabic Fonts (Structural `ar` Readiness)

| Font Family | License | Weights / Variable | Best For | Source |
| :--- | :--- | :--- | :--- | :--- |
| **IBM Plex Sans Arabic** | SIL OFL 1.1 | `300, 400, 500, 600, 700` | Gulf Fintech, Enterprise SaaS, Institutional UI | [Google Fonts](https://fonts.google.com/specimen/IBM+Plex+Sans+Arabic) |
| **Readex Pro** | SIL OFL 1.1 | Variable (`200–700`) | Luxury retail, crisp modern web products | [Google Fonts](https://fonts.google.com/specimen/Readex+Pro) |
| **Cairo** | SIL OFL 1.1 | Variable (`200–1000`) | AI products, contemporary tech & marketing | [Google Fonts](https://fonts.google.com/specimen/Cairo) |
| **Tajawal** | SIL OFL 1.1 | `400, 500, 700, 800` | Clean consumer apps & dashboards | [Google Fonts](https://fonts.google.com/specimen/Tajawal) |
| **Noto Sans Arabic** | SIL OFL 1.1 | Variable (`100–900`) | Long-form journalism, multi-script documentation | [Google Fonts](https://fonts.google.com/specimen/Noto+Sans+Arabic) |

---

## 3. Commercial Persian Fonts (Config-Only — Bring Your Own License)

> **Important:** Purchase a valid license from the official Iranian type foundry (e.g., FontIran / Damoon / Studio) before using these in production. Place your purchased `.woff2` files in `/public/fonts/` and drop in the `@font-face` recipe below.

| Font Family | Persian Name | Character & Best Use Case | Recommended Role |
| :--- | :--- | :--- | :--- |
| **IRANSansX** | ایران‌سنس ایکس | Industry-standard clarity, crisp variable weights & `ss02` Persian digits | UI Body, Fintech, Enterprise |
| **Yekan Bakh** | یکان بخ | Geometric precision, strong brand voice, modern banking & SaaS | Headings + UI |
| **Peyda** | پیدا | High-craft editorial & geometric display authority | Display Headings, Luxury, Fintech |
| **Dana** | دانا | Friendly, rounded geometric warmth for consumer apps & startups | UI Body + Headings |
| **Pelak** | پلاک | Architectural, bold modernist identity | Hero Display & Marketing |
| **Kalameh** | کلمه | Expressive headline impact for media & magazines | Editorial Headlines |

### 10-Second Commercial `@font-face` Drop-In Template

```css
/* Example: Self-hosted licensed Variable WOFF2 (IRANSansX / Yekan Bakh / Peyda / Dana) */
@font-face {
  font-family: "CustomPersianUI";
  src: url("/fonts/CustomPersianUI-VF.woff2") format("woff2-variations");
  font-weight: 100 900;
  font-style: normal;
  font-display: swap;
}

/* Optional: Enable Persian numerals via OpenType stylistic set (check your foundry docs, e.g., ss02) */
.fa-digits {
  font-feature-settings: "ss02" 1;
}

/* Override the design system token in one line */
:root {
  --font-sans-fa: "CustomPersianUI", "Vazirmatn", "Inter", sans-serif;
}
```
