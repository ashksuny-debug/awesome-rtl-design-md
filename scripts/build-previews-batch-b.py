#!/usr/bin/env python3
"""
Builds bespoke, 100% RTL-faithful Persian/Arabic preview.html pages for Batch B (7 iconic brands):
airbnb, figma, supabase, raycast, cal, cursor, spotify.
Every brand uses its exact verified tokens from brands/<slug>/DESIGN.md, logical CSS only,
letter-spacing: 0 on RTL text, .num-ltr BiDi isolation, monochrome SVGs, and interactive FA/AR toggle.
"""
import os, json

BASE_HEAD = """<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Geist+Mono:wght@400;500&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=Vazirmatn:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <style>
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html {{
      font-family: "Vazirmatn", "IBM Plex Sans Arabic", system-ui, sans-serif;
      letter-spacing: 0;
      -webkit-font-smoothing: antialiased;
      scroll-behavior: smooth;
    }}
    html[lang="ar"] {{ font-family: "IBM Plex Sans Arabic", "Vazirmatn", system-ui, sans-serif; }}
    h1, h2, h3, h4, p, a, button, li, span, summary {{ letter-spacing: 0; }}
    a {{ color: inherit; text-decoration: none; }}
    button {{ font-family: inherit; cursor: pointer; background: transparent; color: inherit; border: none; }}
    .num-ltr {{ direction: ltr; unicode-bidi: isolate; display: inline-block; font-variant-numeric: tabular-nums; }}
    .mono {{ font-family: "Geist Mono", ui-monospace, SFMono-Regular, Menlo, monospace; direction: ltr; unicode-bidi: isolate; display: inline-block; }}
    .container {{ width: 100%; max-width: 1200px; margin-inline: auto; padding-inline: 24px; }}
    @media (max-width: 767px) {{ .container {{ padding-inline: 16px; }} }}
    {extra_css}
  </style>
</head>
<body>
"""

BASE_FOOTER_SCRIPT = """
  <script>
    (function () {{
      var STRINGS = {strings_json};
      var lang = "fa";
      var btn = document.getElementById("langToggle");
      function applyLang(next) {{
        lang = next;
        document.documentElement.lang = next;
        document.documentElement.dir = "rtl";
        var dict = STRINGS[next];
        if (btn && dict.toggle) btn.textContent = dict.toggle;
        var nodes = document.querySelectorAll("[data-i18n]");
        for (var i = 0; i < nodes.length; i++) {{
          var k = nodes[i].getAttribute("data-i18n");
          if (dict[k]) nodes[i].textContent = dict[k];
        }}
      }}
      if (btn) btn.addEventListener("click", function () {{ applyLang(lang === "fa" ? "ar" : "fa"); }});
      {extra_js}
    }})();
  </script>
</body>
</html>
"""

def token_drawer(slug, tokens, bg, border, ink, muted):
    chips = "".join(
        f'<span style="display:inline-flex;align-items:center;gap:6px;padding-block:5px;padding-inline:11px;border-radius:9999px;border:1px solid {border};font-size:12px;color:{muted};">'
        f'<span style="width:9px;height:9px;border-radius:9999px;background:{val};border:1px solid {border};display:inline-block;"></span>'
        f'<span class="num-ltr">{lbl} {val}</span></span>'
        for lbl, val in tokens
    )
    return f"""
    <div class="container" style="padding-block:0 36px;">
      <details style="border:1px solid {border};border-radius:8px;background:{bg};">
        <summary style="list-style:none;padding-block:12px;padding-inline:18px;cursor:pointer;display:flex;align-items:center;justify-content:space-between;font-size:13px;color:{muted};">
          <span data-i18n="spec_label">توکن‌های واقعی استخراج‌شده از brands/{slug}/DESIGN.md</span>
          <span class="mono" style="font-size:11px;">TOKENS</span>
        </summary>
        <div style="padding-block:14px;padding-inline:18px;border-block-start:1px solid {border};display:flex;flex-wrap:wrap;gap:8px;">
          {chips}
        </div>
      </details>
    </div>"""

def save_brand(slug, title, extra_css, body_html, strings, extra_js=""):
    html = BASE_HEAD.format(title=title, extra_css=extra_css) + body_html + BASE_FOOTER_SCRIPT.format(
        strings_json=json.dumps(strings, ensure_ascii=False), extra_js=extra_js
    )
    out = os.path.join("brands", slug, "preview.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Wrote {out} ({len(html)} bytes)")

# ------------------------------------------------------------------------------
# 8. AIRBNB — Pure #ffffff canvas, #ff385c Rausch coral pill search bar, category strip, 4-col listing cards
# ------------------------------------------------------------------------------
save_brand(
    "airbnb",
    "Airbnb — رزرو اقامتگاه و تجربه‌های سفر (RTL)",
    """
    :root { --bg:#ffffff; --surf:#f7f7f7; --ink:#222222; --sec:#6a6a6a; --rausch:#ff385c; --rausch-hi:#e00b41; --line:#dddddd; }
    body { background:var(--bg); color:var(--ink); }
    .nav { border-block-end:1px solid var(--line); padding-block:14px; position:sticky; inset-block-start:0; background:#fff; z-index:40; }
    .nav-in { display:flex; align-items:center; justify-content:space-between; gap:14px; flex-wrap:wrap; }
    .search-pill { display:flex; align-items:center; gap:14px; border:1px solid var(--line); border-radius:9999px; padding-block:6px; padding-inline:18px 8px; box-shadow:0 3px 12px rgba(0,0,0,0.08); background:#fff; }
    .search-seg { font-size:13px; font-weight:500; padding-inline:10px; border-inline-end:1px solid var(--line); }
    .search-seg:last-of-type { border-inline-end:none; color:var(--sec); font-weight:400; }
    .search-go { width:36px; height:36px; border-radius:9999px; background:var(--rausch); color:#fff; display:inline-flex; align-items:center; justify-content:center; }
    .cats { display:flex; gap:24px; overflow-x:auto; padding-block:18px; border-block-end:1px solid var(--line); margin-block-end:28px; }
    .cat-btn { display:flex; flex-direction:column; align-items:center; gap:6px; font-size:12px; color:var(--sec); white-space:nowrap; padding-block-end:6px; border-block-end:2px solid transparent; }
    .cat-btn.active { color:var(--ink); border-block-end-color:var(--ink); font-weight:600; }
    .listings { display:grid; grid-template-columns:repeat(4,1fr); gap:24px; padding-block-end:48px; }
    .stay-card { display:flex; flex-direction:column; gap:10px; }
    .stay-thumb { aspect-ratio:1/0.92; border-radius:14px; position:relative; overflow:hidden; display:flex; align-items:flex-end; padding:12px; }
    .guest-badge { position:absolute; inset-block-start:12px; inset-inline-start:12px; background:#fff; color:var(--ink); font-size:11px; font-weight:600; padding-block:4px; padding-inline:10px; border-radius:9999px; box-shadow:0 2px 6px rgba(0,0,0,0.12); }
    @media (max-width:960px) { .listings { grid-template-columns:repeat(2,1fr); } }
    @media (max-width:767px) { .listings { grid-template-columns:1fr; } .search-seg:nth-child(2) { display:none; } }
    """,
    f"""
    <header class="nav">
      <div class="container nav-in">
        <a href="#top" style="display:inline-flex;align-items:center;gap:8px;color:var(--rausch);font-weight:700;font-size:18px;">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 3C9 8.5 5 13 5 16a7 7 0 0014 0c0-3-4-7.5-7-13z"/><circle cx="12" cy="15" r="2.2"/></svg>
          <span class="mono">airbnb</span>
        </a>
        <div class="search-pill">
          <span class="search-seg" data-i18n="s_where">هر مقصدی</span>
          <span class="search-seg" data-i18n="s_week">هر هفته‌ای</span>
          <span class="search-seg" data-i18n="s_guest">افزودن مهمان</span>
          <button type="button" class="search-go" aria-label="جستجو">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="11" cy="11" r="7"/><line x1="16.5" y1="16.5" x2="21" y2="21"/></svg>
          </button>
        </div>
        <button type="button" id="langToggle" style="font-size:12px;padding-block:7px;padding-inline:14px;border-radius:9999px;border:1px solid var(--line);">العربية</button>
      </div>
    </header>
    <main id="top" class="container">
      <div class="cats">
        <button type="button" class="cat-btn active" data-cat="all" data-i18n="cat1">همه اقامتگاه‌ها</button>
        <button type="button" class="cat-btn" data-cat="villa" data-i18n="cat2">ویلای مدرن</button>
        <button type="button" class="cat-btn" data-cat="sea" data-i18n="cat3">ساحلی</button>
        <button type="button" class="cat-btn" data-cat="mountain" data-i18n="cat4">کوهستانی</button>
      </div>

      <section class="listings">
        <article class="stay-card" data-kind="villa">
          <div class="stay-thumb" style="background:linear-gradient(135deg,#ffd1da,#ff8fa3);">
            <span class="guest-badge" data-i18n="fav">محبوب مهمانان</span>
          </div>
          <div style="display:flex;justify-content:space-between;font-size:15px;font-weight:600;">
            <span data-i18n="l1_t">ویلای شیشه‌ای لواسان</span>
            <span class="num-ltr">★ 4.96</span>
          </div>
          <div style="font-size:13px;color:var(--sec);" data-i18n="l1_s">چشم‌انداز کوهستان · ۳ خوابه</div>
          <div style="font-size:14px;"><strong class="num-ltr">$185</strong> <span style="color:var(--sec);" data-i18n="per_night">هر شب</span></div>
        </article>

        <article class="stay-card" data-kind="sea">
          <div class="stay-thumb" style="background:linear-gradient(135deg,#bae6fd,#60a5fa);">
            <span class="guest-badge" data-i18n="fav">محبوب مهمانان</span>
          </div>
          <div style="display:flex;justify-content:space-between;font-size:15px;font-weight:600;">
            <span data-i18n="l2_t">کلبه چوبی ساحل کیش</span>
            <span class="num-ltr">★ 4.92</span>
          </div>
          <div style="font-size:13px;color:var(--sec);" data-i18n="l2_s">دسترسی مستقیم به ساحل</div>
          <div style="font-size:14px;"><strong class="num-ltr">$140</strong> <span style="color:var(--sec);" data-i18n="per_night">هر شب</span></div>
        </article>

        <article class="stay-card" data-kind="mountain">
          <div class="stay-thumb" style="background:linear-gradient(135deg,#bbf7d0,#34d399);"></div>
          <div style="display:flex;justify-content:space-between;font-size:15px;font-weight:600;">
            <span data-i18n="l3_t">اقامتگاه جنگلی ماسال</span>
            <span class="num-ltr">★ 4.89</span>
          </div>
          <div style="font-size:13px;color:var(--sec);" data-i18n="l3_s">تراس رو به ابر · شومینه هیزمی</div>
          <div style="font-size:14px;"><strong class="num-ltr">$95</strong> <span style="color:var(--sec);" data-i18n="per_night">هر شب</span></div>
        </article>

        <article class="stay-card" data-kind="villa">
          <div class="stay-thumb" style="background:linear-gradient(135deg,#fde68a,#f59e0b);">
            <span class="guest-badge" data-i18n="fav">محبوب مهمانان</span>
          </div>
          <div style="display:flex;justify-content:space-between;font-size:15px;font-weight:600;">
            <span data-i18n="l4_t">خانه سنتی حیاط‌دار کاشان</span>
            <span class="num-ltr">★ 4.98</span>
          </div>
          <div style="font-size:13px;color:var(--sec);" data-i18n="l4_s">معماری اصیل · صبحانه محلی</div>
          <div style="font-size:14px;"><strong class="num-ltr">$120</strong> <span style="color:var(--sec);" data-i18n="per_night">هر شب</span></div>
        </article>
      </section>
    </main>
    """ + token_drawer("airbnb", [("canvas","#ffffff"),("surface","#f7f7f7"),("ink","#222222"),("accent","#ff385c"),("border","#dddddd")], "#f7f7f7", "#dddddd", "#222222", "#6a6a6a"),
    {
        "fa": {"toggle":"العربية","s_where":"هر مقصدی","s_week":"هر هفته‌ای","s_guest":"افزودن مهمان","cat1":"همه اقامتگاه‌ها","cat2":"ویلای مدرن","cat3":"ساحلی","cat4":"کوهستانی","fav":"محبوب مهمانان","l1_t":"ویلای شیشه‌ای لواسان","l1_s":"چشم‌انداز کوهستان · ۳ خوابه","l2_t":"کلبه چوبی ساحل کیش","l2_s":"دسترسی مستقیم به ساحل","l3_t":"اقامتگاه جنگلی ماسال","l3_s":"تراس رو به ابر · شومینه هیزمی","l4_t":"خانه سنتی حیاط‌دار کاشان","l4_s":"معماری اصیل · صبحانه محلی","per_night":"هر شب","spec_label":"توکن‌های واقعی استخراج‌شده از brands/airbnb/DESIGN.md"},
        "ar": {"toggle":"فارسی","s_where":"أي وجهة","s_week":"أي أسبوع","s_guest":"إضافة ضيوف","cat1":"جميع الإقامات","cat2":"فيلا حديثة","cat3":"ساحلي","cat4":"جبلي","fav":"مفضّل الضيوف","l1_t":"فيلا زجاجية مطلة على الجبل","l1_s":"إطلالة جبلية · ٣ غرف نوم","l2_t":"كوخ خشبي على الشاطئ","l2_s":"وصول مباشر للبحر","l3_t":"نُزل جبلي وسط الغابة","l3_s":"شرفة بانورامية · مدفأة","l4_t":"بيت تراثي بفناء داخلي","l4_s":"عمارة أصيلة · إفطار محلي","per_night":"لليلة","spec_label":"رموز التصميم المستخرجة من brands/airbnb/DESIGN.md"}
    },
    extra_js="""
      var cBtns = document.querySelectorAll("[data-cat]");
      var cards = document.querySelectorAll("[data-kind]");
      for (var i = 0; i < cBtns.length; i++) {
        cBtns[i].addEventListener("click", function () {
          var target = this.getAttribute("data-cat");
          for (var j = 0; j < cBtns.length; j++) cBtns[j].classList.remove("active");
          this.classList.add("active");
          for (var k = 0; k < cards.length; k++) {
            cards[k].style.display = (target === "all" || cards[k].getAttribute("data-kind") === target) ? "flex" : "none";
          }
        });
      }
    """
)

# ------------------------------------------------------------------------------
# 9. FIGMA — Monochrome #ffffff/#000000 editor frame + pastel canvas blocks (#dceeb1, #c5b0f4, #f4ecd6, #c8e6cd) + Multiplayer Cursors
# ------------------------------------------------------------------------------
save_brand(
    "figma",
    "Figma — ابزار طراحی مشترک رابط کاربری (RTL)",
    """
    :root { --bg:#ffffff; --ink:#000000; --sec:#333333; --line:#e6e6e6; --lime:#dceeb1; --lilac:#c5b0f4; --sand:#f4ecd6; --mint:#c8e6cd; }
    body { background:var(--bg); color:var(--ink); }
    .nav { border-block-end:1px solid var(--line); padding-block:14px; }
    .nav-in { display:flex; align-items:center; justify-content:space-between; gap:14px; }
    .btn { display:inline-flex; align-items:center; justify-content:center; border-radius:8px; font-size:14px; font-weight:600; padding-block:10px; padding-inline:18px; }
    .btn-blk { background:#000; color:#fff; }
    .btn-line { border:1.5px solid #000; background:#fff; color:#000; }
    .hero { padding-block:60px 44px; }
    .hero h1 { font-size:clamp(36px,5.6vw,64px); line-height:1.18; font-weight:700; max-width:820px; margin-block-end:18px; }
    .hero p { font-size:18px; line-height:1.7; color:var(--sec); max-width:580px; margin-block-end:26px; }
    .canvas-stage { border:1.5px solid #000; border-radius:16px; background:#f7f7f5; background-image:radial-gradient(#d4d4d4 1px, transparent 1px); background-size:18px 18px; padding:32px; position:relative; min-height:240px; display:grid; grid-template-columns:repeat(3,1fr); gap:16px; margin-block:32px 48px; }
    .art-block { border-radius:12px; padding:22px; border:1.5px solid #000; display:flex; flex-direction:column; justify-content:space-between; min-height:165px; }
    .cursor-tag { display:inline-flex; align-items:center; gap:6px; padding-block:4px; padding-inline:10px; border-radius:9999px; font-size:12px; font-weight:600; color:#fff; width:fit-content; }
    @media (max-width:767px) { .canvas-stage { grid-template-columns:1fr; padding:18px; } .btn { min-height:44px; } }
    """,
    f"""
    <header class="nav">
      <div class="container nav-in">
        <a href="#top" class="mono" style="font-size:18px;font-weight:700;">Figma</a>
        <div style="display:flex;gap:8px;align-items:center;">
          <button type="button" id="langToggle" class="btn btn-line" style="padding-block:6px;padding-inline:12px;font-size:12px;">العربية</button>
          <a href="#stage" class="btn btn-blk" data-i18n="nav_cta">شروع رایگان</a>
        </div>
      </div>
    </header>
    <main id="top" class="container">
      <section class="hero">
        <h1 data-i18n="h1">با هم فکر کنید، طراحی کنید و محصول بسازید.</h1>
        <p data-i18n="p">بوم طراحی زنده برای تیم‌های محصول و مهندسی — از وایرفریم تا دیزاین‌سیستم و تحویل دقیق کد در Dev Mode.</p>
        <div style="display:flex;gap:12px;flex-wrap:wrap;">
          <a href="#stage" class="btn btn-blk" data-i18n="nav_cta">شروع رایگان</a>
          <a href="#stage" class="btn btn-line" data-i18n="cta2">تماس با تیم فروش</a>
        </div>

        <div class="canvas-stage" id="stage">
          <div class="art-block" style="background:var(--lime);">
            <span class="cursor-tag" style="background:#0d99ff;" data-i18n="cur1">سارا · طراح UI</span>
            <div>
              <h2 style="font-size:20px;margin-block-end:6px;" data-i18n="b1_t">طراحی برداری و Auto Layout</h2>
              <p style="font-size:13px;" data-i18n="b1_d">چیدمان هوشمند راست‌به‌چپ با کامپوننت‌های متغیر.</p>
            </div>
          </div>
          <div class="art-block" style="background:var(--lilac);">
            <span class="cursor-tag" style="background:#7b61ff;" data-i18n="cur2">آرش · مهندس فرانت‌اند</span>
            <div>
              <h2 style="font-size:20px;margin-block-end:6px;">Dev Mode</h2>
              <p style="font-size:13px;" data-i18n="b2_d">خروجی دقیق CSS منطقی و توکن‌های متغیر برای کدنویسی.</p>
            </div>
          </div>
          <div class="art-block" style="background:var(--sand);">
            <span class="cursor-tag" style="background:#14ae5c;" data-i18n="cur3">نیما · مدیر محصول</span>
            <div>
              <h2 style="font-size:20px;margin-block-end:6px;">FigJam &amp; Slides</h2>
              <p style="font-size:13px;" data-i18n="b3_d">طوفان فکری، نقشه جریان کاربر و ارائه تیمی روی یک بوم.</p>
            </div>
          </div>
        </div>
      </section>
    </main>
    """ + token_drawer("figma", [("canvas","#ffffff"),("ink","#000000"),("lime","#dceeb1"),("lilac","#c5b0f4"),("sand","#f4ecd6")], "#f7f7f5", "#e6e6e6", "#000000", "#333333"),
    {
        "fa": {"toggle":"العربية","nav_cta":"شروع رایگان","h1":"با هم فکر کنید، طراحی کنید و محصول بسازید.","p":"بوم طراحی زنده برای تیم‌های محصول و مهندسی — از وایرفریم تا دیزاین‌سیستم و تحویل دقیق کد در Dev Mode.","cta2":"تماس با تیم فروش","cur1":"سارا · طراح UI","b1_t":"طراحی برداری و Auto Layout","b1_d":"چیدمان هوشمند راست‌به‌چپ با کامپوننت‌های متغیر.","cur2":"آرش · مهندس فرانت‌اند","b2_d":"خروجی دقیق CSS منطقی و توکن‌های متغیر برای کدنویسی.","cur3":"نیما · مدیر محصول","b3_d":"طوفان فکری، نقشه جریان کاربر و ارائه تیمی روی یک بوم.","spec_label":"توکن‌های واقعی استخراج‌شده از brands/figma/DESIGN.md"},
        "ar": {"toggle":"فارسی","nav_cta":"ابدأ مجاناً","h1":"فكّروا وصمّموا وابنوا المنتج معاً.","p":"لوحة تصميم حية لفرق المنتج والهندسة — من التخطيط الأولي حتى نظام التصميم وتسليم الشيفرة في Dev Mode.","cta2":"تواصل مع المبيعات","cur1":"سارة · مصممة واجهات","b1_t":"التصميم المتجهي و Auto Layout","b1_d":"تخطيط ذكي يدعم RTL مع مكونات ومتغيرات مرنة.","cur2":"طارق · مهندس واجهات","b2_d":"تصدير دقيق لخصائص CSS المنطقية ورموز التصميم.","cur3":"كريم · مدير منتج","b3_d":"العصف الذهني وتدفقات المستخدم والعروض التقديمية على لوحة واحدة.","spec_label":"رموز التصميم المستخرجة من brands/figma/DESIGN.md"}
    }
)

# ------------------------------------------------------------------------------
# 10. SUPABASE — Crisp #ffffff developer clarity + #3ecf8e Emerald accent + Dark #171717 tabbed SQL/Auth code panel
# ------------------------------------------------------------------------------
save_brand(
    "supabase",
    "Supabase — بک‌اند متن‌باز مبتنی بر Postgres (RTL)",
    """
    :root { --bg:#ffffff; --surf:#fafafa; --ink:#171717; --sec:#525252; --line:#e5e5e5; --green:#3ecf8e; --green-dk:#24b47e; }
    body { background:var(--bg); color:var(--ink); }
    .nav { border-block-end:1px solid var(--line); padding-block:14px; background:#fff; position:sticky; inset-block-start:0; z-index:40; }
    .nav-in { display:flex; align-items:center; justify-content:space-between; gap:14px; }
    .btn { display:inline-flex; align-items:center; justify-content:center; border-radius:8px; font-size:14px; font-weight:500; padding-block:9px; padding-inline:16px; }
    .btn-green { background:var(--green); color:#0a0a0a; border:1px solid var(--green-dk); }
    .btn-line { border:1px solid var(--line); background:#fff; color:var(--ink); }
    .hero { padding-block:64px 44px; text-align:center; }
    .hero h1 { font-size:clamp(34px,5.2vw,58px); line-height:1.22; font-weight:700; max-width:780px; margin-inline:auto; margin-block-end:16px; }
    .hero h1 em { font-style:normal; color:var(--green-dk); }
    .hero p { font-size:17px; line-height:1.75; color:var(--sec); max-width:600px; margin-inline:auto; margin-block-end:26px; }
    .code-box { background:#171717; color:#ededed; border-radius:12px; overflow:hidden; border:1px solid #2b2b2b; text-align:start; margin-block:32px 48px; }
    .code-tabs { display:flex; gap:4px; padding:10px 14px; border-block-end:1px solid #2b2b2b; background:#121212; }
    .c-tab { font-size:12px; padding-block:5px; padding-inline:12px; border-radius:6px; color:#9a9a9a; }
    .c-tab.active { background:#242424; color:var(--green); }
    .code-pre { padding:22px; font-family:"Geist Mono",monospace; font-size:13px; line-height:1.75; direction:ltr; unicode-bidi:isolate; overflow-x:auto; color:#d4d4d4; }
    @media (max-width:767px) { .btn { min-height:44px; } }
    """,
    f"""
    <header class="nav">
      <div class="container nav-in">
        <a href="#top" style="display:inline-flex;align-items:center;gap:8px;font-weight:700;">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="#3ecf8e" aria-hidden="true"><polygon points="13,2 4,14 12,14 11,22 20,10 12,10"/></svg>
          <span class="mono" style="font-size:15px;">supabase</span>
        </a>
        <div style="display:flex;gap:8px;align-items:center;">
          <button type="button" id="langToggle" class="btn btn-line" style="padding-block:5px;padding-inline:12px;font-size:12px;">العربية</button>
          <a href="#code" class="btn btn-green" data-i18n="nav_cta">شروع پروژه</a>
        </div>
      </div>
    </header>
    <main id="top" class="container">
      <section class="hero">
        <h1 data-i18n="h1">در یک آخرهفته بسازید، تا مقیاس میلیون‌ها کاربر رشد کنید.</h1>
        <p data-i18n="p">پایگاه‌داده کامل Postgres، احراز هویت، API لحظه‌ای، فضای ذخیره‌سازی و Edge Functions — همه متن‌باز و آماده اجرا.</p>
        <div style="display:flex;justify-content:center;gap:12px;flex-wrap:wrap;">
          <a href="#code" class="btn btn-green" data-i18n="nav_cta">شروع پروژه</a>
          <a href="#code" class="btn btn-line" data-i18n="cta2">مطالعه مستندات</a>
        </div>

        <div class="code-box" id="code">
          <div class="code-tabs">
            <button type="button" class="c-tab active" data-snippet="sql">Postgres SQL</button>
            <button type="button" class="c-tab" data-snippet="auth">Auth SDK</button>
            <button type="button" class="c-tab" data-snippet="rt">Realtime</button>
          </div>
          <pre class="code-pre" id="codeOut">CREATE TABLE orders (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  customer_id uuid REFERENCES auth.users NOT NULL,
  total_amount numeric(12,2) NOT NULL,
  created_at timestamptz DEFAULT now()
);
ALTER TABLE orders ENABLE ROW LEVEL SECURITY;</pre>
        </div>
      </section>
    </main>
    """ + token_drawer("supabase", [("canvas","#ffffff"),("surface","#fafafa"),("ink","#171717"),("emerald","#3ecf8e"),("emerald-dk","#24b47e")], "#fafafa", "#e5e5e5", "#171717", "#525252"),
    {
        "fa": {"toggle":"العربية","nav_cta":"شروع پروژه","h1":"در یک آخرهفته بسازید، تا مقیاس میلیون‌ها کاربر رشد کنید.","p":"پایگاه‌داده کامل Postgres، احراز هویت، API لحظه‌ای، فضای ذخیره‌سازی و Edge Functions — همه متن‌باز و آماده اجرا.","cta2":"مطالعه مستندات","spec_label":"توکن‌های واقعی استخراج‌شده از brands/supabase/DESIGN.md"},
        "ar": {"toggle":"فارسی","nav_cta":"ابدأ مشروعك","h1":"ابنِ في عطلة نهاية أسبوع، وتوسّع إلى ملايين المستخدمين.","p":"قاعدة بيانات Postgres متكاملة، ومصادقة، وواجهات فورية، وتخزين ملفات، ودوال طرفية — مفتوحة المصدر بالكامل.","cta2":"قراءة التوثيق","spec_label":"رموز التصميم المستخرجة من brands/supabase/DESIGN.md"}
    },
    extra_js="""
      var SNIPS = {
        sql: "CREATE TABLE orders (\\n  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),\\n  customer_id uuid REFERENCES auth.users NOT NULL,\\n  total_amount numeric(12,2) NOT NULL,\\n  created_at timestamptz DEFAULT now()\\n);\\nALTER TABLE orders ENABLE ROW LEVEL SECURITY;",
        auth: "const { data, error } = await supabase.auth.signInWithOtp({\\n  email: 'dev@example.com',\\n  options: { emailRedirectTo: 'https://app.example.com/rtl' }\\n});",
        rt: "supabase.channel('orders-live')\\n  .on('postgres_changes', { event: 'INSERT', schema: 'public', table: 'orders' }, payload => {\\n    console.log('New order:', payload.new);\\n  }).subscribe();"
      };
      var tabs = document.querySelectorAll("[data-snippet]");
      var out = document.getElementById("codeOut");
      for (var i = 0; i < tabs.length; i++) {
        tabs[i].addEventListener("click", function () {
          for (var j = 0; j < tabs.length; j++) tabs[j].classList.remove("active");
          this.classList.add("active");
          if (out) out.textContent = SNIPS[this.getAttribute("data-snippet")];
        });
      }
    """
)

# ------------------------------------------------------------------------------
# 11. RAYCAST — In-product Command Palette at marketing scale (#07080a / #0d0d0d / #101111 / #242728) + Live filterable palette
# ------------------------------------------------------------------------------
save_brand(
    "raycast",
    "Raycast — لانچر و جعبه دستورات هوشمند (RTL)",
    """
    :root { --bg:#07080a; --s1:#101111; --line:#242728; --ink:#ffffff; --sec:#cdcdcd; --mute:#8e8f94; --red:#ff6363; }
    body { background:var(--bg); color:var(--ink); }
    .nav { border-block-end:1px solid var(--line); padding-block:14px; background:rgba(7,8,10,0.9); position:sticky; inset-block-start:0; z-index:40; }
    .nav-in { display:flex; align-items:center; justify-content:space-between; gap:14px; }
    .btn { display:inline-flex; align-items:center; justify-content:center; border-radius:8px; font-size:13px; font-weight:500; padding-block:8px; padding-inline:15px; }
    .btn-w { background:#fff; color:#07080a; }
    .btn-d { background:var(--s1); color:var(--sec); border:1px solid var(--line); }
    .hero { padding-block:68px 44px; text-align:center; }
    .hero h1 { font-size:clamp(34px,5.2vw,60px); line-height:1.2; font-weight:600; max-width:740px; margin-inline:auto; margin-block-end:16px; }
    .hero p { font-size:17px; line-height:1.7; color:var(--mute); max-width:540px; margin-inline:auto; margin-block-end:28px; }
    .palette { max-width:680px; margin:28px auto 48px; background:var(--s1); border:1px solid var(--line); border-radius:14px; overflow:hidden; text-align:start; }
    .pal-in { width:100%; background:transparent; border:none; border-block-end:1px solid var(--line); padding:16px 20px; font-family:inherit; font-size:15px; color:#fff; outline:none; }
    .pal-row { display:flex; align-items:center; justify-content:space-between; padding:12px 20px; border-block-end:1px solid rgba(255,255,255,0.05); font-size:14px; }
    .pal-row:hover { background:rgba(255,255,255,0.04); }
    .kbd { font-family:"Geist Mono",monospace; font-size:11px; padding-block:2px; padding-inline:7px; border-radius:5px; border:1px solid var(--line); color:var(--mute); direction:ltr; display:inline-block; }
    @media (max-width:767px) { .btn { min-height:44px; } }
    """,
    f"""
    <header class="nav">
      <div class="container nav-in">
        <a href="#top" style="display:inline-flex;align-items:center;gap:8px;font-weight:600;">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#ff6363" stroke-width="2" aria-hidden="true"><polygon points="12,2 22,12 12,22 2,12"/></svg>
          <span class="mono">Raycast</span>
        </a>
        <div style="display:flex;gap:8px;align-items:center;">
          <button type="button" id="langToggle" class="btn btn-d" style="padding-block:5px;padding-inline:11px;font-size:12px;">العربية</button>
          <a href="#pal" class="btn btn-w" data-i18n="nav_dl">دانلود رایگان</a>
        </div>
      </div>
    </header>
    <main id="top" class="container">
      <section class="hero">
        <h1 data-i18n="h1">میانبر سریع شما به هر ابزار، کد و هوش مصنوعی.</h1>
        <p data-i18n="p">جعبه دستورات فوق‌سریع برای کنترل اپلیکیشن‌ها، کلیپ‌بورد، اسنیپت‌ها و بیش از هزار افزونه جامعه توسعه‌دهندگان.</p>
        <div class="palette" id="pal">
          <input type="text" id="cmdFilter" class="pal-in" placeholder="جستجوی دستور (مثلاً: GitHub، کلیپ‌بورد، هوش مصنوعی)..." />
          <div class="pal-row" data-cmd="github pr merge"><span data-i18n="cmd1">بررسی Pull Requestهای باز در GitHub</span><span class="kbd">⌘G</span></div>
          <div class="pal-row" data-cmd="clipboard history کلیپ‌بورد"><span data-i18n="cmd2">تاریخچه هوشمند کلیپ‌بورد</span><span class="kbd">⇧⌘V</span></div>
          <div class="pal-row" data-cmd="ai chat هوش مصنوعی"><span data-i18n="cmd3">گفتگوی سریع با هوش مصنوعی</span><span class="kbd">⌘J</span></div>
          <div class="pal-row" data-cmd="window split پنجره"><span data-i18n="cmd4">چیدمان خودکار پنجره‌های دسکتاپ</span><span class="kbd">⌃⌥←</span></div>
        </div>
      </section>
    </main>
    """ + token_drawer("raycast", [("canvas","#07080a"),("surface","#101111"),("hairline","#242728"),("ink","#ffffff"),("accent","#ff6363")], "#101111", "#242728", "#ffffff", "#8e8f94"),
    {
        "fa": {"toggle":"العربية","nav_dl":"دانلود رایگان","h1":"میانبر سریع شما به هر ابزار، کد و هوش مصنوعی.","p":"جعبه دستورات فوق‌سریع برای کنترل اپلیکیشن‌ها، کلیپ‌بورد، اسنیپت‌ها و بیش از هزار افزونه جامعه توسعه‌دهندگان.","cmd1":"بررسی Pull Requestهای باز در GitHub","cmd2":"تاریخچه هوشمند کلیپ‌بورد","cmd3":"گفتگوی سریع با هوش مصنوعی","cmd4":"چیدمان خودکار پنجره‌های دسکتاپ","spec_label":"توکن‌های واقعی استخراج‌شده از brands/raycast/DESIGN.md"},
        "ar": {"toggle":"فارسی","nav_dl":"تحميل مجاني","h1":"اختصارك الفوري لكل أداة وشيفرة وذكاء اصطناعي.","p":"لوحة أوامر فائقة السرعة للتحكم بالتطبيقات والحافظة والمقتطفات وأكثر من ألف إضافة.","cmd1":"مراجعة طلبات الدمج المفتوحة في GitHub","cmd2":"سجل الحافظة الذكي","cmd3":"محادثة سريعة مع الذكاء الاصطناعي","cmd4":"ترتيب نوافذ سطح المكتب تلقائياً","spec_label":"رموز التصميم المستخرجة من brands/raycast/DESIGN.md"}
    },
    extra_js="""
      var cf = document.getElementById("cmdFilter");
      var rows = document.querySelectorAll("[data-cmd]");
      if (cf) cf.addEventListener("input", function () {
        var q = cf.value.trim().toLowerCase();
        for (var i = 0; i < rows.length; i++) {
          var txt = (rows[i].textContent + " " + rows[i].getAttribute("data-cmd")).toLowerCase();
          rows[i].style.display = (!q || txt.indexOf(q) !== -1) ? "flex" : "none";
        }
      });
    """
)

# ------------------------------------------------------------------------------
# 12. CAL.COM — Clean #ffffff modern scheduling SaaS, #111111 primary black CTA, interactive RTL Booking Slot picker
# ------------------------------------------------------------------------------
save_brand(
    "cal",
    "Cal.com — زمان‌بندی متن‌باز جلسات (RTL)",
    """
    :root { --bg:#ffffff; --surf:#f8f9fa; --ink:#111111; --sec:#374151; --mute:#6b7280; --line:#e5e7eb; }
    body { background:var(--bg); color:var(--ink); }
    .nav { border-block-end:1px solid var(--line); padding-block:14px; }
    .nav-in { display:flex; align-items:center; justify-content:space-between; gap:14px; }
    .btn { display:inline-flex; align-items:center; justify-content:center; border-radius:10px; font-size:14px; font-weight:500; padding-block:9px; padding-inline:16px; }
    .btn-blk { background:#111111; color:#fff; }
    .btn-line { border:1px solid var(--line); background:#fff; color:#111111; }
    .hero-grid { display:grid; grid-template-columns:1.1fr 0.9fr; gap:36px; align-items:center; padding-block:56px 64px; }
    .hero-grid h1 { font-size:clamp(34px,5vw,56px); line-height:1.2; font-weight:700; margin-block-end:16px; }
    .hero-grid p { font-size:17px; line-height:1.75; color:var(--sec); margin-block-end:24px; }
    .booking { background:#fff; border:1px solid var(--line); border-radius:16px; padding:24px; box-shadow:0 12px 32px -18px rgba(0,0,0,0.12); }
    .slots { display:grid; grid-template-columns:repeat(2,1fr); gap:10px; margin-block:16px; }
    .slot { padding-block:11px; border:1px solid var(--line); border-radius:10px; font-size:14px; text-align:center; transition:all .15s; }
    .slot:hover, .slot.selected { background:#111111; color:#fff; border-color:#111111; }
    @media (max-width:860px) { .hero-grid { grid-template-columns:1fr; } }
    @media (max-width:767px) { .btn, .slot { min-height:44px; } }
    """,
    f"""
    <header class="nav">
      <div class="container nav-in">
        <a href="#top" class="mono" style="font-size:17px;font-weight:700;">Cal.com</a>
        <div style="display:flex;gap:8px;align-items:center;">
          <button type="button" id="langToggle" class="btn btn-line" style="padding-block:5px;padding-inline:12px;font-size:12px;">العربية</button>
          <a href="#book" class="btn btn-blk" data-i18n="nav_cta">ساخت لینک رایگان</a>
        </div>
      </div>
    </header>
    <main id="top" class="container">
      <section class="hero-grid">
        <div>
          <span class="mono" style="font-size:12px;color:var(--mute);margin-block-end:12px;">OPEN-SOURCE SCHEDULING</span>
          <h1 data-i18n="h1">زیرساخت هوشمند زمان‌بندی جلسات برای هر تیم.</h1>
          <p data-i18n="p">لینک رزرو شخصی و تیمی با تشخیص خودکار منطقه زمانی، اتصال به تقویم گوگل و مسیریابی خودکار مشتریان.</p>
          <div style="display:flex;gap:12px;flex-wrap:wrap;">
            <a href="#book" class="btn btn-blk" data-i18n="nav_cta">ساخت لینک رایگان</a>
            <a href="#book" class="btn btn-line" data-i18n="cta2">نسخه سازمانی</a>
          </div>
        </div>
        <div class="booking" id="book">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-block-end:8px;">
            <strong data-i18n="bk_t">جلسه ۳۰ دقیقه‌ای مشاوره محصول</strong>
            <span class="mono" style="font-size:12px;color:var(--mute);">30 min</span>
          </div>
          <p style="font-size:13px;color:var(--mute);" data-i18n="bk_s">یک بازه زمانی انتخاب کنید:</p>
          <div class="slots">
            <button type="button" class="slot selected" data-slot="10:00"><span class="num-ltr">10:00</span></button>
            <button type="button" class="slot" data-slot="11:30"><span class="num-ltr">11:30</span></button>
            <button type="button" class="slot" data-slot="14:00"><span class="num-ltr">14:00</span></button>
            <button type="button" class="slot" data-slot="16:30"><span class="num-ltr">16:30</span></button>
          </div>
          <button type="button" id="confirmSlot" class="btn btn-blk" style="width:100%;" data-i18n="bk_btn">تایید رزرو ساعت 10:00</button>
        </div>
      </section>
    </main>
    """ + token_drawer("cal", [("canvas","#ffffff"),("surface","#f8f9fa"),("ink","#111111"),("border","#e5e7eb"),("muted","#6b7280")], "#f8f9fa", "#e5e7eb", "#111111", "#6b7280"),
    {
        "fa": {"toggle":"العربية","nav_cta":"ساخت لینک رایگان","h1":"زیرساخت هوشمند زمان‌بندی جلسات برای هر تیم.","p":"لینک رزرو شخصی و تیمی با تشخیص خودکار منطقه زمانی، اتصال به تقویم گوگل و مسیریابی خودکار مشتریان.","cta2":"نسخه سازمانی","bk_t":"جلسه ۳۰ دقیقه‌ای مشاوره محصول","bk_s":"یک بازه زمانی انتخاب کنید:","bk_btn":"تایید رزرو ساعت 10:00","spec_label":"توکن‌های واقعی استخراج‌شده از brands/cal/DESIGN.md"},
        "ar": {"toggle":"فارسی","nav_cta":"أنشئ رابطك مجاناً","h1":"بنية جدولة اجتماعات ذكية لكل فريق.","p":"روابط حجز شخصية وللفرق مع اكتشاف تلقائي للمنطقة الزمنية وربط مباشر بتقويم Google.","cta2":"نسخة المؤسسات","bk_t":"جلسة استشارية لمدة ٣٠ دقيقة","bk_s":"اختر موعداً مناسباً:","bk_btn":"تأكيد الحجز الساعة 10:00","spec_label":"رموز التصميم المستخرجة من brands/cal/DESIGN.md"}
    },
    extra_js="""
      var slots = document.querySelectorAll("[data-slot]");
      var cBtn = document.getElementById("confirmSlot");
      var activeTime = "10:00";
      for (var i = 0; i < slots.length; i++) {
        slots[i].addEventListener("click", function () {
          for (var j = 0; j < slots.length; j++) slots[j].classList.remove("selected");
          this.classList.add("selected");
          activeTime = this.getAttribute("data-slot");
          if (cBtn) cBtn.textContent = "تایید رزرو ساعت " + activeTime;
        });
      }
      if (cBtn) cBtn.addEventListener("click", function () {
        cBtn.textContent = "✓ جلسه برای ساعت " + activeTime + " ثبت شد";
      });
    """
)

# ------------------------------------------------------------------------------
# 13. CURSOR — Warm editorial cream #f7f7f4 canvas, #26251e espresso ink, #f54e00 burnt orange + embedded dark IDE Tab Diff
# ------------------------------------------------------------------------------
save_brand(
    "cursor",
    "Cursor — ویرایشگر کد مبتنی بر هوش مصنوعی (RTL)",
    """
    :root { --bg:#f7f7f4; --card:#efeee8; --line:#e6e5e0; --ink:#26251e; --sec:#5a5852; --orange:#f54e00; }
    body { background:var(--bg); color:var(--ink); }
    .nav { border-block-end:1px solid var(--line); padding-block:14px; background:var(--bg); }
    .nav-in { display:flex; align-items:center; justify-content:space-between; gap:14px; }
    .btn { display:inline-flex; align-items:center; justify-content:center; border-radius:9999px; font-size:14px; font-weight:500; padding-block:9px; padding-inline:18px; }
    .btn-ink { background:var(--ink); color:var(--bg); }
    .btn-line { border:1px solid var(--line); background:var(--card); color:var(--ink); }
    .hero { padding-block:64px 44px; }
    .hero h1 { font-size:clamp(34px,5.4vw,60px); line-height:1.2; font-weight:600; max-width:780px; margin-block-end:16px; }
    .hero p { font-size:18px; line-height:1.75; color:var(--sec); max-width:600px; margin-block-end:26px; }
    .ide { background:#161614; color:#e6e5e0; border-radius:14px; border:1px solid #2d2c27; overflow:hidden; margin-block:32px 48px; }
    .ide-top { display:flex; justify-content:space-between; align-items:center; padding:10px 16px; border-block-end:1px solid #2d2c27; font-size:12px; color:#a09c92; }
    .ide-body { padding:20px; font-family:"Geist Mono",monospace; font-size:13px; line-height:1.8; direction:ltr; unicode-bidi:isolate; }
    .diff-add { background:rgba(62,207,142,0.14); color:#86efac; padding-inline:6px; border-radius:4px; display:block; }
    @media (max-width:767px) { .btn { min-height:44px; } }
    """,
    f"""
    <header class="nav">
      <div class="container nav-in">
        <a href="#top" class="mono" style="font-size:16px;font-weight:700;">CURSOR</a>
        <div style="display:flex;gap:8px;align-items:center;">
          <button type="button" id="langToggle" class="btn btn-line" style="padding-block:5px;padding-inline:12px;font-size:12px;">العربية</button>
          <a href="#ide" class="btn btn-ink" data-i18n="nav_dl">دانلود Cursor</a>
        </div>
      </div>
    </header>
    <main id="top" class="container">
      <section class="hero">
        <span class="mono" style="font-size:12px;color:var(--orange);margin-block-end:12px;">AI CODE EDITOR · TAB &amp; AGENT</span>
        <h1 data-i18n="h1">ویرایشگر کدی که کل پروژه شما را عمیقاً می‌شناسد.</h1>
        <p data-i18n="p">با پیش‌بینی هوشمند چندخطی و عامل ویرایشگر کد، از ایده تا Pull Request نهایی را با آرامش و سرعت دوچندان جلو ببرید.</p>
        <div style="display:flex;gap:12px;flex-wrap:wrap;">
          <a href="#ide" class="btn btn-ink" data-i18n="nav_dl">دانلود Cursor</a>
          <a href="#ide" class="btn btn-line" data-i18n="cta2">مشاهده تعرفه‌ها</a>
        </div>

        <div class="ide" id="ide">
          <div class="ide-top">
            <span class="mono">src/components/Navbar.tsx</span>
            <span class="mono" style="color:#f54e00;">Agent Diff · Tab to Accept</span>
          </div>
          <div class="ide-body">
            <div>export function Navbar() &#123;</div>
            <div style="color:#78756c;">-  return &lt;nav className="gap-4 px-4"&gt;...&lt;/nav&gt;;</div>
            <div class="diff-add">+  return &lt;nav dir="rtl" className="ms-4 text-start tracking-normal"&gt;...&lt;/nav&gt;;</div>
            <div>&#125;</div>
          </div>
        </div>
      </section>
    </main>
    """ + token_drawer("cursor", [("canvas","#f7f7f4"),("card","#efeee8"),("ink","#26251e"),("accent","#f54e00"),("border","#e6e5e0")], "#efeee8", "#e6e5e0", "#26251e", "#5a5852"),
    {
        "fa": {"toggle":"العربية","nav_dl":"دانلود Cursor","h1":"ویرایشگر کدی که کل پروژه شما را عمیقاً می‌شناسد.","p":"با پیش‌بینی هوشمند چندخطی و عامل ویرایشگر کد، از ایده تا Pull Request نهایی را با آرامش و سرعت دوچندان جلو ببرید.","cta2":"مشاهده تعرفه‌ها","spec_label":"توکن‌های واقعی استخراج‌شده از brands/cursor/DESIGN.md"},
        "ar": {"toggle":"فارسی","nav_dl":"تحميل Cursor","h1":"محرر الشيفرة الذي يفهم مشروعك بالكامل.","p":"مع الإكمال التلقائي متعدد الأسطر والوكيل البرمجي، انتقل من الفكرة إلى الإطلاق بسرعة وهدوء.","cta2":"عرض الأسعار","spec_label":"رموز التصميم المستخرجة من brands/cursor/DESIGN.md"}
    }
)

# ------------------------------------------------------------------------------
# 14. SPOTIFY — Immersive dark cocoon (#121212 / #181818 / #1f1f1f), #1ed760 Spotify Green pills, Now-Playing bar
# ------------------------------------------------------------------------------
save_brand(
    "spotify",
    "Spotify — پخش آنلاین موسیقی و پادکست (RTL)",
    """
    :root { --bg:#121212; --s1:#181818; --s2:#1f1f1f; --green:#1ed760; --ink:#ffffff; --sec:#b3b3b3; --line:rgba(255,255,255,0.08); }
    body { background:#000000; color:var(--ink); padding-block-end:84px; }
    .shell { display:grid; grid-template-columns:230px 1fr; gap:10px; padding:10px; max-width:1280px; margin-inline:auto; }
    .panel { background:var(--bg); border-radius:10px; padding:20px; }
    .nav-row { display:flex; align-items:center; justify-content:space-between; margin-block-end:24px; gap:12px; }
    .btn-green { background:var(--green); color:#000; font-weight:700; border-radius:9999px; padding-block:10px; padding-inline:22px; font-size:14px; }
    .album-grid { display:grid; grid-template-columns:repeat(4,1fr); gap:16px; }
    .album { background:var(--s1); border-radius:8px; padding:14px; transition:background .15s; cursor:pointer; }
    .album:hover { background:var(--s2); }
    .cover { aspect-ratio:1/1; border-radius:6px; margin-block-end:12px; position:relative; }
    .play-fab { position:absolute; inset-block-end:10px; inset-inline-end:10px; width:42px; height:42px; border-radius:9999px; background:var(--green); color:#000; display:flex; align-items:center; justify-content:center; }
    .player-bar { position:fixed; inset-block-end:0; inset-inline:0; background:#000; border-block-start:1px solid var(--line); padding-block:12px; padding-inline:24px; display:flex; align-items:center; justify-content:space-between; gap:16px; z-index:50; }
    @media (max-width:900px) { .shell { grid-template-columns:1fr; } .album-grid { grid-template-columns:repeat(2,1fr); } }
    @media (max-width:540px) { .album-grid { grid-template-columns:1fr; } }
    """,
    f"""
    <div class="shell" id="top">
      <aside class="panel">
        <div style="display:flex;align-items:center;gap:8px;margin-block-end:24px;font-weight:700;font-size:17px;">
          <span style="width:24px;height:24px;border-radius:9999px;background:var(--green);display:inline-block;"></span>
          <span class="mono">Spotify</span>
        </div>
        <div style="display:flex;flex-direction:column;gap:14px;font-size:14px;color:var(--sec);">
          <strong style="color:#fff;" data-i18n="nav_home">خانه</strong>
          <span data-i18n="nav_search">جستجو</span>
          <span data-i18n="nav_lib">کتابخانه شما</span>
        </div>
      </aside>

      <main class="panel">
        <div class="nav-row">
          <h1 style="font-size:26px;font-weight:700;" data-i18n="h1">منتخب امروز برای شما</h1>
          <div style="display:flex;gap:8px;align-items:center;">
            <button type="button" id="langToggle" style="font-size:12px;padding-block:6px;padding-inline:12px;border-radius:9999px;border:1px solid var(--line);color:var(--sec);">العربية</button>
            <button type="button" id="heroPlay" class="btn-green" data-i18n="play_all">پخش</button>
          </div>
        </div>

        <section class="album-grid">
          <article class="album" data-track="شب‌های تمرکز · لو‌فای فارسی">
            <div class="cover" style="background:linear-gradient(135deg,#1ed760,#0d9488);">
              <span class="play-fab"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><polygon points="7,5 19,12 7,19"/></svg></span>
            </div>
            <div style="font-size:15px;font-weight:600;margin-block-end:4px;" data-i18n="a1_t">شب‌های تمرکز</div>
            <div style="font-size:13px;color:var(--sec);" data-i18n="a1_s">موسیقی بی‌کلام برای کدنویسی</div>
          </article>

          <article class="album" data-track="پادکست فناوری و طراحی · قسمت ۴۲">
            <div class="cover" style="background:linear-gradient(135deg,#f3727f,#be123c);">
              <span class="play-fab"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><polygon points="7,5 19,12 7,19"/></svg></span>
            </div>
            <div style="font-size:15px;font-weight:600;margin-block-end:4px;" data-i18n="a2_t">پادکست طراحی و محصول</div>
            <div style="font-size:13px;color:var(--sec);" data-i18n="a2_s">گفتگو با طراحان ارشد</div>
          </article>

          <article class="album" data-track="موج آرامش · پیانو مدرن">
            <div class="cover" style="background:linear-gradient(135deg,#539df5,#3730a3);">
              <span class="play-fab"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><polygon points="7,5 19,12 7,19"/></svg></span>
            </div>
            <div style="font-size:15px;font-weight:600;margin-block-end:4px;" data-i18n="a3_t">موج آرامش</div>
            <div style="font-size:13px;color:var(--sec);" data-i18n="a3_s">پیانو و ملودی‌های معاصر</div>
          </article>

          <article class="album" data-track="انرژی صبحگاهی · میکس روزانه">
            <div class="cover" style="background:linear-gradient(135deg,#ffa42b,#c2410c);">
              <span class="play-fab"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><polygon points="7,5 19,12 7,19"/></svg></span>
            </div>
            <div style="font-size:15px;font-weight:600;margin-block-end:4px;" data-i18n="a4_t">میکس روزانه شما</div>
            <div style="font-size:13px;color:var(--sec);" data-i18n="a4_s">بر اساس سلیقه شنیداری شما</div>
          </article>
        </section>
      </main>
    </div>
    """ + token_drawer("spotify", [("canvas","#121212"),("surface","#181818"),("hover","#1f1f1f"),("green","#1ed760"),("muted","#b3b3b3")], "#181818", "rgba(255,255,255,0.08)", "#ffffff", "#b3b3b3") + """
    <div class="player-bar">
      <div>
        <div id="nowTrack" style="font-size:14px;font-weight:600;">شب‌های تمرکز · لو‌فای فارسی</div>
        <div style="font-size:12px;color:var(--sec);" data-i18n="now_sub">در حال پخش در Spotify RTL</div>
      </div>
      <div style="display:flex;align-items:center;gap:14px;">
        <span class="num-ltr" style="font-size:12px;color:var(--sec);">1:42 / 3:55</span>
        <button type="button" id="togglePlay" class="btn-green" style="padding-block:7px;padding-inline:16px;font-size:13px;">توقف</button>
      </div>
    </div>
    """,
    {
        "fa": {"toggle":"العربية","nav_home":"خانه","nav_search":"جستجو","nav_lib":"کتابخانه شما","h1":"منتخب امروز برای شما","play_all":"پخش","a1_t":"شب‌های تمرکز","a1_s":"موسیقی بی‌کلام برای کدنویسی","a2_t":"پادکست طراحی و محصول","a2_s":"گفتگو با طراحان ارشد","a3_t":"موج آرامش","a3_s":"پیانو و ملودی‌های معاصر","a4_t":"میکس روزانه شما","a4_s":"بر اساس سلیقه شنیداری شما","now_sub":"در حال پخش در Spotify RTL","spec_label":"توکن‌های واقعی استخراج‌شده از brands/spotify/DESIGN.md"},
        "ar": {"toggle":"فارسی","nav_home":"الرئيسية","nav_search":"بحث","nav_lib":"مكتبتك","h1":"اختيارات اليوم لك","play_all":"تشغيل","a1_t":"ليالي التركيز","a1_s":"موسيقى هادئة للبرمجة","a2_t":"بودكاست التصميم والمنتج","a2_s":"حوارات مع كبار المصممين","a3_t":"موجة الهدوء","a3_s":"بيانو وألحان معاصرة","a4_t":"مزيجك اليومي","a4_s":"بناءً على ذوقك الموسيقي","now_sub":"قيد التشغيل في Spotify RTL","spec_label":"رموز التصميم المستخرجة من brands/spotify/DESIGN.md"}
    },
    extra_js="""
      var albums = document.querySelectorAll("[data-track]");
      var now = document.getElementById("nowTrack");
      var tp = document.getElementById("togglePlay");
      var playing = true;
      for (var i = 0; i < albums.length; i++) {
        albums[i].addEventListener("click", function () {
          if (now) now.textContent = this.getAttribute("data-track");
          playing = true;
          if (tp) tp.textContent = "توقف";
        });
      }
      if (tp) tp.addEventListener("click", function () {
        playing = !playing;
        tp.textContent = playing ? "توقف" : "پخش";
      });
    """
)
