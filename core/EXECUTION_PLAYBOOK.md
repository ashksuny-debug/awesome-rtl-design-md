# Core Specification: Agent Execution & QA Playbook (`EXECUTION_PLAYBOOK.md`)

> **Battle-tested Protocol:** Distilled from production multi-agent frontend workflows (Antigravity + Hermes Agent QA Gate) and hardened with verification-before-completion and live-site inspection practices. Prevents agent amnesia, guessed mockups, broken builds, and silent RTL regressions.

---

## 1. Anti-Amnesia & Token-Efficient Execution Rules

1. **Query First, Read Full Spec Second:** Run `node scripts/query-brands.mjs --brand <slug>` (or `--list`) to locate the exact target file without loading unrelated brands into context. Then read the **entire** target `DESIGN.md` plus `core/RTL_ARCHITECTURE.md`, `core/RTL_TYPOGRAPHY.md`, and `core/ANTI_CLICHE_RULES.md`.
2. **YAML Wins on Token Conflicts:** When a `DESIGN.md` preset defines a YAML frontmatter block, exact hex colors and typography values in YAML are authoritative; prose explains *where* and *why* to use them.
3. **Strict Sequential Stage Gates:** Build large UIs in discrete stages (Stage 1 -> Stage 2 -> Stage 3 -> Stage 4). Never begin Stage `N+1` until every verification check in Stage `N` passes with zero errors.
4. **Preserve Existing Backend & API Wiring:** Never delete working API clients, auth hooks, or route handlers when applying a new `DESIGN.md`. Wrap mock data behind typed adapters (`TODO: wire live API`) when scaffolding new views.

---

## 2. Standard 4-Stage Build Pipeline

### Stage 1 — Design Foundation, Tokens & RTL Typography
- Place `DESIGN.md` at repository root.
- Wire `globals.rtl.css` / `tailwind.v4.theme.css` tokens (Light, Dark, and optional `[data-mode]` variables).
- Verify `<html lang="fa" dir="rtl">` (or `lang="ar" dir="rtl"`) and open-source font loading (`Vazirmatn` / `IBM Plex Sans Arabic`).
- **Gate:** `tsc --noEmit` passes + `node scripts/rtl-lint.mjs src` returns 0 violations.

### Stage 2 — Public Surfaces (Navbar, Interactive Hero, Bento Grid)
- Build product-first interactive hero (live widget/preview, zero empty stock fluff) and hairline-bordered Bento grid.
- **Gate:** Responsive check at `390px` (mobile) and `1280px` (desktop) in RTL; zero horizontal overflow.

### Stage 3 — Conversion & Trust Surfaces (Pricing, Modals, FAQ, Footer)
- Use the `4+1` pricing grid rule for 5-tier SaaS models; bind `Escape` key and backdrop click on modals/drawers.
- **Gate:** All LTR inputs (`email`, `tel`, `url`, OTP) verified `dir="ltr"` inside RTL labels.

### Stage 4 — Workbench / Dashboard & Final QA Gate
- Build collapsible `inline-start` sidebar, sortable data tables with `tabular-nums`, and `inline-end` detail drawers (`border-s`).
- **Final QA Gate:**
  - `node scripts/rtl-lint.mjs <target>` -> **0 errors**
  - `node --check` on inline/standalone JS + `npx tsc --noEmit` -> **0 errors**
  - Production build (`npm run build` / `next build`) -> **PASS**
  - Live RTL visual check -> signed numbers isolated in `.num-ltr`, directional icons flipped, charts unflipped, zero tofu glyphs.

---

## 3. Zero-Guessing Brand Faithfulness & Visual QA Protocol

When adapting an external brand into `brands/<slug>/preview.html` or a production RTL app, **never guess the site layout**:

1. **Extract Live Structure First:** Fetch clean page structure from the live brand URL (e.g., `npx defuddle https://x.ai` or live web browsing) so navigation links, hero messaging, product grids, metrics, and footer columns mirror reality 1-to-1.
2. **Respect Brand Restraint Literally:** If `DESIGN.md` mandates `weight: 400` only, zero shadows, or pill-only buttons (like `x.ai`), enforce those constraints strictly rather than injecting generic gradients or card drop shadows.
3. **Real-Browser Side-by-Side Comparison:** For local coding agents (Claude Code, Cursor, Codex, Antigravity), pair with a real-Chrome harness (such as `browser-use/browser-harness` or Playwright) to compare the live brand site against the RTL preview at `390px` and `1280px` before marking the brand complete.
4. **Verification Before Completion:** Never report a preview or UI edit as "done" until `node scripts/rtl-lint.mjs` and JS/TS syntax checks have actually been executed and passed on the final saved file.
