# /time-machine/, /ram-battle/, /documents/, /georgian/: one page per headline feature.
from core import ICON, href, page_head, cta_band, SITE
import content_lib as c

SLUGS = ["time-machine/", "ram-battle/", "documents/", "georgian/"]
IMG = {"time-machine/": ("time-machine", 1584, 992), "documents/": ("documents", 1584, 992), "georgian/": ("georgian", 1584, 992)}
POST = {"time-machine/": "time-machine", "ram-battle/": "real-ram-test"}

def page(lang, slug):
    P = c.pages(lang); s = P[slug]; u = P["ui"]
    if slug in IMG:
        n, w, h = IMG[slug]
        fig = f'<figure class="shotfig feat-shot"><div class="frame"><img src="/img/features/{n}.webp" width="{w}" height="{h}" alt="{s["alt"]}" fetchpriority="high" decoding="async"></div><figcaption>{s["cap"]}</figcaption></figure>'
    else:
        fig = f'<div class="feat-shot">{c.battle_chart(lang)}</div>'
    steps = "".join(f'<li><h3>{h}</h3><p>{p}</p></li>' for h, p in s["steps"])
    cards = "".join(f'<div class="card"><h3>{h}</h3><p>{p}</p></div>' for h, p in s["cards"])
    lim = "".join(f"<li>{x}</li>" for x in s["limits"])
    faq = "".join(f'<details class="fp-q"><summary>{q}</summary><p>{a}</p></details>' for q, a in s["faq"])
    extra = f'      <p class="fp-meta"><span class="badge">Windows</span><span>{s["where"]}</span></p>'
    read = ""
    if slug in POST:
        p = c.post(lang, POST[slug])
        read = f'''    <section class="block"><a class="fp-read" href="{href("blog/" + POST[slug] + "/", lang)}"><span class="kicker">{u["blog"]}</span><b>{p["title"]}</b><span>{p["desc"]}</span></a></section>\n'''
    main = f'''{page_head(s["kicker"], s["h1"], s["lead"], extra)}
    {fig}
    <section class="block">
      <header class="sec-h"><h2>{s["steps_h"]}</h2></header>
      <ol class="fp-steps">{steps}</ol>
    </section>
    <section class="block">
      <header class="sec-h"><h2>{s["cards_h"]}</h2></header>
      <div class="cards two">{cards}</div>
    </section>
    <section class="block fp-split">
      <div><h2>{s["limits_h"]}</h2><ul class="fp-lim">{lim}</ul></div>
      <div><h2>{u["faq"]}</h2>{faq}</div>
    </section>
{read}{cta_band(lang)}'''
    ld = [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faq"]]}]
    return dict(title=s["title"], desc=s["desc"], main=main, cls="sub", ld=ld)
