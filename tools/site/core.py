# Shared shell for every page of lightbrowser.net: head (SEO, hreflang, Open Graph,
# JSON-LD), header with nav + language + theme + Download, footer columns.
# Pages live in tools/site/pages/*.py; tools/site/build.py renders them all.
import json, os, html as _html

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SITE = "https://lightbrowser.net"
GH = "https://github.com/ddatunashvili/light_browser/releases/latest"
REPO_URL = "https://github.com/ddatunashvili/light_browser"
ISSUES = REPO_URL + "/issues"
MAIL = "contact@404friends.ge"
V = "20"   # asset cache version

def esc(s): return _html.escape(s, quote=True)

# slug -> labels (EN, KA, RU). The slug is the URL path below / (EN), /ka/ (KA) and /ru/ (RU).
LANGS = ("en", "ka", "ru")   # English is the main language (x-default)
PAGES = {
    "":               ("Home", "მთავარი", "Главная"),
    "features/":      ("Features", "შესაძლებლობები", "Возможности"),
    "time-machine/":  ("Time Machine", "დროის მანქანა", "Машина времени"),
    "ram-battle/":    ("RAM Battle", "RAM-ის ბრძოლა", "Битва за память"),
    "documents/":     ("Documents", "დოკუმენტები", "Документы"),
    "georgian/":      ("Georgian translation", "ქართულად თარგმნა", "Перевод на грузинский"),
    "blog/":          ("Blog", "ბლოგი", "Блог"),
    "ai/":            ("AI agents", "AI აგენტები", "ИИ-агенты"),
    "performance/":   ("Performance", "წარმადობა", "Производительность"),
    "architecture/":  ("How it works", "როგორ მუშაობს", "Как это устроено"),
    "compare/":       ("Compare", "შედარება", "Сравнение"),
    "trends/":        ("Trends", "ტენდენციები", "Тренды"),
    "privacy/":       ("Privacy", "კონფიდენციალურობა", "Конфиденциальность"),
    "download/":      ("Download", "ჩამოტვირთვა", "Скачать"),
    "releases/":      ("Release notes", "ვერსიები", "Версии"),
    "security/":      ("Security", "უსაფრთხოება", "Безопасность"),
    "help/":          ("Help & FAQ", "დახმარება", "Помощь и FAQ"),
    "about/":         ("About", "ჩვენ შესახებ", "О нас"),
    "press/":         ("Press kit", "მედიისთვის", "Для прессы"),
    "legal/privacy/": ("Privacy policy", "კონფიდენციალურობის პოლიტიკა", "Политика конфиденциальности"),
    "legal/terms/":   ("Terms of use", "გამოყენების პირობები", "Условия использования"),
    "legal/accessibility/": ("Accessibility", "ხელმისაწვდომობა", "Доступность"),
    "legal/notices/": ("Open-source notices", "ღია კოდის ლიცენზიები", "Лицензии открытого ПО"),
}
# Short Georgian labels for the top bar (full labels stay in the footer and titles).
NAV_SHORT = {"ka": {"features/": "ფუნქციები", "ai/": "AI აგენტები", "performance/": "სიჩქარე", "architecture/": "როგორ მუშაობს", "privacy/": "დაცვა", "help/": "დახმარება", "compare/": "შედარება", "trends/": "ტრენდები"},
             "ru": {"performance/": "Скорость", "architecture/": "Устройство", "privacy/": "Приватность"}}
NAV = ["features/", "ai/", "performance/", "compare/", "privacy/", "blog/"]
FOOT = {
    "en": [("Features", ["features/", "time-machine/", "ram-battle/", "documents/", "georgian/", "ai/"]),
           ("Product", ["performance/", "compare/", "trends/", "architecture/", "download/", "releases/"]),
           ("Trust", ["privacy/", "security/", "legal/privacy/", "legal/terms/", "legal/accessibility/", "legal/notices/"]),
           ("Resources", ["blog/", "help/", "press/", ("Releases on GitHub", REPO_URL + "/releases"), ("Report a bug", ISSUES)]),
           ("Company", ["about/", ("Contact", "mailto:" + MAIL), ("404 Friends", "https://404friends.ge")])],
    "ka": [("შესაძლებლობები", ["features/", "time-machine/", "ram-battle/", "documents/", "georgian/", "ai/"]),
           ("პროდუქტი", ["performance/", "compare/", "trends/", "architecture/", "download/", "releases/"]),
           ("ნდობა", ["privacy/", "security/", "legal/privacy/", "legal/terms/", "legal/accessibility/", "legal/notices/"]),
           ("რესურსები", ["blog/", "help/", "press/", ("ვერსიები GitHub-ზე", REPO_URL + "/releases"), ("ხარვეზის შეტყობინება", ISSUES)]),
           ("კომპანია", ["about/", ("კონტაქტი", "mailto:" + MAIL), ("404 Friends", "https://404friends.ge")])],
    "ru": [("Возможности", ["features/", "time-machine/", "ram-battle/", "documents/", "georgian/", "ai/"]),
           ("Продукт", ["performance/", "compare/", "trends/", "architecture/", "download/", "releases/"]),
           ("Доверие", ["privacy/", "security/", "legal/privacy/", "legal/terms/", "legal/accessibility/", "legal/notices/"]),
           ("Ресурсы", ["blog/", "help/", "press/", ("Версии на GitHub", REPO_URL + "/releases"), ("Сообщить об ошибке", ISSUES)]),
           ("Компания", ["about/", ("Связаться", "mailto:" + MAIL), ("404 Friends", "https://404friends.ge")])],
}
T = {
    "en": dict(skip="Skip to content", theme="Switch theme", menu="Menu", dl="Download", home="Home",
               tagline="A light, private browser for Windows and Linux.",
               bottom=f"© 2026 404 Friends · Tbilisi, Georgia · Free, with no ads of its own",
               nosite="This website sets no cookies and runs no analytics or trackers.", lang_name="English"),
    "ka": dict(skip="მთავარ ნაწილზე გადასვლა", theme="თემის შეცვლა", menu="მენიუ", dl="ჩამოტვირთვა", home="მთავარი",
               tagline="მსუბუქი და დაცული ბრაუზერი Windows-ისა და Linux-ისთვის.",
               bottom=f"© 2026 404 Friends · თბილისი, საქართველო · უფასოა და საკუთარ რეკლამას არ აჩვენებს",
               nosite="ეს საიტი არ იყენებს cookie-ებს, ანალიტიკას და ტრეკერებს.", lang_name="ქართული"),
    "ru": dict(skip="Перейти к содержанию", theme="Сменить тему", menu="Меню", dl="Скачать", home="Главная",
               tagline="Лёгкий и приватный браузер для Windows и Linux.",
               bottom=f"© 2026 404 Friends · Тбилиси, Грузия · Бесплатно и без собственной рекламы",
               nosite="Этот сайт не использует cookie, аналитику и трекеры.", lang_name="Русский"),
}
SHORT = {"en": "EN", "ka": "ქარ", "ru": "RU"}
LOCALE = {"en": "en_US", "ka": "ka_GE", "ru": "ru_RU"}

def href(slug, lang):
    """Site path for a slug in a language ('' slug = home)."""
    return ("/" if lang == "en" else f"/{lang}/") + slug

def label(slug, lang): return PAGES[slug][LANGS.index(lang)]

ICON = {
    "dl": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12"/><path d="m7 10 5 5 5-5"/><path d="M4 19h16"/></svg>',
    "win": '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 5.5 11 4.4v7.1H3zm0 13 8 1.1v-7H3zm9 1.2L22 21v-8.4h-10zm0-15.4v7.2h10V3z"/></svg>',
    "tux": '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2c-2.6 0-4 2-4 4.6 0 1.4-.6 2.3-1.4 3.5C5.4 11.9 4 13.8 4 16c0 .6.1 1.1.3 1.6-.8.4-1.3 1-1.3 1.7 0 1 1.1 1.7 2.5 1.7.9 0 1.7-.3 2.2-.8.9.5 2.1.8 3.3.8h2c1.2 0 2.4-.3 3.3-.8.5.5 1.3.8 2.2.8 1.4 0 2.5-.7 2.5-1.7 0-.7-.5-1.3-1.3-1.7.2-.5.3-1 .3-1.6 0-2.2-1.4-4.1-2.6-5.9C16.6 8.9 16 8 16 6.6 16 4 14.6 2 12 2z"/></svg>',
    "check": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>',
    "arrow": '<span aria-hidden="true">→</span>',
    "gh": '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-3.2 19.5c.5.1.7-.2.7-.5v-1.7c-2.8.6-3.4-1.3-3.4-1.3-.4-1.2-1.1-1.5-1.1-1.5-.9-.6.1-.6.1-.6 1 .1 1.5 1 1.5 1 .9 1.5 2.3 1.1 2.9.8.1-.6.3-1.1.6-1.3-2.2-.3-4.6-1.1-4.6-5 0-1.1.4-2 1-2.7-.1-.3-.4-1.3.1-2.7 0 0 .8-.3 2.8 1a9.6 9.6 0 0 1 5 0c1.9-1.3 2.8-1 2.8-1 .5 1.4.2 2.4.1 2.7.6.7 1 1.6 1 2.7 0 3.9-2.4 4.7-4.6 5 .4.3.7.9.7 1.9v2.8c0 .3.2.6.7.5A10 10 0 0 0 12 2z"/></svg>',
}

ORG = {"@type": "Organization", "@id": SITE + "/#org", "name": "404 Friends", "url": "https://404friends.ge",
       "logo": SITE + "/404friends.png", "email": MAIL,
       "address": {"@type": "PostalAddress", "addressLocality": "Tbilisi", "addressCountry": "GE"}}
APP = {"@type": "SoftwareApplication", "@id": SITE + "/#app", "name": "Light Browser", "applicationCategory": "BrowserApplication",
       "operatingSystem": "Windows 10, Windows 11, Linux", "url": SITE + "/", "image": SITE + "/logo.png",
       "screenshot": SITE + "/img/hero.jpg", "downloadUrl": GH + "/download/LightBrowser-Setup.exe",
       "softwareHelp": SITE + "/help/", "releaseNotes": SITE + "/releases/",
       "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
       "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"}}

def head(lang, slug, title, desc, extra_ld=None, og_image="/og-image.png", noindex=False):
    url = SITE + href(slug, lang)
    en = SITE + href(slug, "en")
    alts = "\n".join(f'  <link rel="alternate" hreflang="{l}" href="{SITE + href(slug, l)}">' for l in LANGS)
    oalt = "\n".join(f'  <meta property="og:locale:alternate" content="{LOCALE[l]}">' for l in LANGS if l != lang)
    graph = [ORG, {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "Light Browser", "publisher": {"@id": SITE + "/#org"}, "inLanguage": list(LANGS)}]
    if slug in ("", "download/"): graph.append(APP)
    if slug:
        crumbs = [{"@type": "ListItem", "position": 1, "name": "Light Browser", "item": SITE + href("", lang)}]
        parts = slug.strip("/").split("/")
        if len(parts) > 1 and parts[0] + "/" not in PAGES:   # e.g. legal/privacy/
            pass
        if slug.startswith("blog/") and slug != "blog/":
            crumbs.append({"@type": "ListItem", "position": 2, "name": label("blog/", lang), "item": SITE + href("blog/", lang)})
        crumbs.append({"@type": "ListItem", "position": len(crumbs) + 1, "name": label(slug, lang), "item": url})
        graph.append({"@type": "WebPage", "@id": url, "url": url, "name": title, "inLanguage": lang,
                      "isPartOf": {"@id": SITE + "/#site"}, "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": crumbs}})
    if extra_ld: graph.extend(extra_ld)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    loc = LOCALE[lang]
    img = SITE + og_image
    return f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}">
  <meta name="author" content="404 Friends">
  <meta name="robots" content="{"noindex" if noindex else "index, follow, max-image-preview:large"}">
  <meta name="color-scheme" content="dark light">
  <meta name="theme-color" content="#101114" media="(prefers-color-scheme: dark)">
  <meta name="theme-color" content="#f5f5f3" media="(prefers-color-scheme: light)">
  <link rel="canonical" href="{url}">
{alts}
  <link rel="alternate" hreflang="x-default" href="{en}">
  <meta property="og:type" content="{"article" if slug.startswith("blog/") and slug != "blog/" else "website"}">
  <meta property="og:url" content="{url}">
  <meta property="og:site_name" content="Light Browser">
  <meta property="og:locale" content="{loc}">
{oalt}
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:image" content="{img}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(desc)}">
  <meta name="twitter:image" content="{img}">
  <link rel="alternate" type="application/rss+xml" title="{label("blog/", lang)} | Light Browser" href="{href("blog/", lang)}feed.xml">
  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" href="/logo.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="/logo.png">
  <link rel="preload" href="/fonts/Geist-Variable.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/style.css?v={V}">
  <link rel="stylesheet" href="/site.css?v={V}">
  <script type="application/ld+json">
{ld}
  </script>
</head>
'''

def header(lang, slug):
    t = T[lang]
    links = "\n".join(
        f'        <a href="{href(s, lang)}"{" aria-current=\"page\"" if s == slug or (s == "blog/" and slug.startswith("blog/")) else ""}>{NAV_SHORT.get(lang, {}).get(s, label(s, lang))}</a>' for s in NAV)
    lang_a = '<span class="langs">' + "".join(
        f'<a class="lang" href="{href(slug, o)}" lang="{o}" hreflang="{o}" title="{T[o]["lang_name"]}">{SHORT[o]}</a>' for o in LANGS if o != lang) + "</span>"
    return f'''<body>
  <a class="skip" href="#main">{t["skip"]}</a>
  <header class="top">
    <a class="brand" href="{href("", lang)}"><img src="/logo.svg" alt="" width="26" height="26"> Light Browser</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="{t["menu"]}"><span></span><span></span></button>
    <nav id="site-nav">
      <div class="nav-links">
{links}
      </div>
      <div class="nav-tools">
        {lang_a}
        <button id="theme-toggle" class="theme-btn" type="button" title="{t["theme"]}" aria-label="{t["theme"]}">
          <svg class="ico-sun" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M19.1 4.9l-1.4 1.4M6.3 17.7l-1.4 1.4"/></svg>
          <svg class="ico-moon" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8Z"/></svg>
        </button>
        <a class="btn primary nav-dl" href="{href("download/", lang)}"{" aria-current=\"page\"" if slug == "download/" else ""}>{t["dl"]}</a>
      </div>
    </nav>
  </header>
'''

def footer(lang, slug):
    t = T[lang]
    cols = []
    for title, items in FOOT[lang]:
        lis = []
        for it in items:
            if isinstance(it, tuple):
                ext = it[1].startswith("http")
                lis.append(f'<li><a href="{it[1]}"{" target=\"_blank\" rel=\"noopener\"" if ext else ""}>{it[0]}</a></li>')
            else:
                lis.append(f'<li><a href="{href(it, lang)}"{" aria-current=\"page\"" if it == slug else ""}>{label(it, lang)}</a></li>')
        cols.append(f'      <div class="fcol"><h2>{title}</h2><ul>{"".join(lis)}</ul></div>')
    return f'''
  <footer class="site-foot">
    <div class="foot-top">
      <div class="foot-brand">
        <a class="brand" href="{href("", lang)}"><img src="/logo.svg" alt="" width="26" height="26"> Light Browser</a>
        <p>{t["tagline"]}</p>
        <a class="madeby" href="https://404friends.ge" target="_blank" rel="noopener">
          <img src="/404friends.png" alt="" width="30" height="30">
          <span>{ {"en": "Made by", "ka": "ქმნის", "ru": "Создано"}[lang] } <b>404 Friends</b><small>404friends.ge</small></span>
        </a>
      </div>
{chr(10).join(cols)}
    </div>
    <div class="foot-bottom">
      <p>{t["bottom"]}</p>
      <p class="foot-note">{t["nosite"]}</p>
      <p class="foot-langs">{" · ".join(f'<a href="{href(slug, o)}" lang="{o}" hreflang="{o}">{T[o]["lang_name"]}</a>' for o in LANGS if o != lang)}</p>
    </div>
  </footer>

  <script src="/app.js?v={V}"></script>
</body>
</html>
'''

def page_head(kicker, h1, lead, extra=""):
    """Standard top of a sub page."""
    k = f'<p class="kicker">{kicker}</p>' if kicker else ""
    return f'''    <section class="phead">
      {k}
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
{extra}
    </section>
'''

def cta_band(lang, title=None, text=None):
    t = title or {"en": "Try Light Browser", "ka": "სცადეთ Light Browser", "ru": "Попробуйте Light Browser"}[lang]
    p = text or {"en": "Free for Windows 10 / 11 and Linux. 8 MB, updates itself.",
                 "ka": "უფასოა Windows 10 / 11-ისა და Linux-ისთვის. 8 მეგაბაიტი, თავად ახლდება.",
                 "ru": "Бесплатно для Windows 10 / 11 и Linux. 8 МБ, обновляется сам."}[lang]
    b = T[lang]["dl"]
    return f'''    <section class="cta-band">
      <img src="/logo.svg" alt="" width="56" height="56">
      <div><h2>{t}</h2><p>{p}</p></div>
      <a class="btn primary big" href="{href("download/", lang)}">{ICON["dl"]}<span>{b}</span></a>
    </section>
'''

def write(rel, text):
    full = os.path.join(ROOT, rel.replace("/", os.sep))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return rel

def render(lang, slug, title, desc, main_html, main_class="", extra_ld=None, og_image="/og-image.png", noindex=False):
    out = head(lang, slug, title, desc, extra_ld, og_image, noindex) + header(lang, slug)
    out += f'\n  <main id="main" class="{main_class}">\n{main_html}\n  </main>\n' + footer(lang, slug)
    return out

def page_path(lang, slug):
    return ("" if lang == "en" else f"{lang}/") + slug + "index.html"
