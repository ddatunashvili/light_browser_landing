# /blog/ and /blog/<slug>/, plus an RSS feed per language. Text: tools/site/content/<lang>/blog/*.html
import html, re, email.utils, datetime
import core
from core import href, page_head, cta_band, SITE
import content_lib as c

SLUGS = ["blog/"] + [f"blog/{s}/" for s, _, _ in c.POSTS]
for _s, _, _ in c.POSTS:
    core.PAGES[f"blog/{_s}/"] = tuple(c.post(l, _s)["title"] for l in core.LANGS)

def minutes(body): return max(2, round(len(re.sub("<[^>]+>", " ", body).split()) / 200))
def cover(name, lazy=True, cls=""): return f'<img src="/img/blog/{name}.webp" width="1200" height="630" alt="" decoding="async"{" loading=\"lazy\"" if lazy else ""}>'
def meta(lang, u, iso, p): return f'<p class="bl-meta"><span>{p["tag"]}</span>{c.date(lang, iso)}<span>{minutes(p["body"])} {u["min"]}</span></p>'

def card(lang, item, big=False):
    s, iso, img = item; p = c.post(lang, s); u = c.pages(lang)["ui"]
    return f'''<article class="bl-card{" big" if big else ""}"><a href="{href(f"blog/{s}/", lang)}">{cover(img, not big)}<div>{meta(lang, u, iso, p)}<h2>{p["title"]}</h2><p>{p["desc"]}</p></div></a></article>'''

def page(lang, slug):
    u = c.pages(lang)["ui"]
    if slug == "blog/":
        rest = "".join(card(lang, x) for x in c.POSTS[1:])
        main = f'''{page_head(None, u["blog_h"], u["blog_lead"])}
    <section class="bl-list">{card(lang, c.POSTS[0], True)}<div class="bl-grid">{rest}</div><p class="bl-rss"><a href="{href("blog/", lang)}feed.xml">RSS</a></p></section>
{cta_band(lang)}'''
        return dict(title=u["blog_title"], desc=u["blog_desc"], main=main, cls="sub blog")
    s = slug.split("/")[1]; i = [x[0] for x in c.POSTS].index(s); _, iso, img = c.POSTS[i]; p = c.post(lang, s)
    toc, body, n = [], p["body"], 0
    def h2(m):
        nonlocal n; n += 1; toc.append((f"s{n}", m.group(1))); return f'<h2 id="s{n}">{m.group(1)}</h2>'
    body = re.sub(r"<h2>(.*?)</h2>", h2, body)
    nav = "".join(f'<li><a href="#{a}">{t}</a></li>' for a, t in toc)
    more = "".join(card(lang, x) for j, x in enumerate(c.POSTS) if j != i)
    main = f'''    <article class="bl-post">
      <header class="bl-head"><p class="crumbs"><a href="{href("blog/", lang)}">{core.label("blog/", lang)}</a></p>
        <h1>{p["title"]}</h1><p class="lead">{p["desc"]}</p>{meta(lang, u, iso, p)}</header>
      <figure class="bl-cover">{cover(img, False)}</figure>
      <div class="bl-cols"><nav class="bl-toc" aria-label="{u["toc"]}"><p>{u["toc"]}</p><ol>{nav}</ol></nav>
      <div class="bl-body">{body}<p class="bl-by">{u["by"]}</p></div></div>
    </article>
    <section class="block"><header class="sec-h"><h2>{u["more"]}</h2></header><div class="bl-grid">{more}</div></section>
{cta_band(lang)}'''
    url = SITE + href(slug, lang)
    ld = [{"@type": "BlogPosting", "headline": p["title"], "description": p["desc"], "datePublished": iso, "dateModified": iso, "inLanguage": lang, "mainEntityOfPage": url,
           "image": f"{SITE}/img/blog/{img}.png", "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"}}]
    return dict(title=p["title"] + " | Light Browser", desc=p["desc"], main=main, cls="sub blog", ld=ld, og=f"/img/blog/{img}.png")

def extra_files(lang):
    u = c.pages(lang)["ui"]; e = html.escape; base = SITE + href("blog/", lang); items = ""
    for s, iso, _ in c.POSTS:
        p = c.post(lang, s); d = email.utils.format_datetime(datetime.datetime.fromisoformat(iso + "T09:00:00+00:00"))
        items += f"<item><title>{e(p['title'])}</title><link>{base}{s}/</link><guid>{base}{s}/</guid><pubDate>{d}</pubDate><description>{e(p['desc'])}</description></item>\n"
    return [(("" if lang == "en" else lang + "/") + "blog/feed.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>{e(u["blog_title"])}</title><link>{base}</link><description>{e(u["blog_desc"])}</description><language>{lang}</language>\n{items}</channel></rss>\n')]
