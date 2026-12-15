#!/usr/bin/env python3
"""
Builds bespoke, 100% RTL-faithful Persian/Arabic preview.html pages for Batch A (7 iconic brands):
vercel, linear.app, stripe, apple, claude, anthropic, notion.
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
    <div class="container" style="padding-block:0 32px;">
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
# 1. VERCEL — Stark #ffffff developer canvas, #ebebeb hairline gridlines, #171717 primary, #0070f3 blue, interactive Deploy Log
# ------------------------------------------------------------------------------
save_brand(
    "vercel",
    "Vercel — پلتفرم ابری توسعه‌دهندگان (RTL)",
    """
    :root { --bg:#ffffff; --subtle:#fafafa; --surface:#f5f5f5; --ink:#171717; --sec:#4d4d4d; --mute:#666666; --line:#ebebeb; --blue:#0070f3; }
    body { background:var(--bg); color:var(--ink); }
    .nav { position:sticky; inset-block-start:0; z-index:40; background:rgba(255,255,255,0.92); backdrop-filter:blur(10px); border-block-end:1px solid var(--line); }
    .nav-in { display:flex; align-items:center; justify-content:space-between; min-height:60px; gap:16px; }
    .nav-links { display:flex; gap:24px; list-style:none; font-size:14px; color:var(--sec); }
    .nav-links a:hover { color:var(--ink); }
    .btn { display:inline-flex; align-items:center; justify-content:center; gap:8px; border-radius:6px; font-size:14px; padding-block:8px; padding-inline:16px; font-weight:500; transition:all .15s; }
    .btn-dark { background:var(--ink); color:#fff; border:1px solid var(--ink); }
    .btn-dark:hover { background:#333; }
    .btn-line { background:#fff; color:var(--ink); border:1px solid var(--line); }
    .btn-line:hover { background:var(--surface); }
    .grid-frame { border-inline:1px solid var(--line); }
    .hero { padding-block:68px 56px; text-align:center; border-block-end:1px solid var(--line); background-image:linear-gradient(to bottom, #ffffff, #fafafa); }
    .hero h1 { font-size:clamp(34px,5.6vw,64px); line-height:1.2; font-weight:700; max-width:820px; margin-inline:auto; margin-block-end:20px; }
    .hero p { font-size:18px; line-height:1.7; color:var(--sec); max-width:600px; margin-inline:auto; margin-block-end:28px; }
    .hero-ctas { display:flex; justify-content:center; gap:12px; flex-wrap:wrap; }
    .split { display:grid; grid-template-columns:1.1fr 1fr; border-block-end:1px solid var(--line); }
    .cell { padding:36px; border-inline-end:1px solid var(--line); }
    .cell:last-child { border-inline-end:none; }
    .terminal { background:#0a0a0a; color:#ededed; border-radius:10px; padding:20px; font-size:13px; line-height:1.8; border:1px solid #262626; }
    .t-head { display:flex; align-items:center; justify-content:space-between; border-block-end:1px solid #262626; padding-block-end:10px; margin-block-end:12px; color:#888; font-size:12px; }
    .t-ok { color:#3ecf8e; }
    .t-blue { color:#38bdf8; }
    .metrics { display:grid; grid-template-columns:repeat(3,1fr); border-block-end:1px solid var(--line); }
    .m-box { padding:28px 32px; border-inline-end:1px solid var(--line); }
    .m-box:last-child { border-inline-end:none; }
    .m-val { font-size:32px; font-weight:700; margin-block-end:6px; }
    .m-lbl { font-size:14px; color:var(--sec); }
    .fw-bar { display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:16px; padding:24px 32px; border-block-end:1px solid var(--line); background:var(--subtle); }
    .fw-pill { padding-block:6px; padding-inline:14px; border:1px solid var(--line); border-radius:9999px; background:#fff; font-size:13px; color:var(--sec); }
    @media (max-width:767px) {
      .nav-links, .hide-sm { display:none; }
      .split, .metrics { grid-template-columns:1fr; }
      .cell, .m-box { border-inline-end:none; border-block-end:1px solid var(--line); padding:24px 18px; }
      .btn { min-height:44px; }
    }
    """,
    f"""
    <header class="nav">
      <div class="container nav-in">
        <div style="display:flex;align-items:center;gap:28px;">
          <a href="#top" style="display:inline-flex;align-items:center;gap:8px;font-weight:700;">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><polygon points="12,3 22,20 2,20"/></svg>
            <span class="mono" style="font-size:15px;">Vercel</span>
          </a>
          <ul class="nav-links">
            <li><a href="#deploy" data-i18n="nav_prod">محصولات</a></li>
            <li><a href="#edge" data-i18n="nav_sol">راهکارها</a></li>
            <li><a href="#deploy" data-i18n="nav_docs">مستندات</a></li>
            <li><a href="#edge" data-i18n="nav_price">قیمت‌گذاری</a></li>
          </ul>
        </div>
        <div style="display:flex;align-items:center;gap:8px;">
          <button type="button" id="langToggle" class="btn btn-line" style="padding-block:5px;padding-inline:12px;font-size:12px;">العربية</button>
          <a href="#deploy" class="btn btn-line hide-sm" data-i18n="nav_login">ورود</a>
          <a href="#deploy" class="btn btn-dark" data-i18n="nav_start">شروع استقرار</a>
        </div>
      </div>
    </header>
    <main id="top" class="container">
      <div class="grid-frame">
        <section class="hero">
          <span class="mono" style="font-size:12px;color:#0070f3;margin-block-end:14px;">FLUID COMPUTE · EDGE NETWORK</span>
          <h1 data-i18n="hero_h1">زیرساخت ساخت و استقرار برای وب مدرن.</h1>
          <p data-i18n="hero_p">ابزارها و زیرساخت ابری برای ساخت، مقیاس‌پذیری و امنیت سریع‌ترین تجربه‌های وب با استقرار لحظه‌ای از گیت.</p>
          <div class="hero-ctas">
            <button type="button" id="runDeploy" class="btn btn-dark" data-i18n="cta_deploy">شروع استقرار زنده</button>
            <a href="#edge" class="btn btn-line" data-i18n="cta_demo">درخواست دمو</a>
          </div>
        </section>

        <section class="split" id="deploy">
          <div class="cell">
            <span class="mono" style="font-size:12px;color:var(--mute);margin-block-end:10px;">GIT-CONNECTED DEPLOYS</span>
            <h2 style="font-size:26px;line-height:1.35;font-weight:600;margin-block-end:12px;" data-i18n="s1_h2">از پوش گیت تا نسخه زنده در چند ثانیه.</h2>
            <p style="font-size:15px;line-height:1.75;color:var(--sec);margin-block-end:20px;" data-i18n="s1_p">هر Pull Request یک لینک پیش‌نمایش اختصاصی می‌سازد تا تیم محصول قبل از انتشار نهایی، نسخه واقعی را بررسی کند.</p>
            <div style="display:flex;gap:8px;flex-wrap:wrap;">
              <span class="fw-pill">Next.js</span>
              <span class="fw-pill">Astro</span>
              <span class="fw-pill">Nuxt</span>
              <span class="fw-pill">SvelteKit</span>
            </div>
          </div>
          <div class="cell" style="background:var(--subtle);">
            <div class="terminal">
              <div class="t-head">
                <span class="mono">vercel deploy --prod</span>
                <span id="deployStatus" class="mono t-ok">READY</span>
              </div>
              <div class="mono" style="display:block;font-size:12px;">
                <div>$ git push origin main</div>
                <div style="color:#888;">Cloning github.com/team/rtl-app...</div>
                <div style="color:#888;">Running build in 18 edge regions...</div>
                <div class="t-ok">✓ Build Completed in <span id="buildTime">1.4s</span></div>
                <div class="t-blue">→ https://rtl-app.vercel.app</div>
              </div>
            </div>
          </div>
        </section>

        <section class="metrics" id="edge">
          <div class="m-box"><div class="m-val"><span class="num-ltr">99.99%</span></div><div class="m-lbl" data-i18n="m1">پایداری شبکه لبه جهانی</div></div>
          <div class="m-box"><div class="m-val"><span class="num-ltr">35+</span></div><div class="m-lbl" data-i18n="m2">منطقه پردازش توزیع‌شده</div></div>
          <div class="m-box"><div class="m-val"><span class="num-ltr">14ms</span></div><div class="m-lbl" data-i18n="m3">میانگین تاخیر پاسخ اولیه</div></div>
        </section>

        <div class="fw-bar">
          <span style="font-size:13px;color:var(--sec);" data-i18n="fw_note">آماده استقرار بدون تنظیمات برای تمام فریم‌ورک‌های مدرن</span>
          <span class="mono" style="font-size:12px;color:var(--mute);">© 2026 Vercel · RTL Preview</span>
        </div>
      </div>
    </main>
    """ + token_drawer("vercel", [("canvas","#ffffff"),("subtle","#fafafa"),("ink","#171717"),("border","#ebebeb"),("accent","#0070f3")], "#fafafa", "#ebebeb", "#171717", "#4d4d4d"),
    {
        "fa": {"toggle":"العربية","nav_prod":"محصولات","nav_sol":"راهکارها","nav_docs":"مستندات","nav_price":"قیمت‌گذاری","nav_login":"ورود","nav_start":"شروع استقرار","hero_h1":"زیرساخت ساخت و استقرار برای وب مدرن.","hero_p":"ابزارها و زیرساخت ابری برای ساخت، مقیاس‌پذیری و امنیت سریع‌ترین تجربه‌های وب با استقرار لحظه‌ای از گیت.","cta_deploy":"شروع استقرار زنده","cta_demo":"درخواست دمو","s1_h2":"از پوش گیت تا نسخه زنده در چند ثانیه.","s1_p":"هر Pull Request یک لینک پیش‌نمایش اختصاصی می‌سازد تا تیم محصول قبل از انتشار نهایی، نسخه واقعی را بررسی کند.","m1":"پایداری شبکه لبه جهانی","m2":"منطقه پردازش توزیع‌شده","m3":"میانگین تاخیر پاسخ اولیه","fw_note":"آماده استقرار بدون تنظیمات برای تمام فریم‌ورک‌های مدرن","spec_label":"توکن‌های واقعی استخراج‌شده از brands/vercel/DESIGN.md"},
        "ar": {"toggle":"فارسی","nav_prod":"المنتجات","nav_sol":"الحلول","nav_docs":"التوثيق","nav_price":"التسعير","nav_login":"تسجيل الدخول","nav_start":"ابدأ النشر","hero_h1":"البنية التحتية لبناء ونشر الويب الحديث.","hero_p":"أدوات وبنية سحابية لبناء أسرع تجارب الويب وتوسيعها وتأمينها مع نشر فوري من Git.","cta_deploy":"تشغيل نشر تجريبي","cta_demo":"طلب عرض","s1_h2":"من دفع Git إلى الإنتاج في ثوانٍ.","s1_p":"ينشئ كل Pull Request رابط معاينة مستقلاً ليراجع فريق المنتج النسخة الحقيقية قبل الإطلاق.","m1":"استقرار الشبكة الطرفية العالمية","m2":"منطقة حوسبة موزعة","m3":"متوسط زمن الاستجابة الأولي","fw_note":"جاهز للنشر التلقائي لجميع أطر العمل الحديثة","spec_label":"رموز التصميم المستخرجة من brands/vercel/DESIGN.md"}
    },
    extra_js="""
      var dBtn = document.getElementById("runDeploy");
      var st = document.getElementById("deployStatus");
      var bt = document.getElementById("buildTime");
      if (dBtn && st && bt) {
        dBtn.addEventListener("click", function () {
          st.textContent = "BUILDING...";
          st.style.color = "#f5a623";
          setTimeout(function () {
            st.textContent = "READY";
            st.style.color = "#3ecf8e";
            bt.textContent = (1.1 + Math.random() * 0.6).toFixed(1) + "s";
          }, 450);
        });
      }
    """
)

# ------------------------------------------------------------------------------
# 2. LINEAR — Deepest #010102 dark canvas, #0f1011 surface, #5e6ad2 Indigo, interactive Issue List mockup
# ------------------------------------------------------------------------------
save_brand(
    "linear.app",
    "Linear — سیستم برنامه‌ریزی و پیگیری محصول (RTL)",
    """
    :root { --bg:#010102; --s1:#0f1011; --s2:#18191d; --ink:#f7f8f8; --sec:#d0d6e0; --mute:#8a8f98; --accent:#5e6ad2; --accent-hi:#828fff; --line:rgba(255,255,255,0.09); }
    body { background:var(--bg); color:var(--ink); }
    .nav { position:sticky; inset-block-start:0; z-index:40; background:rgba(1,1,2,0.88); backdrop-filter:blur(12px); border-block-end:1px solid var(--line); }
    .nav-in { display:flex; align-items:center; justify-content:space-between; min-height:56px; gap:16px; }
    .nav-links { display:flex; gap:24px; list-style:none; font-size:13px; color:var(--mute); }
    .nav-links a:hover { color:var(--ink); }
    .btn { display:inline-flex; align-items:center; justify-content:center; gap:8px; border-radius:8px; font-size:13px; font-weight:500; padding-block:8px; padding-inline:14px; transition:all .15s; }
    .btn-p { background:var(--accent); color:#fff; border:1px solid rgba(255,255,255,0.12); }
    .btn-p:hover { background:var(--accent-hi); }
    .btn-g { background:var(--s1); color:var(--sec); border:1px solid var(--line); }
    .btn-g:hover { color:var(--ink); border-color:rgba(255,255,255,0.2); }
    .hero { padding-block:68px 48px; }
    .hero h1 { font-size:clamp(34px,5.4vw,60px); line-height:1.22; font-weight:600; max-width:780px; margin-block-end:18px; }
    .hero p { font-size:17px; line-height:1.7; color:var(--mute); max-width:560px; margin-block-end:28px; }
    .app-frame { background:var(--s1); border:1px solid var(--line); border-radius:12px; overflow:hidden; margin-block-start:40px; }
    .app-bar { display:flex; align-items:center; justify-content:space-between; padding:12px 18px; border-block-end:1px solid var(--line); background:var(--s2); font-size:13px; color:var(--mute); }
    .issue-row { display:flex; align-items:center; justify-content:space-between; gap:12px; padding:13px 18px; border-block-end:1px solid var(--line); font-size:14px; cursor:pointer; transition:background .12s; }
    .issue-row:last-child { border-block-end:none; }
    .issue-row:hover { background:rgba(255,255,255,0.03); }
    .badge { font-size:11px; padding-block:3px; padding-inline:9px; border-radius:9999px; border:1px solid var(--line); color:var(--sec); background:var(--s2); }
    .badge-accent { border-color:rgba(94,106,210,0.5); color:#c5cbff; background:rgba(94,106,210,0.15); }
    .grid-3 { display:grid; grid-template-columns:repeat(3,1fr); gap:16px; padding-block:48px; }
    .card { background:var(--s1); border:1px solid var(--line); border-radius:10px; padding:24px; }
    .kbd { font-family:"Geist Mono",monospace; font-size:11px; padding-block:2px; padding-inline:6px; border-radius:4px; border:1px solid var(--line); background:var(--s2); color:var(--sec); direction:ltr; display:inline-block; }
    @media (max-width:767px) { .nav-links, .hide-sm { display:none; } .grid-3 { grid-template-columns:1fr; } .btn { min-height:44px; } }
    """,
    f"""
    <header class="nav">
      <div class="container nav-in">
        <div style="display:flex;align-items:center;gap:28px;">
          <a href="#top" style="display:inline-flex;align-items:center;gap:8px;font-weight:600;">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M5.5 14.5l4 4M4.5 10.5l9 9M7 7l10 10"/></svg>
            <span class="mono" style="font-size:14px;">Linear</span>
          </a>
          <ul class="nav-links">
            <li><a href="#board" data-i18n="nav_feat">امکانات</a></li>
            <li><a href="#pillars" data-i18n="nav_method">متدولوژی</a></li>
            <li><a href="#pillars" data-i18n="nav_cust">مشتریان</a></li>
            <li><a href="#pillars" data-i18n="nav_price">تعرفه</a></li>
          </ul>
        </div>
        <div style="display:flex;align-items:center;gap:8px;">
          <button type="button" id="langToggle" class="btn btn-g" style="padding-block:5px;padding-inline:11px;font-size:12px;">العربية</button>
          <a href="#board" class="btn btn-g hide-sm" data-i18n="nav_login">ورود</a>
          <a href="#board" class="btn btn-p" data-i18n="nav_signup">شروع رایگان</a>
        </div>
      </div>
    </header>
    <main id="top" class="container">
      <section class="hero">
        <h1 data-i18n="h1">Linear ابزار هدفمند برای برنامه‌ریزی و ساخت محصولات نرم‌افزاری است.</h1>
        <p data-i18n="p">سیستم مدیریت تسک، اسپرینت و نقشه راه برای تیم‌های مهندسی که سرعت، دقت و تمرکز برایشان اولویت دارد.</p>
        <div style="display:flex;gap:12px;flex-wrap:wrap;align-items:center;">
          <a href="#board" class="btn btn-p" data-i18n="cta1">شروع ساخت</a>
          <a href="#pillars" class="btn btn-g" data-i18n="cta2">معرفی Linear Agents</a>
        </div>

        <div class="app-frame" id="board">
          <div class="app-bar">
            <span data-i18n="board_title">اسپرینت فعال · چرخه ۲۴ (برای تغییر وضعیت کلیک کنید)</span>
            <span class="kbd">⌘K</span>
          </div>
          <div class="issue-row" data-cycle-status>
            <div style="display:flex;align-items:center;gap:12px;">
              <span class="mono" style="font-size:12px;color:var(--mute);">LIN-402</span>
              <span data-i18n="i1">بهینه‌سازی موتور کش صفحه‌های راست‌به‌چپ</span>
            </div>
            <span class="badge badge-accent" data-status-lbl>در حال انجام</span>
          </div>
          <div class="issue-row" data-cycle-status>
            <div style="display:flex;align-items:center;gap:12px;">
              <span class="mono" style="font-size:12px;color:var(--mute);">LIN-408</span>
              <span data-i18n="i2">پشتیبانی کامل از میان‌برهای صفحه‌کلید در منوی دستورات</span>
            </div>
            <span class="badge" data-status-lbl>در صف بررسی</span>
          </div>
          <div class="issue-row" data-cycle-status>
            <div style="display:flex;align-items:center;gap:12px;">
              <span class="mono" style="font-size:12px;color:var(--mute);">LIN-415</span>
              <span data-i18n="i3">همگام‌سازی خودکار وضعیت با Pull Request گیت‌هاب</span>
            </div>
            <span class="badge" data-status-lbl>تکمیل‌شده</span>
          </div>
        </div>
      </section>

      <section class="grid-3" id="pillars">
        <article class="card">
          <span class="mono" style="font-size:11px;color:var(--accent-hi);margin-block-end:10px;">01 / SPEED</span>
          <h2 style="font-size:19px;margin-block-end:8px;" data-i18n="c1_t">واکنش زیر ۵۰ میلی‌ثانیه</h2>
          <p style="font-size:14px;line-height:1.7;color:var(--mute);" data-i18n="c1_d">همگام‌سازی لحظه‌ای روی موتور محلی تا هیچ وقفه‌ای جریان کار تیم را قطع نکند.</p>
        </article>
        <article class="card">
          <span class="mono" style="font-size:11px;color:var(--accent-hi);margin-block-end:10px;">02 / CYCLES</span>
          <h2 style="font-size:19px;margin-block-end:8px;" data-i18n="c2_t">چرخه‌های منظم و شفاف</h2>
          <p style="font-size:14px;line-height:1.7;color:var(--mute);" data-i18n="c2_d">ردیابی خودکار شتاب تیم و انتقال هوشمند تسک‌های ناتمام به اسپرینت بعدی.</p>
        </article>
        <article class="card">
          <span class="mono" style="font-size:11px;color:var(--accent-hi);margin-block-end:10px;">03 / ROADMAPS</span>
          <h2 style="font-size:19px;margin-block-end:8px;" data-i18n="c3_t">نقشه راه متصل به اجرا</h2>
          <p style="font-size:14px;line-height:1.7;color:var(--mute);" data-i18n="c3_d">دید یکپارچه از اهداف فصلی تا آخرین کامیت بدون نیاز به گزارش‌گیری دستی.</p>
        </article>
      </section>
    </main>
    """ + token_drawer("linear.app", [("canvas","#010102"),("surface","#0f1011"),("elevated","#18191d"),("ink","#f7f8f8"),("accent","#5e6ad2")], "#0f1011", "rgba(255,255,255,0.09)", "#f7f8f8", "#8a8f98"),
    {
        "fa": {"toggle":"العربية","nav_feat":"امکانات","nav_method":"متدولوژی","nav_cust":"مشتریان","nav_price":"تعرفه","nav_login":"ورود","nav_signup":"شروع رایگان","h1":"Linear ابزار هدفمند برای برنامه‌ریزی و ساخت محصولات نرم‌افزاری است.","p":"سیستم مدیریت تسک، اسپرینت و نقشه راه برای تیم‌های مهندسی که سرعت، دقت و تمرکز برایشان اولویت دارد.","cta1":"شروع ساخت","cta2":"معرفی Linear Agents","board_title":"اسپرینت فعال · چرخه ۲۴ (برای تغییر وضعیت کلیک کنید)","i1":"بهینه‌سازی موتور کش صفحه‌های راست‌به‌چپ","i2":"پشتیبانی کامل از میان‌برهای صفحه‌کلید در منوی دستورات","i3":"همگام‌سازی خودکار وضعیت با Pull Request گیت‌هاب","c1_t":"واکنش زیر ۵۰ میلی‌ثانیه","c1_d":"همگام‌سازی لحظه‌ای روی موتور محلی تا هیچ وقفه‌ای جریان کار تیم را قطع نکند.","c2_t":"چرخه‌های منظم و شفاف","c2_d":"ردیابی خودکار شتاب تیم و انتقال هوشمند تسک‌های ناتمام به اسپرینت بعدی.","c3_t":"نقشه راه متصل به اجرا","c3_d":"دید یکپارچه از اهداف فصلی تا آخرین کامیت بدون نیاز به گزارش‌گیری دستی.","spec_label":"توکن‌های واقعی استخراج‌شده از brands/linear.app/DESIGN.md"},
        "ar": {"toggle":"فارسی","nav_feat":"الميزات","nav_method":"المنهجية","nav_cust":"العملاء","nav_price":"الأسعار","nav_login":"دخول","nav_signup":"ابدأ مجاناً","h1":"Linear أداة مصممة بدقة لتخطيط وبناء المنتجات البرمجية.","p":"نظام لإدارة المهام والدورات وخرائط الطريق لفرق الهندسة التي تضع السرعة والتركيز أولاً.","cta1":"ابدأ البناء","cta2":"تعرّف على Linear Agents","board_title":"الدورة النشطة · دورة ٢٤ (انقر لتغيير الحالة)","i1":"تحسين محرك التخزين المؤقت للواجهات العربية","i2":"دعم كامل لاختصارات لوحة المفاتيح في قائمة الأوامر","i3":"مزامنة تلقائية للحالة مع طلبات الدمج في GitHub","c1_t":"استجابة بأقل من ٥٠ مللي ثانية","c1_d":"مزامنة فورية على المحرك المحلي دون أي انقطاع في وتيرة العمل.","c2_t":"دورات عمل منتظمة وشفافة","c2_d":"تتبع تلقائي لسرعة الفريق ونقل ذكي للمهام غير المكتملة.","c3_t":"خريطة طريق مرتبطة بالتنفيذ","c3_d":"رؤية موحدة من الأهداف الفصلية حتى آخر تعديل برمجي.","spec_label":"رموز التصميم المستخرجة من brands/linear.app/DESIGN.md"}
    },
    extra_js="""
      var rows = document.querySelectorAll("[data-cycle-status]");
      var states = ["در حال انجام", "در صف بررسی", "تکمیل‌شده"];
      for (var r = 0; r < rows.length; r++) {
        rows[r].addEventListener("click", function () {
          var lbl = this.querySelector("[data-status-lbl]");
          if (!lbl) return;
          var idx = states.indexOf(lbl.textContent);
          lbl.textContent = states[(idx + 1) % states.length];
        });
      }
    """
)

# ------------------------------------------------------------------------------
# 3. STRIPE — Crisp #ffffff canvas + signature top gradient mesh, #0d253d navy ink, #533afd indigo, live Payment & Revenue card
# ------------------------------------------------------------------------------
save_brand(
    "stripe",
    "Stripe — زیرساخت مالی برای اینترنت (RTL)",
    """
    :root { --bg:#ffffff; --surf:#f6f9fc; --ink:#0d253d; --sec:#273951; --mute:#61718a; --accent:#533afd; --accent-hi:#4434d4; --line:rgba(13,37,61,0.1); }
    body { background:var(--bg); color:var(--ink); }
    .mesh-band { background:linear-gradient(125deg, #fff1e6 0%, #ffd6e7 32%, #d9d6fe 68%, #c7d2fe 100%); border-block-end:1px solid var(--line); }
    .nav { padding-block:16px; }
    .nav-in { display:flex; align-items:center; justify-content:space-between; gap:16px; }
    .nav-links { display:flex; gap:24px; list-style:none; font-size:14px; font-weight:500; color:var(--ink); }
    .btn { display:inline-flex; align-items:center; justify-content:center; gap:8px; border-radius:9999px; font-size:14px; font-weight:500; padding-block:9px; padding-inline:18px; transition:all .15s; }
    .btn-indigo { background:var(--accent); color:#fff; }
    .btn-indigo:hover { background:var(--accent-hi); }
    .btn-navy { background:var(--ink); color:#fff; }
    .btn-soft { background:rgba(255,255,255,0.75); color:var(--ink); border:1px solid var(--line); }
    .hero-grid { display:grid; grid-template-columns:1.15fr 0.85fr; gap:36px; align-items:center; padding-block:44px 64px; }
    .hero h1 { font-size:clamp(34px,5vw,58px); line-height:1.2; font-weight:700; margin-block-end:18px; }
    .hero p { font-size:17px; line-height:1.75; color:var(--sec); margin-block-end:26px; }
    .checkout-card { background:#fff; border-radius:14px; border:1px solid var(--line); padding:24px; box-shadow:0 24px 48px -18px rgba(13,37,61,0.18); }
    .pay-row { display:flex; justify-content:space-between; align-items:center; padding-block:10px; border-block-end:1px solid var(--line); font-size:14px; }
    .metrics { display:grid; grid-template-columns:repeat(4,1fr); gap:16px; padding-block:52px; }
    .m-card { background:var(--surf); border:1px solid var(--line); border-radius:10px; padding:22px; }
    .m-val { font-size:28px; font-weight:700; color:var(--ink); margin-block-end:6px; }
    @media (max-width:900px) { .hero-grid { grid-template-columns:1fr; } .metrics { grid-template-columns:repeat(2,1fr); } }
    @media (max-width:767px) { .nav-links, .hide-sm { display:none; } .metrics { grid-template-columns:1fr; } .btn { min-height:44px; } }
    """,
    f"""
    <div class="mesh-band" id="top">
      <header class="nav">
        <div class="container nav-in">
          <div style="display:flex;align-items:center;gap:28px;">
            <a href="#top" class="mono" style="font-size:20px;font-weight:700;color:var(--ink);">stripe</a>
            <ul class="nav-links">
              <li><a href="#metrics" data-i18n="nav_p">محصولات</a></li>
              <li><a href="#metrics" data-i18n="nav_s">راهکارها</a></li>
              <li><a href="#metrics" data-i18n="nav_d">توسعه‌دهندگان</a></li>
              <li><a href="#metrics" data-i18n="nav_pr">تعرفه‌ها</a></li>
            </ul>
          </div>
          <div style="display:flex;align-items:center;gap:8px;">
            <button type="button" id="langToggle" class="btn btn-soft" style="padding-block:6px;padding-inline:12px;font-size:12px;">العربية</button>
            <a href="#metrics" class="btn btn-navy" data-i18n="nav_cta">شروع کنید</a>
          </div>
        </div>
      </header>

      <section class="container hero-grid hero">
        <div>
          <span class="mono" style="font-size:12px;color:var(--accent);font-weight:600;margin-block-end:12px;">FINANCIAL INFRASTRUCTURE</span>
          <h1 data-i18n="h1">زیرساخت مالی برای رشد درآمد اینترنتی.</h1>
          <p data-i18n="p">میلیون‌ها کسب‌وکار در سراسر جهان برای پذیرش پرداخت، مدیریت اشتراک و تسویه خودکار از APIهای Stripe استفاده می‌کنند.</p>
          <div style="display:flex;gap:12px;flex-wrap:wrap;">
            <a href="#metrics" class="btn btn-indigo" data-i18n="cta1">شروع فوری</a>
            <a href="#metrics" class="btn btn-soft" data-i18n="cta2">تماس با فروش</a>
          </div>
        </div>

        <div class="checkout-card">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-block-end:16px;">
            <span style="font-weight:600;" data-i18n="card_t">اشتراک سازمانی ابری</span>
            <span class="mono" style="font-size:12px;color:var(--accent);">API LIVE</span>
          </div>
          <div class="pay-row"><span style="color:var(--mute);" data-i18n="r1">حجم تراکنش امروز</span><span class="num-ltr" style="font-weight:600;">$148,920.00</span></div>
          <div class="pay-row"><span style="color:var(--mute);" data-i18n="r2">نرخ موفقیت پرداخت</span><span class="num-ltr" style="font-weight:600;color:#15803d;">+99.4%</span></div>
          <div class="pay-row" style="border-block-end:none;margin-block-end:14px;"><span style="color:var(--mute);" data-i18n="r3">مبلغ قابل پرداخت</span><span class="num-ltr" style="font-size:18px;font-weight:700;">$299.00</span></div>
          <button type="button" id="payBtn" class="btn btn-indigo" style="width:100%;" data-i18n="pay_btn">پرداخت آزمایشی فوری</button>
        </div>
      </section>
    </div>

    <main class="container">
      <section class="metrics" id="metrics">
        <div class="m-card"><div class="m-val"><span class="num-ltr">99.999%</span></div><div style="font-size:14px;color:var(--mute);" data-i18n="m1">پایداری تاریخی API</div></div>
        <div class="m-card"><div class="m-val"><span class="num-ltr">135+</span></div><div style="font-size:14px;color:var(--mute);" data-i18n="m2">ارز و روش پرداخت پشتیبانی‌شده</div></div>
        <div class="m-card"><div class="m-val"><span class="num-ltr">500M+</span></div><div style="font-size:14px;color:var(--mute);" data-i18n="m3">درخواست API در هر روز</div></div>
        <div class="m-card"><div class="m-val"><span class="num-ltr">46</span></div><div style="font-size:14px;color:var(--mute);" data-i18n="m4">کشور با تسویه مستقیم بانکی</div></div>
      </section>
    </main>
    """ + token_drawer("stripe", [("canvas","#ffffff"),("surface","#f6f9fc"),("ink","#0d253d"),("accent","#533afd"),("muted","#61718a")], "#f6f9fc", "rgba(13,37,61,0.1)", "#0d253d", "#61718a"),
    {
        "fa": {"toggle":"العربية","nav_p":"محصولات","nav_s":"راهکارها","nav_d":"توسعه‌دهندگان","nav_pr":"تعرفه‌ها","nav_cta":"شروع کنید","h1":"زیرساخت مالی برای رشد درآمد اینترنتی.","p":"میلیون‌ها کسب‌وکار در سراسر جهان برای پذیرش پرداخت، مدیریت اشتراک و تسویه خودکار از APIهای Stripe استفاده می‌کنند.","cta1":"شروع فوری","cta2":"تماس با فروش","card_t":"اشتراک سازمانی ابری","r1":"حجم تراکنش امروز","r2":"نرخ موفقیت پرداخت","r3":"مبلغ قابل پرداخت","pay_btn":"پرداخت آزمایشی فوری","m1":"پایداری تاریخی API","m2":"ارز و روش پرداخت پشتیبانی‌شده","m3":"درخواست API در هر روز","m4":"کشور با تسویه مستقیم بانکی","spec_label":"توکن‌های واقعی استخراج‌شده از brands/stripe/DESIGN.md"},
        "ar": {"toggle":"فارسی","nav_p":"المنتجات","nav_s":"الحلول","nav_d":"المطورون","nav_pr":"الأسعار","nav_cta":"ابدأ الآن","h1":"البنية التحتية المالية لنمو إيرادات الإنترنت.","p":"تعتمد ملايين الشركات حول العالم على واجهات Stripe لقبول المدفوعات وإدارة الاشتراكات والتسوية التلقائية.","cta1":"ابدأ فوراً","cta2":"تواصل مع المبيعات","card_t":"اشتراك سحابي للمؤسسات","r1":"حجم المعاملات اليوم","r2":"معدل نجاح الدفع","r3":"المبلغ المستحق","pay_btn":"دفع تجريبي فوري","m1":"استقرار تاريخي لواجهات API","m2":"عملة وطريقة دفع مدعومة","m3":"طلب API يومياً","m4":"دولة بتسوية بنكية مباشرة","spec_label":"رموز التصميم المستخرجة من brands/stripe/DESIGN.md"}
    },
    extra_js="""
      var pBtn = document.getElementById("payBtn");
      if (pBtn) pBtn.addEventListener("click", function () {
        pBtn.textContent = "✓ پرداخت تایید شد (200 OK)";
        pBtn.style.background = "#15803d";
      });
    """
)

# ------------------------------------------------------------------------------
# 4. APPLE — Alternating edge-to-edge light (#f5f5f7) & dark (#000000) product tiles, #0071e3 Apple Blue pills, monochrome SVG icons
# ------------------------------------------------------------------------------
save_brand(
    "apple",
    "Apple — نمایشگاه محصولات (RTL)",
    """
    :root { --bg:#ffffff; --light:#f5f5f7; --dark:#000000; --ink:#1d1d1f; --sec:#6e6e73; --blue:#0071e3; --blue-hi:#0077ed; --line:rgba(0,0,0,0.08); }
    body { background:var(--bg); color:var(--ink); }
    .nav { position:sticky; inset-block-start:0; z-index:40; background:rgba(255,255,255,0.86); backdrop-filter:blur(16px); border-block-end:1px solid var(--line); }
    .nav-in { display:flex; align-items:center; justify-content:space-between; min-height:48px; gap:12px; }
    .nav-links { display:flex; gap:24px; list-style:none; font-size:13px; color:var(--ink); }
    .btn { display:inline-flex; align-items:center; justify-content:center; border-radius:9999px; font-size:14px; padding-block:9px; padding-inline:20px; transition:all .15s; }
    .btn-blue { background:var(--blue); color:#fff; border:1px solid var(--blue); }
    .btn-blue:hover { background:var(--blue-hi); }
    .btn-outline-blue { background:transparent; color:var(--blue); border:1px solid var(--blue); }
    .btn-outline-light { background:transparent; color:#2997ff; border:1px solid #2997ff; }
    .tile-hero { text-align:center; padding-block:68px 52px; padding-inline:20px; margin-block-end:12px; }
    .tile-dark { background:var(--dark); color:#f5f5f7; }
    .tile-light { background:var(--light); color:var(--ink); }
    .tile-hero h1, .tile-hero h2 { font-size:clamp(34px,5.2vw,56px); line-height:1.2; font-weight:700; margin-block-end:10px; }
    .tile-hero p { font-size:clamp(17px,2.2vw,22px); line-height:1.5; margin-block-end:22px; opacity:0.86; }
    .tile-grid { display:grid; grid-template-columns:repeat(2,1fr); gap:12px; padding-inline:12px; margin-block-end:32px; }
    .sub-tile { text-align:center; padding:48px 24px; border-radius:4px; }
    .sub-tile h3 { font-size:28px; font-weight:700; margin-block-end:8px; }
    .sub-tile p { font-size:16px; margin-block-end:18px; opacity:0.85; }
    .device-art { max-width:320px; margin:28px auto 0; }
    @media (max-width:767px) { .nav-links { display:none; } .tile-grid { grid-template-columns:1fr; padding-inline:0; } .btn { min-height:44px; } }
    """,
    f"""
    <header class="nav">
      <div class="container nav-in">
        <a href="#top" style="display:inline-flex;align-items:center;gap:8px;font-weight:600;" aria-label="Apple">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M18.71 19.5c-.83 1.24-1.71 2.45-3.05 2.47-1.34.03-1.77-.79-3.29-.79-1.53 0-2 .77-3.27.82-1.31.05-2.3-1.32-3.14-2.53C4.25 17 2.94 12.45 4.7 9.39c.87-1.52 2.43-2.48 4.12-2.51 1.28-.02 2.5.87 3.29.87.78 0 2.26-1.07 3.81-.91.65.03 2.47.26 3.64 1.98-.09.06-2.17 1.28-2.15 3.81.03 3.02 2.65 4.03 2.68 4.04-.03.07-.42 1.44-1.38 2.83M15.96 6.32c.67-.81 1.12-1.94 1-3.07-.96.04-2.13.64-2.82 1.45-.61.71-1.15 1.86-1 2.97 1.07.08 2.15-.54 2.82-1.35"/></svg>
          <span data-i18n="nav_store">فروشگاه</span>
        </a>
        <ul class="nav-links">
          <li><a href="#mac">Mac</a></li>
          <li><a href="#ipad">iPad</a></li>
          <li><a href="#top">iPhone</a></li>
          <li><a href="#watch">Watch</a></li>
        </ul>
        <button type="button" id="langToggle" style="font-size:12px;padding-block:4px;padding-inline:10px;border-radius:9999px;border:1px solid var(--line);">العربية</button>
      </div>
    </header>
    <main id="top">
      <section class="tile-hero tile-dark">
        <h1>iPhone 17 Pro</h1>
        <p data-i18n="h1_sub">تیتانیوم. فوق‌العاده قدرتمند. طراحی‌شده برای هوش یکپارچه.</p>
        <div style="display:flex;justify-content:center;gap:12px;flex-wrap:wrap;">
          <a href="#mac" class="btn btn-blue" data-i18n="learn">بیشتر بدانید</a>
          <a href="#mac" class="btn btn-outline-light" data-i18n="buy">خرید آنلاین</a>
        </div>
        <div class="device-art" aria-hidden="true">
          <svg viewBox="0 0 320 120" fill="none">
            <rect x="20" y="12" width="280" height="96" rx="22" fill="#161618" stroke="#3a3a3c" stroke-width="2"/>
            <circle cx="72" cy="44" r="14" stroke="#6e6e73" stroke-width="2"/><circle cx="72" cy="78" r="14" stroke="#6e6e73" stroke-width="2"/><circle cx="106" cy="61" r="14" stroke="#6e6e73" stroke-width="2"/>
          </svg>
        </div>
      </section>

      <section class="tile-hero tile-light" id="mac">
        <h2>MacBook Air</h2>
        <p data-i18n="mac_sub">سبک در دست. بی‌رقیب در سرعت با تراشه <span class="num-ltr">M4</span>.</p>
        <div style="display:flex;justify-content:center;gap:12px;flex-wrap:wrap;">
          <a href="#ipad" class="btn btn-blue" data-i18n="learn">بیشتر بدانید</a>
          <a href="#ipad" class="btn btn-outline-blue" data-i18n="buy">خرید آنلاین</a>
        </div>
      </section>

      <section class="tile-grid">
        <article class="sub-tile tile-light" id="ipad">
          <h3>iPad Pro</h3>
          <p data-i18n="ipad_sub">باریک‌ترین محصول اپل با نمایشگر <span class="num-ltr">Ultra Retina XDR</span>.</p>
          <a href="#top" class="btn btn-blue" data-i18n="learn">بیشتر بدانید</a>
        </article>
        <article class="sub-tile tile-dark" id="watch">
          <h3>Apple Watch Series 11</h3>
          <p data-i18n="watch_sub">صفحه‌نمایش بزرگ‌تر، پایش دقیق‌تر سلامت.</p>
          <a href="#top" class="btn btn-outline-light" data-i18n="buy">خرید آنلاین</a>
        </article>
      </section>
    </main>
    """ + token_drawer("apple", [("canvas","#ffffff"),("light-tile","#f5f5f7"),("dark-tile","#000000"),("ink","#1d1d1f"),("accent","#0071e3")], "#f5f5f7", "rgba(0,0,0,0.08)", "#1d1d1f", "#6e6e73"),
    {
        "fa": {"toggle":"العربية","nav_store":"فروشگاه","h1_sub":"تیتانیوم. فوق‌العاده قدرتمند. طراحی‌شده برای هوش یکپارچه.","learn":"بیشتر بدانید","buy":"خرید آنلاین","mac_sub":"سبک در دست. بی‌رقیب در سرعت با تراشه M4.","ipad_sub":"باریک‌ترین محصول اپل با نمایشگر Ultra Retina XDR.","watch_sub":"صفحه‌نمایش بزرگ‌تر، پایش دقیق‌تر سلامت.","spec_label":"توکن‌های واقعی استخراج‌شده از brands/apple/DESIGN.md"},
        "ar": {"toggle":"فارسی","nav_store":"المتجر","h1_sub":"تيتانيوم. قوة استثنائية. مصمم للذكاء المتكامل.","learn":"اعرف المزيد","buy":"اشترِ الآن","mac_sub":"خفيف الحمل. فائق السرعة بشريحة M4.","ipad_sub":"أنحف جهاز من آبل بشاشة Ultra Retina XDR.","watch_sub":"شاشة أكبر ومتابعة أدق للصحة.","spec_label":"رموز التصميم المستخرجة من brands/apple/DESIGN.md"}
    }
)

# ------------------------------------------------------------------------------
# 5. CLAUDE — Warm tinted cream #faf9f5, #141413 ink, #cc785c terracotta accent, interactive Prompt Composer
# ------------------------------------------------------------------------------
save_brand(
    "claude",
    "Claude — دستیار هوش مصنوعی ویراستار و برنامه‌نویس (RTL)",
    """
    :root { --bg:#faf9f5; --surf:#ffffff; --warm:#e6dfd8; --ink:#141413; --sec:#3d3d3a; --mute:#6c6a64; --terra:#cc785c; --terra-hi:#a9583e; --line:rgba(20,20,19,0.1); }
    body { background:var(--bg); color:var(--ink); }
    .nav { position:sticky; inset-block-start:0; z-index:40; background:rgba(250,249,245,0.92); backdrop-filter:blur(10px); border-block-end:1px solid var(--line); }
    .nav-in { display:flex; align-items:center; justify-content:space-between; min-height:60px; gap:16px; }
    .btn { display:inline-flex; align-items:center; justify-content:center; gap:8px; border-radius:10px; font-size:14px; font-weight:500; padding-block:9px; padding-inline:16px; transition:all .15s; }
    .btn-ink { background:var(--ink); color:var(--bg); }
    .btn-terra { background:var(--terra); color:#fff; }
    .btn-terra:hover { background:var(--terra-hi); }
    .btn-soft { background:var(--surf); color:var(--ink); border:1px solid var(--line); }
    .hero { padding-block:72px 48px; text-align:center; max-width:760px; margin-inline:auto; }
    .hero h1 { font-size:clamp(32px,5vw,52px); line-height:1.25; font-weight:600; margin-block-end:14px; }
    .hero p { font-size:17px; line-height:1.75; color:var(--mute); margin-block-end:28px; }
    .composer { background:var(--surf); border:1px solid var(--line); border-radius:16px; padding:16px; text-align:start; box-shadow:0 8px 30px -14px rgba(20,20,19,0.12); }
    .composer input { width:100%; border:none; outline:none; font-family:inherit; font-size:15px; background:transparent; color:var(--ink); padding-block:8px; margin-block-end:12px; }
    .chips { display:flex; flex-wrap:wrap; gap:8px; justify-content:center; margin-block-start:18px; }
    .chip { padding-block:7px; padding-inline:14px; border-radius:9999px; border:1px solid var(--line); background:var(--surf); font-size:13px; color:var(--sec); }
    .chip:hover { border-color:var(--terra); color:var(--ink); }
    .grid-3 { display:grid; grid-template-columns:repeat(3,1fr); gap:16px; padding-block:36px 56px; }
    .card { background:var(--surf); border:1px solid var(--line); border-radius:14px; padding:24px; }
    @media (max-width:767px) { .grid-3 { grid-template-columns:1fr; } .btn { min-height:44px; } }
    """,
    f"""
    <header class="nav">
      <div class="container nav-in">
        <a href="#top" style="display:inline-flex;align-items:center;gap:9px;font-weight:600;">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#cc785c" stroke-width="2" aria-hidden="true"><path d="M12 3v18M3 12h18M5.6 5.6l12.8 12.8M18.4 5.6L5.6 18.4"/></svg>
          <span class="mono" style="font-size:15px;">Claude</span>
        </a>
        <div style="display:flex;align-items:center;gap:8px;">
          <button type="button" id="langToggle" class="btn btn-soft" style="padding-block:5px;padding-inline:12px;font-size:12px;">العربية</button>
          <a href="#cards" class="btn btn-ink" data-i18n="nav_try">شروع گفتگو</a>
        </div>
      </div>
    </header>
    <main id="top" class="container">
      <section class="hero">
        <h1 data-i18n="h1">امروز روی چه فکری کار کنیم؟</h1>
        <p data-i18n="p">دستیار هوش مصنوعی دقیق، ایمن و همراه برای نگارش عمیق، کدنویسی و تحلیل اسناد طولانی.</p>
        <div class="composer">
          <input type="text" id="promptInput" placeholder="مثلاً: یک سیستم طراحی راست‌به‌چپ برای اپ فین‌تک پیشنهاد بده..." />
          <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;">
            <span class="mono" style="font-size:12px;color:var(--mute);">Claude Sonnet · Extended Thinking</span>
            <button type="button" id="sendPrompt" class="btn btn-terra" data-i18n="send">ارسال</button>
          </div>
          <div id="promptReply" style="display:none;margin-block-start:12px;padding-block-start:12px;border-block-start:1px solid var(--line);font-size:14px;color:var(--sec);"></div>
        </div>
        <div class="chips">
          <button type="button" class="chip" data-fill="تحلیل معماری یک سیستم RTL" data-i18n="ch1">تحلیل معماری RTL</button>
          <button type="button" class="chip" data-fill="بازنویسی حرفه‌ای ایمیل رسمی" data-i18n="ch2">بازنویسی ایمیل رسمی</button>
          <button type="button" class="chip" data-fill="دیباگ کد TypeScript" data-i18n="ch3">دیباگ TypeScript</button>
        </div>
      </section>

      <section class="grid-3" id="cards">
        <article class="card"><h2 style="font-size:18px;margin-block-end:8px;" data-i18n="c1_t">آرتیفکت‌های زنده</h2><p style="font-size:14px;line-height:1.75;color:var(--mute);" data-i18n="c1_d">کد، نمودار و اسناد تعاملی را کنار گفتگو بسازید و هم‌زمان ویرایش کنید.</p></article>
        <article class="card"><h2 style="font-size:18px;margin-block-end:8px;" data-i18n="c2_t">پروژه‌های اختصاصی</h2><p style="font-size:14px;line-height:1.75;color:var(--mute);" data-i18n="c2_d">مستندات و پایگاه دانش تیم را در یک فضای مشترک با حافظه منسجم نگه دارید.</p></article>
        <article class="card"><h2 style="font-size:18px;margin-block-end:8px;" data-i18n="c3_t">حریم خصوصی سازمانی</h2><p style="font-size:14px;line-height:1.75;color:var(--mute);" data-i18n="c3_d">داده‌های کاری شما به صورت پیش‌فرض برای آموزش مدل‌های عمومی استفاده نمی‌شود.</p></article>
      </section>
    </main>
    """ + token_drawer("claude", [("canvas","#faf9f5"),("warm","#e6dfd8"),("ink","#141413"),("accent","#cc785c"),("muted","#6c6a64")], "#ffffff", "rgba(20,20,19,0.1)", "#141413", "#6c6a64"),
    {
        "fa": {"toggle":"العربية","nav_try":"شروع گفتگو","h1":"امروز روی چه فکری کار کنیم؟","p":"دستیار هوش مصنوعی دقیق، ایمن و همراه برای نگارش عمیق، کدنویسی و تحلیل اسناد طولانی.","send":"ارسال","ch1":"تحلیل معماری RTL","ch2":"بازنویسی ایمیل رسمی","ch3":"دیباگ TypeScript","c1_t":"آرتیفکت‌های زنده","c1_d":"کد، نمودار و اسناد تعاملی را کنار گفتگو بسازید و هم‌زمان ویرایش کنید.","c2_t":"پروژه‌های اختصاصی","c2_d":"مستندات و پایگاه دانش تیم را در یک فضای مشترک با حافظه منسجم نگه دارید.","c3_t":"حریم خصوصی سازمانی","c3_d":"داده‌های کاری شما به صورت پیش‌فرض برای آموزش مدل‌های عمومی استفاده نمی‌شود.","spec_label":"توکن‌های واقعی استخراج‌شده از brands/claude/DESIGN.md"},
        "ar": {"toggle":"فارسی","nav_try":"ابدأ المحادثة","h1":"بمَ نفكر اليوم؟","p":"مساعد ذكاء اصطناعي دقيق وآمن للكتابة العميقة والبرمجة وتحليل المستندات الطويلة.","send":"إرسال","ch1":"تحليل معمارية RTL","ch2":"صياغة بريد رسمي","ch3":"تصحيح TypeScript","c1_t":"عناصر تفاعلية مباشرة","c1_d":"أنشئ الشيفرة والرسوم والمستندات بجانب المحادثة وحررها فوراً.","c2_t":"مشاريع مخصصة","c2_d":"اجمع مستندات فريقك ومعارفه في مساحة عمل مترابطة.","c3_t":"خصوصية المؤسسات","c3_d":"لا تُستخدم بيانات عملك افتراضياً لتدريب النماذج العامة.","spec_label":"رموز التصميم المستخرجة من brands/claude/DESIGN.md"}
    },
    extra_js="""
      var inp = document.getElementById("promptInput");
      var sBtn = document.getElementById("sendPrompt");
      var rep = document.getElementById("promptReply");
      var chips = document.querySelectorAll("[data-fill]");
      for (var c = 0; c < chips.length; c++) {
        chips[c].addEventListener("click", function () { if (inp) inp.value = this.getAttribute("data-fill"); });
      }
      if (sBtn && rep && inp) sBtn.addEventListener("click", function () {
        rep.style.display = "block";
        rep.textContent = "پاسخ شبیه‌سازی‌شده: «" + (inp.value || "پیشنهاد معماری RTL") + "» با توکن‌های گرم Claude آماده شد.";
      });
    """
)

# ------------------------------------------------------------------------------
# 6. ANTHROPIC — Printed research journal on warm ivory paper (#faf9f5 / #f5f4ed / #e8e6dc), #141413 ink
# ------------------------------------------------------------------------------
save_brand(
    "anthropic",
    "Anthropic — پژوهش و ایمنی هوش مصنوعی (RTL)",
    """
    :root { --bg:#faf9f5; --paper:#f5f4ed; --sand:#e8e6dc; --line:#dedcd1; --ink:#141413; --sec:#30302e; --mute:#5e5d59; }
    body { background:var(--bg); color:var(--ink); }
    .nav { border-block-end:1px solid var(--line); background:var(--bg); }
    .nav-in { display:flex; align-items:center; justify-content:space-between; min-height:64px; gap:16px; }
    .nav-links { display:flex; gap:24px; list-style:none; font-size:14px; color:var(--sec); }
    .btn { display:inline-flex; align-items:center; justify-content:center; border-radius:9999px; font-size:14px; padding-block:9px; padding-inline:18px; }
    .btn-ink { background:var(--ink); color:var(--bg); }
    .btn-line { border:1px solid var(--line); color:var(--ink); background:var(--paper); }
    .hero { padding-block:72px 56px; border-block-end:1px solid var(--line); }
    .hero h1 { font-size:clamp(34px,5.2vw,58px); line-height:1.25; font-weight:500; max-width:820px; margin-block-end:20px; }
    .hero p { font-size:18px; line-height:1.85; color:var(--sec); max-width:640px; margin-block-end:28px; }
    .journal-list { padding-block:48px; }
    .j-row { display:grid; grid-template-columns:140px 1fr 120px; gap:20px; align-items:baseline; padding-block:20px; border-block-end:1px solid var(--line); }
    .j-row:first-child { border-block-start:1px solid var(--line); }
    .manifesto { background:var(--paper); border:1px solid var(--line); border-radius:12px; padding:36px; margin-block-end:44px; }
    @media (max-width:767px) { .nav-links { display:none; } .j-row { grid-template-columns:1fr; gap:6px; } .btn { min-height:44px; } }
    """,
    f"""
    <header class="nav">
      <div class="container nav-in">
        <a href="#top" class="mono" style="font-size:15px;letter-spacing:1.4px;font-weight:600;">ANTHROPIC</a>
        <ul class="nav-links">
          <li><a href="#research" data-i18n="nav_r">پژوهش</a></li>
          <li><a href="#manifesto" data-i18n="nav_c">تعهدات</a></li>
          <li><a href="#research" data-i18n="nav_n">اخبار</a></li>
        </ul>
        <div style="display:flex;gap:8px;align-items:center;">
          <button type="button" id="langToggle" class="btn btn-line" style="padding-block:5px;padding-inline:12px;font-size:12px;">العربية</button>
          <a href="#research" class="btn btn-ink" data-i18n="nav_cta">آزمایش Claude</a>
        </div>
      </div>
    </header>
    <main id="top" class="container">
      <section class="hero">
        <span class="mono" style="font-size:12px;color:var(--mute);margin-block-end:14px;">AI RESEARCH &amp; SAFETY</span>
        <h1 data-i18n="h1">پژوهش و محصولات هوش مصنوعی با محوریت ایمنی انسان.</h1>
        <p data-i18n="p">ما سیستم‌های هوش مصنوعی قابل اتکا، قابل تفسیر و هدایت‌پذیر می‌سازیم و هم‌زمان پیامدهای علمی و اجتماعی آن‌ها را مطالعه می‌کنیم.</p>
        <div style="display:flex;gap:12px;flex-wrap:wrap;">
          <a href="#research" class="btn btn-ink" data-i18n="cta1">مطالعه مقالات پژوهشی</a>
          <a href="#manifesto" class="btn btn-line" data-i18n="cta2">منشور ایمنی مسئولانه</a>
        </div>
      </section>

      <section class="journal-list" id="research">
        <div style="display:flex;justify-content:space-between;align-items:baseline;margin-block-end:20px;">
          <h2 style="font-size:24px;font-weight:500;" data-i18n="res_h2">آخرین پژوهش‌ها</h2>
          <span class="mono" style="font-size:12px;color:var(--mute);">JOURNAL INDEX</span>
        </div>
        <article class="j-row">
          <span class="mono" style="font-size:12px;color:var(--mute);">INTERPRETABILITY</span>
          <h3 style="font-size:18px;font-weight:500;" data-i18n="r1">ردیابی مدارهای تفکر در مدل‌های زبانی بزرگ</h3>
          <span class="mono" style="font-size:12px;color:var(--mute);">2026</span>
        </article>
        <article class="j-row">
          <span class="mono" style="font-size:12px;color:var(--mute);">ALIGNMENT</span>
          <h3 style="font-size:18px;font-weight:500;" data-i18n="r2">هوش مصنوعی قانون‌مند و ارزیابی خودکار ایمنی</h3>
          <span class="mono" style="font-size:12px;color:var(--mute);">2026</span>
        </article>
        <article class="j-row">
          <span class="mono" style="font-size:12px;color:var(--mute);">POLICY</span>
          <h3 style="font-size:18px;font-weight:500;" data-i18n="r3">چارچوب مقیاس‌پذیری مسئولانه برای مدل‌های پیشرو</h3>
          <span class="mono" style="font-size:12px;color:var(--mute);">2026</span>
        </article>
      </section>

      <section class="manifesto" id="manifesto">
        <span class="mono" style="font-size:12px;color:var(--mute);margin-block-end:10px;">OUR APPROACH</span>
        <h2 style="font-size:24px;font-weight:500;margin-block-end:10px;" data-i18n="m_t">شفافیت علمی به‌جای جعبه سیاه</h2>
        <p style="font-size:15px;line-height:1.85;color:var(--sec);" data-i18n="m_p">هر نسل جدید مدل پیش از انتشار عمومی تحت ارزیابی‌های مستقل ایمنی، سوگیری و پایداری قرار می‌گیرد تا پژوهش و مهندسی پا‌به‌پای هم حرکت کنند.</p>
      </section>
    </main>
    """ + token_drawer("anthropic", [("canvas","#faf9f5"),("paper","#f5f4ed"),("sand","#e8e6dc"),("hairline","#dedcd1"),("ink","#141413")], "#f5f4ed", "#dedcd1", "#141413", "#5e5d59"),
    {
        "fa": {"toggle":"العربية","nav_r":"پژوهش","nav_c":"تعهدات","nav_n":"اخبار","nav_cta":"آزمایش Claude","h1":"پژوهش و محصولات هوش مصنوعی با محوریت ایمنی انسان.","p":"ما سیستم‌های هوش مصنوعی قابل اتکا، قابل تفسیر و هدایت‌پذیر می‌سازیم و هم‌زمان پیامدهای علمی و اجتماعی آن‌ها را مطالعه می‌کنیم.","cta1":"مطالعه مقالات پژوهشی","cta2":"منشور ایمنی مسئولانه","res_h2":"آخرین پژوهش‌ها","r1":"ردیابی مدارهای تفکر در مدل‌های زبانی بزرگ","r2":"هوش مصنوعی قانون‌مند و ارزیابی خودکار ایمنی","r3":"چارچوب مقیاس‌پذیری مسئولانه برای مدل‌های پیشرو","m_t":"شفافیت علمی به‌جای جعبه سیاه","m_p":"هر نسل جدید مدل پیش از انتشار عمومی تحت ارزیابی‌های مستقل ایمنی، سوگیری و پایداری قرار می‌گیرد تا پژوهش و مهندسی پا‌به‌پای هم حرکت کنند.","spec_label":"توکن‌های واقعی استخراج‌شده از brands/anthropic/DESIGN.md"},
        "ar": {"toggle":"فارسی","nav_r":"الأبحاث","nav_c":"الالتزامات","nav_n":"الأخبار","nav_cta":"جرّب Claude","h1":"أبحاث ومنتجات ذكاء اصطناعي تضع سلامة الإنسان في الصميم.","p":"نبني أنظمة ذكاء اصطناعي موثوقة وقابلة للتفسير والتوجيه، وندرس آثارها العلمية والمجتمعية.","cta1":"قراءة الأوراق البحثية","cta2":"ميثاق التوسع المسؤول","res_h2":"أحدث الأبحاث","r1":"تتبع دوائر التفكير داخل النماذج اللغوية الكبيرة","r2":"الذكاء الاصطناعي الدستوري والتقييم التلقائي للسلامة","r3":"إطار التوسع المسؤول للنماذج المتقدمة","m_t":"الشفافية العلمية بدلاً من الصندوق الأسود","m_p":"يخضع كل جيل جديد لتقييمات سلامة مستقلة قبل الإطلاق العام لضمان توازن البحث والهندسة.","spec_label":"رموز التصميم المستخرجة من brands/anthropic/DESIGN.md"}
    }
)

# ------------------------------------------------------------------------------
# 7. NOTION — Clean #ffffff workspace canvas, #0075de blue + #5645d4 AI purple, interactive Block Checklist Workspace
# ------------------------------------------------------------------------------
save_brand(
    "notion",
    "Notion — فضای کاری یکپارچه اسناد و دانش (RTL)",
    """
    :root { --bg:#ffffff; --surf:#f7f7f5; --ink:#191919; --sec:#4d4d4d; --mute:#787774; --blue:#0075de; --purple:#5645d4; --line:rgba(25,25,25,0.1); }
    body { background:var(--bg); color:var(--ink); }
    .nav { position:sticky; inset-block-start:0; z-index:40; background:rgba(255,255,255,0.94); border-block-end:1px solid var(--line); }
    .nav-in { display:flex; align-items:center; justify-content:space-between; min-height:58px; gap:16px; }
    .btn { display:inline-flex; align-items:center; justify-content:center; border-radius:8px; font-size:14px; font-weight:500; padding-block:8px; padding-inline:15px; }
    .btn-blue { background:var(--blue); color:#fff; }
    .btn-line { border:1px solid var(--line); background:#fff; color:var(--ink); }
    .hero { padding-block:60px 44px; text-align:center; }
    .hero h1 { font-size:clamp(34px,5.2vw,58px); line-height:1.22; font-weight:700; max-width:740px; margin-inline:auto; margin-block-end:16px; }
    .hero p { font-size:17px; line-height:1.75; color:var(--sec); max-width:560px; margin-inline:auto; margin-block-end:26px; }
    .workspace { background:#fff; border:1px solid var(--line); border-radius:14px; overflow:hidden; text-align:start; box-shadow:0 14px 40px -20px rgba(0,0,0,0.16); margin-block-start:32px; }
    .ws-grid { display:grid; grid-template-columns:220px 1fr; }
    .ws-side { background:var(--surf); border-inline-end:1px solid var(--line); padding:18px; font-size:13px; color:var(--sec); display:flex; flex-direction:column; gap:10px; }
    .ws-main { padding:28px; }
    .todo-item { display:flex; align-items:center; gap:10px; padding-block:8px; cursor:pointer; font-size:15px; }
    .todo-box { width:18px; height:18px; border-radius:4px; border:1.5px solid var(--mute); display:inline-flex; align-items:center; justify-content:center; flex-shrink:0; }
    .todo-item.done .todo-box { background:var(--blue); border-color:var(--blue); color:#fff; }
    .todo-item.done span:last-child { text-decoration:line-through; color:var(--mute); }
    .tag { font-size:12px; padding-block:3px; padding-inline:10px; border-radius:6px; background:rgba(86,69,212,0.1); color:var(--purple); display:inline-block; }
    @media (max-width:767px) { .ws-grid { grid-template-columns:1fr; } .ws-side { border-inline-end:none; border-block-end:1px solid var(--line); } .btn { min-height:44px; } }
    """,
    f"""
    <header class="nav">
      <div class="container nav-in">
        <a href="#top" style="display:inline-flex;align-items:center;gap:8px;font-weight:700;">
          <span style="width:24px;height:24px;border:1.5px solid var(--ink);border-radius:4px;display:inline-flex;align-items:center;justify-content:center;font-family:serif;">N</span>
          <span>Notion</span>
        </a>
        <div style="display:flex;gap:8px;align-items:center;">
          <button type="button" id="langToggle" class="btn btn-line" style="padding-block:5px;padding-inline:12px;font-size:12px;">العربية</button>
          <a href="#ws" class="btn btn-blue" data-i18n="nav_cta">دریافت رایگان Notion</a>
        </div>
      </div>
    </header>
    <main id="top" class="container">
      <section class="hero">
        <span class="tag" style="margin-block-end:14px;" data-i18n="eyebrow">فضای کاری هوش مصنوعی · اسناد · ویکی · پروژه‌ها</span>
        <h1 data-i18n="h1">فضای کاری یکپارچه برای فکر کردن، نوشتن و اجرا.</h1>
        <p data-i18n="p">اسناد تیمی، پایگاه دانش و برد پروژه‌ها را در یک محیط ماژولار و سریع کنار هم بیاورید.</p>
        <div style="display:flex;justify-content:center;gap:12px;flex-wrap:wrap;">
          <a href="#ws" class="btn btn-blue" data-i18n="nav_cta">دریافت رایگان Notion</a>
          <a href="#ws" class="btn btn-line" data-i18n="cta2">درخواست دمو تیمی</a>
        </div>

        <div class="workspace" id="ws">
          <div class="ws-grid">
            <aside class="ws-side">
              <strong style="color:var(--ink);" data-i18n="side_h">فضای تیم محصول</strong>
              <span data-i18n="side_1">پایگاه دانش فنی</span>
              <span data-i18n="side_2">نقشه راه فصل بهار</span>
              <span data-i18n="side_3">یادداشت‌های جلسه</span>
            </aside>
            <div class="ws-main">
              <h2 style="font-size:24px;margin-block-end:14px;" data-i18n="doc_h">چک‌لیست انتشار نسخه ۲.۰</h2>
              <div class="todo-item done" data-todo><span class="todo-box">✓</span><span data-i18n="t1">نهایی‌سازی توکن‌های راست‌به‌چپ و تایپوگرافی</span></div>
              <div class="todo-item" data-todo><span class="todo-box"></span><span data-i18n="t2">بازبینی مستندات API با تیم مهندسی</span></div>
              <div class="todo-item" data-todo><span class="todo-box"></span><span data-i18n="t3">انتشار صفحه نمایشگاه روی گیت‌هاب پیجز</span></div>
            </div>
          </div>
        </div>
      </section>
    </main>
    """ + token_drawer("notion", [("canvas","#ffffff"),("surface","#f7f7f5"),("ink","#191919"),("blue","#0075de"),("ai-purple","#5645d4")], "#f7f7f5", "rgba(25,25,25,0.1)", "#191919", "#787774"),
    {
        "fa": {"toggle":"العربية","nav_cta":"دریافت رایگان Notion","eyebrow":"فضای کاری هوش مصنوعی · اسناد · ویکی · پروژه‌ها","h1":"فضای کاری یکپارچه برای فکر کردن، نوشتن و اجرا.","p":"اسناد تیمی، پایگاه دانش و برد پروژه‌ها را در یک محیط ماژولار و سریع کنار هم بیاورید.","cta2":"درخواست دمو تیمی","side_h":"فضای تیم محصول","side_1":"پایگاه دانش فنی","side_2":"نقشه راه فصل بهار","side_3":"یادداشت‌های جلسه","doc_h":"چک‌لیست انتشار نسخه ۲.۰","t1":"نهایی‌سازی توکن‌های راست‌به‌چپ و تایپوگرافی","t2":"بازبینی مستندات API با تیم مهندسی","t3":"انتشار صفحه نمایشگاه روی گیت‌هاب پیجز","spec_label":"توکن‌های واقعی استخراج‌شده از brands/notion/DESIGN.md"},
        "ar": {"toggle":"فارسی","nav_cta":"احصل على Notion مجاناً","eyebrow":"مساحة عمل ذكية · مستندات · ويكي · مشاريع","h1":"مساحة العمل المتكاملة للتفكير والكتابة والتنفيذ.","p":"اجمع مستندات فريقك وقاعدة المعرفة ولوحات المشاريع في بيئة واحدة مرنة وسريعة.","cta2":"طلب عرض للفريق","side_h":"مساحة فريق المنتج","side_1":"قاعدة المعرفة التقنية","side_2":"خريطة طريق الربيع","side_3":"ملاحظات الاجتماعات","doc_h":"قائمة إطلاق الإصدار ٢.٠","t1":"اعتماد رموز RTL والطباعة العربية","t2":"مراجعة توثيق API مع الفريق الهندسي","t3":"نشر صفحة المعرض على GitHub Pages","spec_label":"رموز التصميم المستخرجة من brands/notion/DESIGN.md"}
    },
    extra_js="""
      var todos = document.querySelectorAll("[data-todo]");
      for (var t = 0; t < todos.length; t++) {
        todos[t].addEventListener("click", function () {
          this.classList.toggle("done");
          var box = this.querySelector(".todo-box");
          if (box) box.textContent = this.classList.contains("done") ? "✓" : "";
        });
      }
    """
)
