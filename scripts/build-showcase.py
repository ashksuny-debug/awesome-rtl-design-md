#!/usr/bin/env python3
"""
Builds the unified v2.0.0 Showcase (index.html + Canvas output) bundling all 15 bespoke
brands/<slug>/preview.html pages inside a full-viewport iframe viewer so every brand
opens with 100% faithful CSS/layout/interactivity and zero header clutter.
"""
import json, os, base64

catalog_raw = json.load(open("brands/catalog.json", encoding="utf-8"))
brands = catalog_raw if isinstance(catalog_raw, list) else catalog_raw.get("brands", [])

# Load all 15 bespoke preview.html files as base64-encoded UTF-8 strings (zero escaping bugs!)
preview_map = {}
for b in brands:
    slug = b["slug"]
    p = os.path.join("brands", slug, "preview.html")
    if os.path.exists(p):
        raw_bytes = open(p, "rb").read()
        preview_map[slug] = base64.b64encode(raw_bytes).decode("ascii")

brands_json = json.dumps(brands, ensure_ascii=False)
previews_json = json.dumps(preview_map, ensure_ascii=False)

html = f"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>awesome-rtl-design-md v2.0 — ۱۶ سیستم دیزاین شاخص جهانی (RTL)</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Geist+Mono:wght@400;500&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=Vazirmatn:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <style>
    :root {{
      --bg: #fafafa;
      --surface: #ffffff;
      --ink: #111111;
      --sec: #4b5563;
      --mute: #6b7280;
      --line: #e5e7eb;
      --accent: #111111;
    }}
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html {{
      background: var(--bg);
      color: var(--ink);
      font-family: "Vazirmatn", "IBM Plex Sans Arabic", system-ui, sans-serif;
      letter-spacing: 0;
      -webkit-font-smoothing: antialiased;
    }}
    html[lang="ar"] {{ font-family: "IBM Plex Sans Arabic", "Vazirmatn", system-ui, sans-serif; }}
    h1, h2, h3, p, a, button, input, span {{ letter-spacing: 0; }}
    button {{ font-family: inherit; cursor: pointer; background: transparent; color: inherit; border: none; }}
    a {{ color: inherit; text-decoration: none; }}
    .num-ltr {{ direction: ltr; unicode-bidi: isolate; display: inline-block; font-variant-numeric: tabular-nums; }}
    .mono {{ font-family: "Geist Mono", ui-monospace, SFMono-Regular, Menlo, monospace; direction: ltr; unicode-bidi: isolate; display: inline-block; }}
    .container {{ width: 100%; max-width: 1200px; margin-inline: auto; padding-inline: 24px; }}

    .top-bar {{
      position: sticky;
      inset-block-start: 0;
      z-index: 30;
      background: rgba(250, 250, 250, 0.92);
      backdrop-filter: blur(10px);
      border-block-end: 1px solid var(--line);
    }}
    .top-in {{ display: flex; align-items: center; justify-content: space-between; min-height: 58px; gap: 12px; }}
    .pill {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      border-radius: 9999px;
      border: 1px solid var(--line);
      background: var(--surface);
      padding-block: 6px;
      padding-inline: 14px;
      font-size: 13px;
      color: var(--sec);
      transition: all 140ms ease;
    }}
    .pill:hover, .pill.active {{ background: var(--ink); color: #ffffff; border-color: var(--ink); }}

    .hero {{ padding-block: 44px 28px; }}
    .hero h1 {{ font-size: clamp(28px, 4.4vw, 46px); line-height: 1.28; font-weight: 700; margin-block-end: 12px; }}
    .hero p {{ font-size: 16px; line-height: 1.75; color: var(--sec); max-width: 720px; margin-block-end: 22px; }}

    .stats-strip {{ display: flex; flex-wrap: wrap; gap: 10px; margin-block-end: 24px; }}
    .stat-chip {{ background: var(--surface); border: 1px solid var(--line); border-radius: 8px; padding-block: 7px; padding-inline: 12px; font-size: 13px; color: var(--sec); }}

    .controls {{ display: flex; flex-wrap: wrap; gap: 12px; align-items: center; justify-content: space-between; margin-block-end: 24px; }}
    .search-input {{
      flex: 1 1 260px;
      max-width: 420px;
      background: var(--surface);
      border: 1px solid var(--line);
      border-radius: 10px;
      padding-block: 11px;
      padding-inline: 16px;
      font-family: inherit;
      font-size: 14px;
      color: var(--ink);
      outline: none;
    }}
    .search-input:focus {{ border-color: var(--ink); }}
    .filters {{ display: flex; flex-wrap: wrap; gap: 8px; }}

    .brand-grid {{
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 18px;
      padding-block-end: 64px;
    }}
    .brand-card {{
      background: var(--surface);
      border: 1px solid var(--line);
      border-radius: 14px;
      overflow: hidden;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      cursor: pointer;
      transition: transform 140ms ease, border-color 140ms ease;
    }}
    .brand-card:hover {{ transform: translateY(-2px); border-color: #9ca3af; }}
    .mini-stage {{
      height: 128px;
      padding: 16px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      border-block-end: 1px solid var(--line);
    }}
    .mini-top {{ display: flex; align-items: center; justify-content: space-between; }}
    .mini-btn {{ font-size: 11px; padding-block: 4px; padding-inline: 11px; display: inline-block; }}
    .card-info {{ padding: 16px 18px; display: flex; flex-direction: column; gap: 8px; }}
    .card-head {{ display: flex; align-items: center; justify-content: space-between; gap: 8px; }}
    .swatches {{ display: flex; gap: 5px; align-items: center; }}
    .sw {{ width: 13px; height: 13px; border-radius: 9999px; border: 1px solid rgba(0, 0, 0, 0.14); }}

    /* Full-Viewport Faithful Brand Viewer Overlay */
    .viewer-overlay {{
      position: fixed;
      inset: 0;
      z-index: 100;
      background: #000000;
      display: none;
    }}
    .viewer-overlay.is-open {{ display: block; }}
    .viewer-frame {{ width: 100%; height: 100%; border: none; display: block; background: #ffffff; }}
    .viewer-fab {{
      position: fixed;
      inset-block-end: 18px;
      inset-inline-start: 18px;
      z-index: 110;
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding-block: 10px;
      padding-inline: 16px;
      border-radius: 9999px;
      background: rgba(17, 17, 17, 0.9);
      color: #ffffff;
      border: 1px solid rgba(255, 255, 255, 0.25);
      backdrop-filter: blur(8px);
      font-size: 13px;
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
    }}
    .viewer-fab:hover {{ background: #000000; }}

    @media (max-width: 960px) {{ .brand-grid {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }} }}
    @media (max-width: 640px) {{
      .container {{ padding-inline: 16px; }}
      .brand-grid {{ grid-template-columns: 1fr; }}
      .pill {{ min-height: 40px; }}
    }}
  </style>
</head>
<body>
  <header class="top-bar">
    <div class="container top-in">
      <div style="display:flex;align-items:center;gap:10px;">
        <span class="mono" style="font-size:14px;font-weight:600;">awesome-rtl-design-md</span>
        <span class="mono" style="font-size:11px;padding-block:2px;padding-inline:8px;border-radius:9999px;background:#111;color:#fff;">v2.0</span>
      </div>
      <div style="display:flex;align-items:center;gap:8px;">
        <button type="button" id="langToggle" class="pill">العربية</button>
        <a href="https://github.com/ashksuny-debug/awesome-rtl-design-md" target="_blank" rel="noopener" class="pill">GitHub</a>
      </div>
    </div>
  </header>

  <main class="container">
    <section class="hero">
      <h1 data-i18n="hero_h1">۱۶ سیستم دیزاین شاخص جهانی — بازسازی‌شده با دقت ۱ به ۱ برای فارسی و عربی</h1>
      <p data-i18n="hero_p">هر کارت به صفحه اختصاصی، تعاملی و وفادار همان برند با توکن‌های واقعی DESIGN.md، تایپوگرافی استاندارد Vazirmatn / IBM Plex Sans Arabic و صفر خطای rtl-lint باز می‌شود.</p>
      <div class="stats-strip">
        <span class="stat-chip"><strong class="num-ltr">16</strong> <span data-i18n="st1">برند شاخص اختصاصی</span></span>
        <span class="stat-chip"><strong class="num-ltr">89</strong> <span data-i18n="st2">سبک UI</span></span>
        <span class="stat-chip"><strong class="num-ltr">194</strong> <span data-i18n="st3">پالت و قانون استدلال</span></span>
        <span class="stat-chip"><strong class="num-ltr">25</strong> <span data-i18n="st4">قانون نمودار RTL</span></span>
      </div>
    </section>

    <section class="controls">
      <input type="search" id="searchBox" class="search-input" placeholder="جستجوی برند (مثلاً x.ai، Stripe، Apple، Linear، Spotify)..." />
      <div class="filters">
        <button type="button" class="pill active" data-filter="all" data-i18n="f_all">همه ۱۶ برند</button>
        <button type="button" class="pill" data-filter="dark" data-i18n="f_dark">تیره</button>
        <button type="button" class="pill" data-filter="light" data-i18n="f_light">روشن</button>
        <button type="button" class="pill" data-filter="ai" data-i18n="f_ai">هوش مصنوعی</button>
        <button type="button" class="pill" data-filter="dev" data-i18n="f_dev">توسعه‌دهندگان</button>
      </div>
    </section>

    <section class="brand-grid" id="brandGrid"></section>
  </main>

  <div class="viewer-overlay" id="viewerOverlay" role="dialog" aria-modal="true" aria-label="پیش‌نمایش وفادار برند">
    <iframe class="viewer-frame" id="viewerFrame" title="پیش‌نمایش برند"></iframe>
    <button type="button" class="viewer-fab" id="closeViewer">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>
      <span data-i18n="back_btn">بازگشت به ۱۶ برند</span>
    </button>
  </div>

  <script>
    (function () {{
      var BRANDS = {brands_json};
      var PREVIEWS = {previews_json};
      var lang = "fa";
      var activeFilter = "all";
      var query = "";

      var I18N = {{
        fa: {{
          toggle: "العربية",
          hero_h1: "۱۶ سیستم دیزاین شاخص جهانی — بازسازی‌شده با دقت ۱ به ۱ برای فارسی و عربی",
          hero_p: "هر کارت به صفحه اختصاصی، تعاملی و وفادار همان برند با توکن‌های واقعی DESIGN.md، تایپوگرافی استاندارد Vazirmatn / IBM Plex Sans Arabic و صفر خطای rtl-lint باز می‌شود.",
          st1: "برند شاخص اختصاصی",
          st2: "سبک UI",
          st3: "پالت و قانون استدلال",
          st4: "قانون نمودار RTL",
          f_all: "همه ۱۶ برند",
          f_dark: "تیره",
          f_light: "روشن",
          f_ai: "هوش مصنوعی",
          f_dev: "توسعه‌دهندگان",
          open_lbl: "مشاهده زنده",
          back_btn: "بازگشت به ۱۶ برند"
        }},
        ar: {{
          toggle: "فارسی",
          hero_h1: "١٦ نظام تصميم عالمي بارز — معاد بناؤها بدقة ١ إلى ١ للعربية والفارسية",
          hero_p: "تفتح كل بطاقة صفحة تفاعلية مخصصة ومطابقة للعلامة التجارية برموز DESIGN.md الحقيقية وخطوط IBM Plex Sans Arabic / Vazirmatn وصفر أخطاء rtl-lint.",
          st1: "علامة تجارية مخصصة",
          st2: "أسلوب واجهة",
          st3: "لوحة ألوان وقاعدة تصميم",
          st4: "قاعدة رسوم بيانية RTL",
          f_all: "كل العلامات (١٦)",
          f_dark: "داكن",
          f_light: "فاتح",
          f_ai: "ذكاء اصطناعي",
          f_dev: "للمطورين",
          open_lbl: "معاينة حية",
          back_btn: "العودة إلى ١٦ علامة"
        }}
      }};

      function decodeB64Utf8(b64) {{
        var bin = atob(b64);
        var bytes = new Uint8Array(bin.length);
        for (var i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
        return new TextDecoder("utf-8").decode(bytes);
      }}

      function matchesFilter(b) {{
        var cat = (b.category || "").toLowerCase();
        if (activeFilter === "dark" && b.theme !== "dark") return false;
        if (activeFilter === "light" && b.theme !== "light") return false;
        if (activeFilter === "ai" && cat.indexOf("ai") === -1) return false;
        if (activeFilter === "dev" && cat.indexOf("dev") === -1 && cat.indexOf("cloud") === -1 && cat.indexOf("database") === -1 && cat.indexOf("ide") === -1) return false;
        if (query) {{
          var hay = (b.slug + " " + b.name + " " + b.category + " " + (b.desc_fa || "") + " " + (b.desc_ar || "")).toLowerCase();
          if (hay.indexOf(query) === -1) return false;
        }}
        return true;
      }}

      function renderGrid() {{
        var grid = document.getElementById("brandGrid");
        if (!grid) return;
        grid.innerHTML = "";
        var list = BRANDS.filter(matchesFilter);
        for (var i = 0; i < list.length; i++) {{
          (function (b) {{
            var p = b.palette || {{}};
            var card = document.createElement("article");
            card.className = "brand-card";
            var desc = lang === "ar" ? (b.desc_ar || b.desc_fa || "") : (b.desc_fa || "");
            var btnRadius = (b.btnStyle === "pill" || b.btnStyle === "outline") ? "9999px" : (b.radius || "8px");
            var btnBg = b.btnStyle === "outline" ? "transparent" : (p.accent || "#111");
            var btnColor = b.btnStyle === "outline" ? (p.ink || "#fff") : (p.accentInk || "#fff");
            var btnBorder = b.btnStyle === "outline" ? "1px solid rgba(255,255,255,0.35)" : "1px solid transparent";

            card.innerHTML =
              '<div class="mini-stage" style="background:' + (p.canvas || "#fff") + ';color:' + (p.ink || "#111") + ';">' +
                '<div class="mini-top">' +
                  '<strong class="mono" style="font-size:15px;">' + b.name + '</strong>' +
                  '<span class="mono" style="font-size:11px;opacity:0.7;">' + (b.lines || 0) + 'L</span>' +
                '</div>' +
                '<div style="display:flex;align-items:center;justify-content:space-between;gap:8px;">' +
                  '<span style="font-size:12px;opacity:0.8;">' + (b.category || "") + '</span>' +
                  '<span class="mini-btn" style="border-radius:' + btnRadius + ';background:' + btnBg + ';color:' + btnColor + ';border:' + btnBorder + ';">' + I18N[lang].open_lbl + '</span>' +
                '</div>' +
              '</div>' +
              '<div class="card-info">' +
                '<div class="card-head">' +
                  '<span style="font-size:14px;font-weight:600;">' + b.name + '</span>' +
                  '<div class="swatches">' +
                    '<span class="sw" style="background:' + (p.canvas || "#fff") + ';"></span>' +
                    '<span class="sw" style="background:' + (p.surface || "#eee") + ';"></span>' +
                    '<span class="sw" style="background:' + (p.accent || "#111") + ';"></span>' +
                  '</div>' +
                '</div>' +
                '<p style="font-size:13px;line-height:1.65;color:var(--sec);">' + desc + '</p>' +
              '</div>';

            card.addEventListener("click", function () {{
              openBrand(b.slug);
            }});
            grid.appendChild(card);
          }})(list[i]);
        }}
      }}

      var overlay = document.getElementById("viewerOverlay");
      var frame = document.getElementById("viewerFrame");
      var closeBtn = document.getElementById("closeViewer");

      function openBrand(slug) {{
        if (!overlay || !frame) return;
        if (PREVIEWS[slug]) {{
          frame.srcdoc = decodeB64Utf8(PREVIEWS[slug]);
        }} else {{
          frame.src = "brands/" + slug + "/preview.html";
        }}
        overlay.classList.add("is-open");
        document.body.style.overflow = "hidden";
      }}

      function closeBrand() {{
        if (!overlay || !frame) return;
        overlay.classList.remove("is-open");
        frame.srcdoc = "";
        document.body.style.overflow = "";
      }}

      if (closeBtn) closeBtn.addEventListener("click", closeBrand);
      document.addEventListener("keydown", function (e) {{
        if (e.key === "Escape") closeBrand();
      }});

      var sb = document.getElementById("searchBox");
      if (sb) sb.addEventListener("input", function () {{
        query = sb.value.trim().toLowerCase();
        renderGrid();
      }});

      var fBtns = document.querySelectorAll("[data-filter]");
      for (var i = 0; i < fBtns.length; i++) {{
        fBtns[i].addEventListener("click", function () {{
          for (var j = 0; j < fBtns.length; j++) fBtns[j].classList.remove("active");
          this.classList.add("active");
          activeFilter = this.getAttribute("data-filter");
          renderGrid();
        }});
      }}

      var lBtn = document.getElementById("langToggle");
      if (lBtn) lBtn.addEventListener("click", function () {{
        lang = lang === "fa" ? "ar" : "fa";
        document.documentElement.lang = lang;
        document.documentElement.dir = "rtl";
        var dict = I18N[lang];
        lBtn.textContent = dict.toggle;
        var nodes = document.querySelectorAll("[data-i18n]");
        for (var k = 0; k < nodes.length; k++) {{
          var key = nodes[k].getAttribute("data-i18n");
          if (dict[key]) nodes[k].textContent = dict[key];
        }}
        renderGrid();
      }});

      renderGrid();
    }})();
  </script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)
out_canvas = "/working_dir/c_e35cbcd8b604c00c/artifacts/file_generation/ttl=63d/output/rtl-16-brands-v2-showcase.html"
with open(out_canvas, "w", encoding="utf-8") as f:
    f.write(html)
print(f"Built index.html & {out_canvas} ({len(html)/1024:.1f} KB, {len(preview_map)}/15 embedded previews)")
