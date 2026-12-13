---
name: rtl-design-architect
description: RTL-First Persian (fa) & Arabic (ar) Design System Architect for Google Antigravity IDE. Synthesizes anti-cliché DESIGN.md specs, logical CSS/Tailwind v4 tokens, and verified RTL UI components.
allow_implicit_invocation: true
default_prompt: Architect an RTL-First Persian design system and UI following DESIGN.md and core RTL/typography rules.
---

# RTL Design System Architect (Antigravity Skill)

> **Installation:**
> - **Workspace Scope:** Copy `rtl-design-architect/` to `<workspace-root>/.agent/skills/rtl-design-architect/`
> - **Global Scope:** Copy `rtl-design-architect/` to `~/.gemini/antigravity/skills/rtl-design-architect/`

## 5-Stage Execution Protocol
1. **Project DNA Diagnosis:** Define domain, target user fluency, density, 3 "We Are" traits, 3 "We Are Not" anti-patterns, and locale scope (`fa-IR` primary + `ar` structural readiness).
2. **Multi-Reference Synthesis:** Combine layout discipline, trust hierarchy, and surface tactility from 2–3 complementary archetypes without cloning any brand.
3. **Anti-Cliché Visual Identity:** Reject pitch-black + neon-purple defaults and heavy glassmorphism. Build stepped neutral surfaces, WCAG AA+ ink (`>= 4.5:1`), 1 signature brand accent, and pure semantic status colors.
4. **Automated RTL & Typography Discipline:**
   - `<html lang="fa" dir="rtl">` (or `lang="ar" dir="rtl"`).
   - 100% logical CSS/Tailwind (`ms-*`, `me-*`, `ps-*`, `pe-*`, `start-*`, `end-*`, `text-start`, `text-end`, `border-s`, `border-e`).
   - `letter-spacing: 0` on all Persian/Arabic text (`tracking-tight` banned).
   - Line-height: `1.35–1.45` headings, `1.75` UI body, `1.9` editorial.
   - `.num-ltr` + `tabular-nums` on every signed number, delta, phone, and IBAN; `dir="ltr"` on `<code>`, `<pre>`, and technical inputs.
   - Flip only directional arrows/chevrons (`.rtl-flip`); never flip charts, checkmarks, clocks, or media controls.
   - Default to OSS fonts (`Vazirmatn`, `Estedad`, `Sahel` / `IBM Plex Sans Arabic`, `Readex Pro`); config-only hooks for licensed commercial fonts.
   - Authentic Persian copy with proper `ی`/`ک` and ZWNJ (`می‌شود`, `سیستم‌ها`).
5. **Verification Gate:** Deliver `DESIGN.md` -> CSS/Tailwind tokens -> UI components, then verify zero physical classes, zero broken tracking, clean BiDi rendering, and passing TypeScript/build checks across mobile (`375px`) and desktop (`1440px`).
