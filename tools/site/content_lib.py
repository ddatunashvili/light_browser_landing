# Text of the feature pages and the blog: tools/site/content/<lang>/pages.json and blog/<slug>.html.
import json, os, html as _html
import core
HERE = os.path.join(os.path.dirname(__file__), "content")
# The real RAM Battle runs behind the charts: browser -> MB per run, ten pages.
BATTLE = json.load(open(os.path.join(core.ROOT, "data", "ram-battle.json"), encoding="utf-8"))

def pages(lang): return json.load(open(os.path.join(HERE, lang, "pages.json"), encoding="utf-8"))

# newest first: slug, date, cover
POSTS = [("real-ram-test", "2026-12-07", "ram-battle"), ("time-machine", "2026-12-07", "time-machine"),
         ("toolbar-icons", "2026-12-07", "toolbar"), ("cookie-banners", "2026-12-06", "cookies")]

def post(lang, slug):
    raw = open(os.path.join(HERE, lang, "blog", slug + ".html"), encoding="utf-8").read().replace("\r\n", "\n")
    head, body = raw.split("\n---\n", 1)
    d = dict(l.split(": ", 1) for l in head.strip().split("\n"))
    for k in ("battle", "toolbar"):
        body = body.replace("{{%s}}" % k, {"battle": battle_chart, "toolbar": lambda l: ""}[k](lang))
    for s in core.PAGES: body = body.replace('href="~%s"' % s, 'href="%s"' % core.href(s, lang))
    d["body"] = body; d["slug"] = slug
    return d

def median(v): return sorted(v)[len(v) // 2]
MON = {"en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
       "ka": ["იანვარი", "თებერვალი", "მარტი", "აპრილი", "მაისი", "ივნისი", "ივლისი", "აგვისტო", "სექტემბერი", "ოქტომბერი", "ნოემბერი", "დეკემბერი"],
       "ru": ["января", "февраля", "марта", "апреля", "мая", "июня", "июля", "августа", "сентября", "октября", "ноября", "декабря"]}
def date(lang, iso):
    y, m, d = iso.split("-")
    return f'<time datetime="{iso}">{int(d)} {MON[lang][int(m) - 1]}{"," if lang == "ka" else ""} {y}</time>'

def mb(lang, v): return f'{v:,.0f}'.replace(",", " " if lang != "en" else ",") + {"en": " MB", "ka": " MB", "ru": " МБ"}[lang]
def battle_chart(lang):
    rows = sorted(((n, median(v), v) for n, v in BATTLE["runs"].items()), key=lambda r: r[1])
    top = max(m for _, m, _ in rows)
    cap = {"en": "Memory in use with the same 10 pages, middle of 3 runs. Each browser on a fresh profile, Windows 11, 7 December 2026. Lower is better.",
           "ka": "გამოყენებული მეხსიერება ერთსა და იმავე 10 გვერდზე, 3 გაზომვიდან შუალედური. ყველა ბრაუზერი ახალი პროფილით, Windows 11, 2026 წლის 7 დეკემბერი. რაც ნაკლები, მით უკეთესი.",
           "ru": "Память на одних и тех же 10 страницах, средний из 3 замеров. У каждого браузера чистый профиль, Windows 11, 7 декабря 2026. Чем меньше, тем лучше."}[lang]
    li = "".join(f'<li{" class=\"me\"" if n == "Light Browser" else ""}><span class="rb-n">{n}</span><span class="rb-t" aria-hidden="true"><i style="width:{m / top * 100:.1f}%"></i></span><b>{mb(lang, m)}</b></li>' for n, m, _ in rows)
    return f'<figure class="rb"><ul>{li}</ul><figcaption>{cap}</figcaption></figure>'
