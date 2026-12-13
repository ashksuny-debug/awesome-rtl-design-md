# Universal RTL Adapter Guide (`docs/RTL_ADAPT_GUIDE.md`)

Use `scripts/rtl-adapt.mjs` to convert **any** English/LTR `DESIGN.md`—including all 69+ brand design systems in [`VoltAgent/awesome-design-md`](https://github.com/VoltAgent/awesome-design-md)—into a production-ready **Persian (`fa`) or Arabic (`ar`) RTL-First** `DESIGN.md` in 5 seconds.

<div dir="rtl">

### راهنمای فارسی — تبدیل هر سیستم دیزاین خارجی به نسخه فارسی و RTL

به‌جای کپی کردن دستی و ناقص ده‌ها فایل انگلیسی، با اسکریپت `scripts/rtl-adapt.mjs` می‌توانید **هر فایل `DESIGN.md` از مخزن `VoltAgent/awesome-design-md`** (مثل سبک‌های Linear، Stripe، Apple، Vercel، Notion، Claude و...) را در ۵ ثانیه به نسخه استاندارد فارسی/عربی و راست‌به‌چپ تبدیل کنید.

</div>

---

## What `rtl-adapt.mjs` Automates

1. **RTL YAML Frontmatter:** Injects `direction: rtl`, `locales: ["fa-IR", "ar-AE"]`, and `rtl_adapter` metadata.
2. **Cursive Script Protection:** Resets every non-zero `letter-spacing` / `letterSpacing` to `0` and neutralizes `tracking-tight` / `tracking-wide` so connected Persian/Arabic letters never break.
3. **Arabic-Script Vertical Rhythm:** Upgrades tight Latin `line-height` values (`< 1.35` -> `1.4` for headings, `1.35–1.55` -> `1.75` for body copy).
4. **License-Safe Font Mapping:** Replaces Latin sans/serif stacks with Open-Source Persian (`Vazirmatn`, `Estedad`, `Sahel`) or Arabic (`IBM Plex Sans Arabic`, `Readex Pro`, `Cairo`) stacks while preserving monospace fonts for code.
5. **Logical CSS Conversion:** Rewrites physical Tailwind/CSS utilities (`ml-*`, `mr-*`, `pl-*`, `pr-*`, `text-left`, `text-right`, `border-l`, `border-r`) to logical equivalents (`ms-*`, `me-*`, `ps-*`, `pe-*`, `text-start`, `text-end`, `border-s`, `border-e`).
6. **BiDi & QA Appendix:** Appends the non-negotiable `.num-ltr`, `tabular-nums`, icon-mirroring, and commercial `@font-face` hook rules.

---

## Step-by-Step Usage / مراحل استفاده

### Step 1 — Convert Directly from a GitHub Raw URL (or Local File)

```bash
# Convert directly from VoltAgent/awesome-design-md (Persian default)
node scripts/rtl-adapt.mjs \
  https://raw.githubusercontent.com/VoltAgent/awesome-design-md/main/design-md/linear/DESIGN.md \
  --out ./DESIGN.md \
  --locale fa \
  --font-style ui

# Convert a local DESIGN.md for an Arabic luxury storefront
node scripts/rtl-adapt.mjs ./apple-DESIGN.md \
  --out ./DESIGN.md \
  --locale ar \
  --font-style luxury
```

Available `--font-style` profiles:
- `ui` *(default)*: `Estedad` + `Vazirmatn` (`fa`) / `IBM Plex Sans Arabic` (`ar`)
- `editorial`: `Estedad` / `Lalezar` + `Vazirmatn` (`fa`) / `Cairo` + `Noto Sans Arabic` (`ar`)
- `luxury`: `Sahel` + `Vazirmatn` (`fa`) / `Readex Pro` (`ar`)

### Step 2 — Drop In Your Agent Adapter & Base CSS

Copy your agent's adapter from `agents/` (e.g., `.hermes.md`, `.agent/rules/rtl-design-system.md`, `AGENTS.md`, `.cursorrules`, `CLAUDE.md`) and import `templates/globals.rtl.css` or `templates/tailwind.v4.theme.css`.

### Step 3 — Run the Automated RTL QA Gate

After your AI coding agent builds the UI, verify zero RTL or typography regressions:

```bash
node scripts/rtl-lint.mjs src
```

---

## Using Inside AI Agents (Hermes Agent, Antigravity, Claude Code, Cursor)

Simply prompt your agent:

> *"Run `node scripts/rtl-adapt.mjs <URL_OR_PATH> --out DESIGN.md --locale fa`, read the generated `DESIGN.md` and `core/`, build the UI, and verify it passes `node scripts/rtl-lint.mjs src` with 0 errors."*
