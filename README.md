# awesome-rtl-design-md

> **The Open-Source, Agent-Agnostic `DESIGN.md` Registry, Universal RTL Adapter, Linter & Live Playground Built RTL-First for Persian (`fa`) & Arabic (`ar`) Web Products.**
>
> **مخزن متن‌باز، استاندارد و مستقل از ایجنت (`DESIGN.md`) ویژه وب‌سایت‌ها و محصولات دیجیتال فارسی و راست‌به‌چپ (با زیرساخت آماده عربی + مبدل خودکار کل اکوسیستم `awesome-design-md`).**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Spec: DESIGN.md YAML](https://img.shields.io/badge/Spec-DESIGN.md%20YAML%201.0-2563eb.svg)](#presets-catalog-v120--کاتالوگ-پریست‌ها)
[![RTL-First](https://img.shields.io/badge/Direction-RTL--First-0f766e.svg)](#repository-architecture--معماری-مخزن)
[![Locales](https://img.shields.io/badge/Locales-fa%20%7C%20ar--ready-1d4ed8.svg)](#language-scope--گستره-زبانی)

---

## Why `awesome-rtl-design-md`? / چرا این پروژه؟

AI coding agents (**Hermes Agent**, **Antigravity**, **OpenCode**, **OpenBot**, **Cursor**, **Claude Code**, **Gemini CLI**, **Windsurf**, **Codex**, **OpenClaw**, **GitHub Copilot**) default to English and Left-to-Right (LTR) mental models. Left unguided on Persian or Arabic apps, they repeatedly ship the same broken patterns:

- Physical spacing utilities (`ml-*`, `mr-*`, `text-left`) that collapse in RTL layouts.
- Negative `letter-spacing` (`tracking-tight`) that physically fractures connected Persian/Arabic cursive glyphs.
- Broken BiDi numbers (`-12.4%` rendering as `12.4%-`) and unaligned currency tables.
- Generic "dark mode + neon purple glow" AI-slop aesthetics.

Inspired by [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) (adopting the machine-readable **YAML Frontmatter + Markdown Rationale** specification) and battle-tested in production Persian fintech & SaaS apps, **`awesome-rtl-design-md`** gives you:
1. **5 Hand-Crafted RTL-First Flagship Presets** ready to drop in.
2. **Universal LTR-to-RTL Adapter (`scripts/rtl-adapt.mjs`)** — convert **any** of the 69+ brand `DESIGN.md` files from `VoltAgent/awesome-design-md` into clean Persian/Arabic RTL in 5 seconds.
3. **Zero-Dependency RTL Linter (`scripts/rtl-lint.mjs`)** for CI and AI agent QA gates.
4. **3-in-1 Adaptive Experience Modes (`Guided` / `Pro` / `Executive`)** & **Anti-Amnesia Execution Playbook**.
5. **Live Interactive Showcase (`index.html`)** ready for GitHub Pages.

<div dir="rtl">

### خلاصه فارسی

**`awesome-rtl-design-md`** یک کیت کامل و مستقل از ایجنت برای طراحی و مهندسی رابط کاربری فارسی و راست‌به‌چپ (با زیرساخت آماده عربی) است. علاوه بر ۵ پریست دست‌ساز با هدر YAML استاندارد، ابزار **`scripts/rtl-adapt.mjs`** به شما اجازه می‌دهد **هر فایل `DESIGN.md` از مخزن `VoltAgent/awesome-design-md`** (مثل Linear، Stripe، Apple، Vercel، Notion و...) را در ۵ ثانیه به نسخه بومی فارسی/عربی تبدیل کنید، و با **`scripts/rtl-lint.mjs`** خروجی ایجنت را به‌طور خودکار تست کنید.

</div>

---

## 5-Second Quickstart / شروع سریع ۵ ثانیه‌ای

### Option A — Use a Hand-Crafted RTL Preset
1. Copy any preset from [`presets/`](./presets/) (e.g., `presets/fintech-institutional/DESIGN.md`) to your project root as `DESIGN.md`.
2. Copy [`core/`](./core/) and your agent adapter from [`agents/`](./agents/) (see compatibility table below).
3. Import [`templates/globals.rtl.css`](./templates/globals.rtl.css) or [`templates/tailwind.v4.theme.css`](./templates/tailwind.v4.theme.css).

### Option B — Convert ANY Foreign `DESIGN.md` (`VoltAgent/awesome-design-md`) to Persian/Arabic RTL
```bash
node scripts/rtl-adapt.mjs \
  https://raw.githubusercontent.com/VoltAgent/awesome-design-md/main/design-md/linear/DESIGN.md \
  --out ./DESIGN.md \
  --locale fa \
  --font-style ui
```
See the complete step-by-step guide in [`docs/RTL_ADAPT_GUIDE.md`](./docs/RTL_ADAPT_GUIDE.md).

### Final QA Gate (After Your Agent Writes UI Code)
```bash
node scripts/rtl-lint.mjs src
```

---

## Live Interactive Showcase (GitHub Pages Ready)

Open [`index.html`](./index.html) locally—or enable **GitHub Pages** (`Settings -> Pages -> Deploy from main / root`)—to switch live between all 5 presets, Light/Dark themes, 3-in-1 adaptive density modes (`Guided` / `Pro` / `Executive`), and Persian (`fa`) / Arabic (`ar`).

---

## Supported AI Agents & Drop-In Paths / سازگاری با ایجنت‌ها

| AI Agent / IDE | Source File(s) in This Repo | Copy Destination |
| :--- | :--- | :--- |
| **Hermes Agent** (Project) | `agents/.hermes.md` | `<project-root>/.hermes.md` |
| **Hermes Agent** (Global Skill) | `agents/hermes/skills/rtl-design-architect/` | `~/.hermes/skills/rtl-design-architect/` |
| **Google Antigravity** (Rules) | `agents/antigravity/.agent/rules/rtl-design-system.md` | `<workspace>/.agent/rules/rtl-design-system.md` |
| **Google Antigravity** (Skill) | `agents/antigravity/.agent/skills/rtl-design-architect/` | `<workspace>/.agent/skills/rtl-design-architect/` (or `~/.gemini/antigravity/skills/`) |
| **Universal (`AGENTS.md`)** *(OpenCode, OpenBot, Codex, OpenClaw, Aider, Zed, Hermes)* | `AGENTS.md` | `<project-root>/AGENTS.md` |
| **Claude Code** | `agents/CLAUDE.md` + `agents/SKILL.md` | `<project-root>/CLAUDE.md` |
| **Gemini CLI** | `agents/GEMINI.md` | `<project-root>/GEMINI.md` |
| **Cursor** | `agents/.cursorrules` | `<project-root>/.cursorrules` |
| **Windsurf** | `agents/.windsurfrules` | `<project-root>/.windsurfrules` |
| **GitHub Copilot** | `agents/copilot-instructions.md` | `<project-root>/.github/copilot-instructions.md` |

---

## Repository Architecture / معماری مخزن

```text
awesome-rtl-design-md/
├── index.html                                     # Live Interactive Showcase (GitHub Pages ready)
├── AGENTS.md                                      # Universal agent rules (OpenCode, OpenBot, Codex, OpenClaw, Hermes)
├── README.md                                      # Bilingual overview & quickstart
├── CONTRIBUTING.md                                # Bilingual PR guide & RTL quality gates
├── LICENSE                                        # MIT License
├── docs/
│   └── RTL_ADAPT_GUIDE.md                         # Step-by-step guide to adapting any VoltAgent/awesome-design-md preset
├── scripts/
│   ├── rtl-adapt.mjs                              # Universal LTR-to-RTL DESIGN.md converter (zero dependencies)
│   └── rtl-lint.mjs                               # Automated RTL & Persian/Arabic typography linter for CI/QA
├── core/                                          # Non-negotiable RTL, Typography, Anti-Cliché & Execution specs
│   ├── RTL_ARCHITECTURE.md                        # Logical CSS, icon mirroring, .num-ltr, fa/ar locale rules
│   ├── RTL_TYPOGRAPHY.md                          # Zero letter-spacing rule, line-height, tabular-nums, ZWNJ
│   ├── ANTI_CLICHE_RULES.md                       # Signature palettes, semantic color purity, anti-AI-slop
│   ├── ADAPTIVE_MODES.md                          # Battle-tested 3-in-1 Adaptive UX (Guided / Pro / Executive)
│   └── EXECUTION_PLAYBOOK.md                      # Anti-Amnesia sequential Stage-Gate protocol (Antigravity + Hermes)
├── fonts/                                         # License-safe Persian & Arabic font ecosystem
│   ├── FONT_REGISTRY.md                           # Open-source CDN fonts + commercial config-only recipes
│   └── FONT_PAIRINGS.md                           # Curated domain-specific font pairings (fa & ar)
├── presets/                                       # YAML-frontmatter + Markdown DESIGN.md blueprints (v1.2.0)
│   ├── fintech-institutional/                     # Linear x Mercury x Anthropic (3-in-1 Adaptive)
│   ├── saas-minimal/                              # Precision Engineering Dashboard (Linear-grade RTL)
│   ├── ecommerce-luxury/                          # High-craft Persian & Gulf Luxury Retail
│   ├── editorial-magazine/                        # Long-form Reading, Journalism & Blogs
│   └── ai-product/                                # Anti-cliché AI Chat & Agent Workspace
├── agents/                                        # Native drop-in adapters & skills for major AI agents
│   ├── .hermes.md
│   ├── hermes/skills/rtl-design-architect/SKILL.md
│   ├── antigravity/.agent/rules/rtl-design-system.md
│   ├── antigravity/.agent/skills/rtl-design-architect/SKILL.md
│   ├── CLAUDE.md
│   ├── GEMINI.md
│   ├── SKILL.md
│   ├── .cursorrules
│   ├── .windsurfrules
│   └── copilot-instructions.md
└── templates/                                     # Copy-paste CSS & Tailwind v4 base tokens
    ├── globals.rtl.css
    └── tailwind.v4.theme.css
```

---

## Presets Catalog (v1.2.0) / کاتالوگ پریست‌ها

| Preset | Domain / حوزه | Inspiration DNA | Default OSS Font (`fa` / `ar`) |
| :--- | :--- | :--- | :--- |
| [`fintech-institutional`](./presets/fintech-institutional/DESIGN.md) | Fintech, Quant & Banking | Linear + Mercury + Anthropic (3-in-1 Adaptive) | `Vazirmatn` / `IBM Plex Sans Arabic` |
| [`saas-minimal`](./presets/saas-minimal/DESIGN.md) | B2B SaaS & DevTools | Linear + Vercel + Raycast | `Estedad` + `Vazirmatn` / `IBM Plex Sans Arabic` |
| [`ecommerce-luxury`](./presets/ecommerce-luxury/DESIGN.md) | Luxury Retail & Fashion | Apple Store + Editorial Fashion | `Sahel` / `Readex Pro` |
| [`editorial-magazine`](./presets/editorial-magazine/DESIGN.md) | Media, Blogs & Publishing | Anthropic Editorial + Print Journalism | `Vazirmatn` / `Noto Sans Arabic` |
| [`ai-product`](./presets/ai-product/DESIGN.md) | AI Chat & Agent Workspaces | Claude + Perplexity + OpenAI | `Estedad` + `Vazirmatn` / `Cairo` + `IBM Plex Sans Arabic` |

---

## Language Scope / گستره زبانی

- **Current Release (`v1.2.0`):** Full, deep **Persian (`fa`)** design engineering support (Jalali dates, Toman/Rial formatting, ZWNJ typography rules, Iranian open-source & commercial font configs) + **Universal LTR-to-RTL Adapter** for all external `DESIGN.md` repos, built on an **RTL-First architecture** with structural **Arabic (`ar`)** readiness.
- **Next Releases:** Expanded Gulf/MENA Arabic presets (`ar-AE`, `ar-SA`), `corporate-trust` preset, native Persian/Arabic component specs (Jalali/Hijri datepickers, Iranian National ID & OTP forms, 4+1 pricing tables), and `npx awesome-rtl-design-md init` CLI.

---

## Font Licensing Policy / سیاست لایسنس فونت‌ها

- **Open-Source Fonts (Default, CDN-ready):** `Vazirmatn`, `Estedad`, `Sahel`, `Shabnam`, `Samim`, `Lalezar` (Persian) and `IBM Plex Sans Arabic`, `Cairo`, `Tajawal`, `Readex Pro`, `Noto Sans Arabic` (Arabic).
- **Commercial Fonts (Config-only — NO font binaries hosted):** `IRANSansX`, `Yekan Bakh`, `Peyda`, `Dana`, `Pelak`, `Kalameh`. Only `@font-face` templates and typographic scale mappings are provided.

---

## Custom Design Systems & Consulting / طراحی اختصاصی دیزاین‌سیستم

Need a bespoke Persian/Arabic RTL design system, UI/UX architecture overhaul, or AI-ready frontend foundation for your fintech, SaaS, or enterprise product?

- **Maintainer:** Ashkan Khorshidi
- **Telegram:** [@LoricRaci_Ai](https://t.me/LoricRaci_Ai)
- **Email:** [ashkloric@gmail.com](mailto:ashkloric@gmail.com)

---

## License

Released under the [MIT License](./LICENSE).
