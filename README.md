# awesome-rtl-design-md

> **The Open-Source, Agent-Agnostic Design System Registry (`DESIGN.md`) Built RTL-First for Persian (`fa`) & Arabic (`ar`) Web Products.**
>
> **مخزن متن‌باز، استاندارد و مستقل از ایجنت (`DESIGN.md`) ویژه وب‌سایت‌ها و محصولات دیجیتال فارسی و راست‌به‌چپ (با زیرساخت آماده عربی).**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![RTL-First](https://img.shields.io/badge/Direction-RTL--First-0f766e.svg)](#repository-architecture--معماری-مخزن)
[![Locales](https://img.shields.io/badge/Locales-fa%20%7C%20ar--ready-1d4ed8.svg)](#language-scope--گستره-زبانی)

---

## Why `awesome-rtl-design-md`? / چرا این پروژه؟

AI coding agents (**Hermes Agent**, **Antigravity**, **OpenCode**, **OpenBot**, **Cursor**, **Claude Code**, **Gemini CLI**, **Windsurf**, **Codex**, **OpenClaw**, **GitHub Copilot**) default to English and Left-to-Right (LTR) mental models. Left unguided on Persian or Arabic apps, they repeatedly ship the same broken patterns:

- Physical spacing utilities (`ml-*`, `mr-*`, `text-left`) that collapse in RTL layouts.
- Negative `letter-spacing` (`tracking-tight`) that physically fractures connected Persian/Arabic cursive glyphs.
- Broken BiDi numbers (`-12.4%` rendering as `12.4%-`) and unaligned currency tables.
- Generic "dark mode + neon purple glow" AI-slop aesthetics.

Inspired by [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md), **`awesome-rtl-design-md`** is not a raw translation of LTR templates—it is an **RTL-First design engineering engine** built around strict logical CSS, cursive-script typography, license-clean Persian & Arabic font registries, and anti-cliché visual presets.

<div dir="rtl">

### خلاصه فارسی

مدل‌های هوش مصنوعی به‌طور پیش‌فرض انگلیسی و چپ‌به‌راست (LTR) فکر می‌کنند و هنگام ساخت رابط کاربری فارسی بارها دچار خطاهای تکراری می‌شوند: استفاده از کلاس‌های فیزیکی (`ml-`، `mr-`)، شکستن حروف متصل فارسی با `tracking-tight`، به‌هم‌ریختگی علامت منفی/مثبت در اعداد و ظاهر کلیشه‌ای «تم تیره + بنفش نئونی».

**`awesome-rtl-design-md`** یک مرجع استاندارد و **Agent-Agnostic** است که با معماری **RTL-First** (فارسی کامل در نسخه اول + زیرساخت آماده عربی) به هر ایجنت کدنویسی یاد می‌دهد دیزاین‌سیستم‌ها، UI و تجربه کاربری (UX) بومی، دقیق و غیرکلیشه‌ای تولید کند.

</div>

---

## 5-Second Quickstart / شروع سریع ۵ ثانیه‌ای

1. **Pick a preset** from [`presets/`](./presets/) (e.g., `presets/fintech-institutional/DESIGN.md`) and copy it to your project root as `DESIGN.md`.
2. **Copy the core RTL rules** from [`core/`](./core/) into your repo (e.g., `docs/design-system/`).
3. **Install your agent adapter** from the table below.
4. **Import the base CSS tokens** from [`templates/globals.rtl.css`](./templates/globals.rtl.css) or [`templates/tailwind.v4.theme.css`](./templates/tailwind.v4.theme.css).
5. **Prompt your agent:**
   > *"Build the dashboard following `DESIGN.md` and the non-negotiable RTL/typography rules in `core/`."*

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
├── AGENTS.md                                      # Universal agent rules (OpenCode, OpenBot, Codex, OpenClaw, Hermes, Aider)
├── README.md                                      # Bilingual overview & 5-second quickstart
├── CONTRIBUTING.md                                # Bilingual PR guide & RTL quality gates
├── LICENSE                                        # MIT License
├── core/                                          # Non-negotiable RTL, BiDi, Typography & Anti-Cliché rules
│   ├── RTL_ARCHITECTURE.md                        # Logical CSS, icon mirroring, .num-ltr, fa/ar locale rules
│   ├── RTL_TYPOGRAPHY.md                          # Zero letter-spacing rule, line-height, tabular-nums, ZWNJ
│   └── ANTI_CLICHE_RULES.md                       # Signature palettes, semantic color purity, anti-AI-slop
├── fonts/                                         # License-safe Persian & Arabic font ecosystem
│   ├── FONT_REGISTRY.md                           # Open-source CDN fonts + commercial config-only recipes
│   └── FONT_PAIRINGS.md                           # Curated domain-specific font pairings (fa & ar)
├── presets/                                       # Production-ready DESIGN.md blueprints (v1.0.0)
│   ├── fintech-institutional/                     # Warm Stone + Deep Carbon + Cobalt Blue
│   ├── saas-minimal/                              # Precision Engineering Dashboard (Linear-grade RTL)
│   ├── ecommerce-luxury/                          # High-craft Persian & Gulf Luxury Retail
│   ├── editorial-magazine/                        # Long-form Reading, Journalism & Blogs
│   └── ai-product/                                # Anti-cliché AI Chat & Agent Workspace
├── agents/                                        # Native drop-in adapters & skills for major AI agents
│   ├── .hermes.md                                 # Hermes Agent highest-priority project context
│   ├── hermes/skills/rtl-design-architect/SKILL.md
│   ├── antigravity/.agent/rules/rtl-design-system.md
│   ├── antigravity/.agent/skills/rtl-design-architect/SKILL.md
│   ├── CLAUDE.md                                  # Claude Code
│   ├── GEMINI.md                                  # Gemini CLI
│   ├── SKILL.md                                   # Portable design-system-architect skill
│   ├── .cursorrules                               # Cursor IDE
│   ├── .windsurfrules                             # Windsurf IDE
│   └── copilot-instructions.md                    # GitHub Copilot
└── templates/                                     # Copy-paste CSS & Tailwind v4 base tokens
    ├── globals.rtl.css
    └── tailwind.v4.theme.css
```

---

## Presets Catalog (v1.0.0) / کاتالوگ پریست‌ها

| Preset | Domain / حوزه | Visual Signature / هویت بصری | Default OSS Font (`fa` / `ar`) |
| :--- | :--- | :--- | :--- |
| [`fintech-institutional`](./presets/fintech-institutional/DESIGN.md) | Fintech, Banking & Quant | Warm Stone + Deep Carbon + Cobalt Blue | `Vazirmatn` / `IBM Plex Sans Arabic` |
| [`saas-minimal`](./presets/saas-minimal/DESIGN.md) | B2B SaaS & DevTools | Crisp Slate + High-density Data Tables + Indigo | `Estedad` + `Vazirmatn` / `IBM Plex Sans Arabic` |
| [`ecommerce-luxury`](./presets/ecommerce-luxury/DESIGN.md) | Luxury Retail & Fashion | Alabaster Ivory + Espresso Ink + Muted Gold | `Sahel` / `Readex Pro` |
| [`editorial-magazine`](./presets/editorial-magazine/DESIGN.md) | Media, Blogs & Publishing | Warm Paper + Ink Black + Terracotta Accent | `Vazirmatn` / `Noto Sans Arabic` |
| [`ai-product`](./presets/ai-product/DESIGN.md) | AI Chat & Agent Workspaces | Warm Graphite / Chalk + BiDi Code Blocks | `Estedad` + `Vazirmatn` / `Cairo` + `IBM Plex Sans Arabic` |

---

## Language Scope / گستره زبانی

- **Phase 1 (Current Release — `v1.0.0`):** Full, deep **Persian (`fa`)** design engineering support (Jalali dates, Toman/Rial formatting, ZWNJ typography rules, Iranian open-source & commercial font configs) built on an **RTL-First architecture** with structural **Arabic (`ar`)** readiness (Arabic OSS font registry, `lang="ar"` typographic overrides, AED/SAR currency & numeral guidance).
- **Phase 2+:** Expanded Gulf/MENA Arabic presets (`ar-AE`, `ar-SA`), native RTL component patterns (Jalali/Hijri datepickers, national ID/OTP forms, pricing tables), and community contributions.

---

## Font Licensing Policy / سیاست لایسنس فونت‌ها

To keep this repository 100% copyright-compliant:

- **Open-Source Fonts (Default, CDN-ready):** `Vazirmatn`, `Estedad`, `Sahel`, `Shabnam`, `Samim`, `Lalezar` (Persian) and `IBM Plex Sans Arabic`, `Cairo`, `Tajawal`, `Readex Pro`, `Noto Sans Arabic` (Arabic).
- **Commercial Fonts (Config-only — NO font binaries hosted):** `IRANSansX`, `Yekan Bakh`, `Peyda`, `Dana`, `Pelak`, `Kalameh`. We only provide clean `@font-face` templates and typographic scale mappings so licensed owners can plug in their purchased `.woff2` files in 10 seconds.

---

## Roadmap / نقشه راه

- [x] **Phase 1 (v1.0.0):** Repository architecture, bilingual README, `core/` RTL/Typography/Anti-Cliché specs, `fonts/` registry & pairings, adapters & skills for Hermes Agent, Antigravity, OpenCode, OpenBot, Claude Code, Gemini CLI, Universal `AGENTS.md`, Cursor, Windsurf & Copilot, CSS/Tailwind v4 templates, and 5 flagship `DESIGN.md` presets.
- [ ] **Phase 2 (Community & Patterns):** `corporate-trust` preset, native Persian/Arabic component specs (Jalali calendar, Toman/Rial & AED/SAR pricing tables, Iranian National ID & mobile OTP forms), and GitHub Issue Templates for preset requests.
- [ ] **Phase 3 (Live Showcase & CLI):** Interactive RTL live playground (switch presets, fonts, and `fa`/`ar` live) + `npx awesome-rtl-design-md init` CLI.

---

## Contributing / مشارکت

Contributions from Persian and Arabic design engineers, frontend developers, and typographers are warmly welcome. Read [`CONTRIBUTING.md`](./CONTRIBUTING.md) before opening a pull request.

---

## Custom Design Systems & Consulting / طراحی اختصاصی دیزاین‌سیستم

Need a bespoke Persian/Arabic RTL design system, UI/UX architecture overhaul, or AI-ready frontend foundation for your fintech, SaaS, or enterprise product?

- **Maintainer:** Ashkan Khorshidi
- **Telegram:** [@LoricRaci_Ai](https://t.me/LoricRaci_Ai)
- **Email:** [ashkloric@gmail.com](mailto:ashkloric@gmail.com)

---

## License

Released under the [MIT License](./LICENSE).
