# Builds every page of lightbrowser.net (EN + KA), sitemap.xml and 404.html.
#   python -I tools/site/build.py
# Page modules: tools/site/pages/<name>.py, each exposing
#   SLUG = "features/"               (key of core.PAGES)
#   (or SLUGS = [...] and page(lang, slug): one module, several pages, e.g. the blog)
#   def page(lang) -> dict(title=..., desc=..., main=<html inside <main>>, cls="", ld=[...], og="/og-image.png")
import importlib.util, os, sys, glob
sys.path.insert(0, os.path.dirname(__file__))
import core

def load(path):
    spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

# page CSS: tools/site/css/*.css -> /site.css (base.css first)
css = sorted(glob.glob(os.path.join(os.path.dirname(__file__), "css", "*.css")), key=lambda f: (os.path.basename(f) != "base.css", f))
core.write("site.css", "\n".join(open(f, encoding="utf-8").read() for f in css))

import hashlib
_h = hashlib.sha1()
for f in ("style.css", "site.css", "app.js", "releases.js"):
    fp = os.path.join(core.ROOT, f)
    if os.path.exists(fp): _h.update(open(fp, "rb").read())
core.V = _h.hexdigest()[:10]   # changes whenever any asset changes: browsers never keep a stale copy

mods = [load(p) for p in sorted(glob.glob(os.path.join(os.path.dirname(__file__), "pages", "*.py")))]
built = []
for m in mods:
    for lang in core.LANGS:
        for slug in getattr(m, "SLUGS", None) or [m.SLUG]:
            p = m.page(lang, slug) if hasattr(m, "SLUGS") else m.page(lang)
            html = core.render(lang, slug, p["title"], p["desc"], p["main"], p.get("cls", ""), p.get("ld"), p.get("og", "/og-image.png"))
            built.append(core.write(core.page_path(lang, slug), html))
        if hasattr(m, "extra_files"):
            for rel, text in m.extra_files(lang): built.append(core.write(rel, text))

# sitemap with hreflang pairs for every built page
slugs = [s for m in mods for s in (getattr(m, "SLUGS", None) or [m.SLUG])]
urls = []
for s in slugs:
    for lang in core.LANGS:
        loc = core.SITE + core.href(s, lang)
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{core.SITE + core.href(s, l)}"/>' for l in core.LANGS)
        alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{core.SITE + core.href(s, "en")}"/>'
        pr = "1.0" if s == "" else "0.5" if s.startswith("legal/") else "0.8"
        urls.append(f"  <url><loc>{loc}</loc><lastmod>2026-12-07</lastmod><priority>{pr}</priority>{alts}</url>")
core.write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")
core.write("robots.txt", "User-agent: *\nAllow: /\nDisallow: /admin/\nSitemap: https://lightbrowser.net/sitemap.xml\n")

# 404 (GitHub Pages serves /404.html for unknown paths)
nf = '''    <section class="phead nf">
      <p class="kicker">404</p>
      <h1>This page does not exist.</h1>
      <p class="lead">The link may be old or mistyped. <span lang="ka">ეს გვერდი არ არსებობს.</span> <span lang="ru">Такой страницы нет.</span></p>
      <div class="hero-cta"><a class="btn primary" href="/">Home</a><a class="btn ghost" href="/download/">Download</a><a class="btn ghost" href="/ka/" lang="ka">ქართული</a><a class="btn ghost" href="/ru/" lang="ru">Русский</a></div>
    </section>'''
core.write("404.html", core.render("en", "", "Page not found | Light Browser", "This page does not exist.", nf, "sub", noindex=True))
print(f"built {len(built)} files from {len(mods)} page modules")
