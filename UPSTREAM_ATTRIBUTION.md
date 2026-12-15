# Upstream Attribution & Licensing

`awesome-rtl-design-md` is licensed under the **MIT License** and builds upon two open-source MIT upstream projects, adapting them specifically for **Persian (`fa-IR`) and Arabic (`ar`) RTL-First Design Systems**:

## 1. VoltAgent/awesome-design-md (MIT)
- **Repository:** https://github.com/VoltAgent/awesome-design-md
- **What is adapted:** Real brand `DESIGN.md` specifications under `brands/` (color tokens, typography ladders, component specs, elevation, and layout rules), transformed with Persian/Arabic RTL typography (`Vazirmatn`, `IBM Plex Sans Arabic`, `letter-spacing: 0`), BiDi numeric isolation (`.num-ltr`), and logical CSS rules via `scripts/sync-brands.mjs` and `scripts/rtl-adapt.mjs`.

## 2. nextlevelbuilder/ui-ux-pro-max-skill (MIT)
- **Repository:** https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- **What is adapted:** Structured design intelligence tables (`89` UI styles, `194` semantic product color palettes, `194` domain reasoning rules, and `25` chart selection guidelines) compiled into `data/design-intelligence.json`, paired with our native Persian/Arabic RTL typography pairings, RTL chart non-flipping guardrails, and exposed via the zero-dependency CLI (`scripts/query-brands.mjs --design / --style / --chart`), plus the multi-platform `skill.json` and `.agents/skills/` discovery convention.

## 3. Architectural Workflow Inspiration (MIT)
- **`obra/superpowers`** (MIT) — Verification-before-completion discipline reflected in `core/EXECUTION_PLAYBOOK.md`.
- **`kepano/defuddle`** (MIT) & **`browser-use/browser-harness`** (MIT) — Documented in `docs/RECOMMENDED_AGENT_SKILLS.md` for live-site extraction and real-browser visual QA without guessing.
