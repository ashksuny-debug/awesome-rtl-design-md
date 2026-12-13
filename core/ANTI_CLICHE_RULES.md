# Core Specification: Anti-Cliché Design Rules (`ANTI_CLICHE_RULES.md`)

> **Status:** Mandatory visual craft guardrail. AI models default to repetitive, generic templates ("AI Slop"). These rules force every generated Persian/RTL interface to look intentionally art-directed by a senior Design Engineer.

---

## 1. Banned AI Clichés (Immediate Rejection)

Never generate the following default patterns unless the user explicitly asks for them:

1. **The "Neon Purple on Pitch Black" Default:** `#000000` or `#09090b` backgrounds paired with `#8b5cf6` / `#a855f7` purple glow blobs, radial mesh blurs, and cyan-to-purple gradient text.
2. **Gratuitous Glassmorphism:** Frosted `backdrop-blur-xl` cards stacked over busy gradients with unreadable low-contrast Persian text.
3. **Boring 3-Column Feature Icon Grids Everywhere:** Generic circular icon badges inside identical bordered boxes with vague marketing copy ("سریع و ایمن"، "پشتیبانی ۲۴ ساعته"، "هوشمند").
4. **Pure Black (`#000000`) & Pure White (`#FFFFFF`) Harshness:** Use tinted neutrals (warm stone, deep carbon, alabaster, slate ink) so surfaces feel tactile and crafted.
5. **Rainbow Badge Soup:** Assigning arbitrary bright colors to decorative tags when those colors carry semantic meaning.

---

## 2. Signature Palette Discipline (The 60 / 30 / 10 Rule)

Every design system must have an unmistakable visual signature built from restrained, purposeful layers:

- **60% Neutral Canvas & Surfaces:** 3–4 stepped neutral tones (Canvas -> Elevated Surface -> Recessed Well -> Hairline Border) with subtle warm or cool undertone (e.g., Warm Stone `#F7F6F3` or Deep Carbon `#111315`).
- **30% Typographic Ink Hierarchy:** High-contrast primary ink (`>= 7:1` where possible, strictly `>= 4.5:1` WCAG AA), muted secondary ink (`>= 4.5:1`), and quiet tertiary metadata ink.
- **10% Single Signature Brand Accent:** One confident primary hue (e.g., Institutional Cobalt, Deep Emerald, Terracotta, Espresso Gold) used **only** for primary actions, active navigation states, and key focus rings.

---

## 3. Semantic Color Purity

Semantic status colors must stay **strictly reserved for data and system state**—never use them for decorative illustrations or brand marketing sections:

- **Positive / Success / Profit:** Emerald / Forest Green
- **Negative / Danger / Loss:** Crimson / Rose Red
- **Warning / Pending:** Amber / Ochre
- **Info / Neutral Signal:** Slate / Steel Blue

---

## 4. First-Second Interactive Substance (No Empty Marketing Fluff)

- **Show the product above the fold:** Prefer an interactive Hero, live data preview, structured Bento Grid, or working micro-widget over a giant stock illustration and two generic CTA buttons.
- **Real, Domain-Authentic Persian/Arabic Copy:** Never use `لورم ایپسوم` or robotic English-translated copy. Write concise, natural Persian (e.g., `گزارش جریان نقدی سه‌ماهه` instead of `داشبورد شگفت‌انگیز هوش مصنوعی شما`).

---

## 5. Structural Restraint & Tactile Polish

- **Borders over heavy drop shadows:** Use crisp `1px` hairline borders (`rgba(0,0,0,0.08)` in light mode, `rgba(255,255,255,0.08)` in dark mode) paired with subtle elevation rather than muddy `shadow-2xl` blurs.
- **Consistent Radius Scale:** Pick one geometric personality per product (e.g., `4px–8px` sharp institutional vs. `12px–16px` modern SaaS vs. `0px–4px` editorial luxury) and keep nested radii mathematically concentric (`outerRadius = innerRadius + padding`).
- **Density Matched to Persona:** Fintech & SaaS workbenches should be information-dense and scannable; luxury e-commerce and editorial publications should breathe with generous whitespace.
