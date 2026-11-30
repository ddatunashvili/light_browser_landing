# Dev only: writes data/trends-mock.json, fake community stats for /trends/?mock=1.
#   python -I tools/site/trends_mock.py
# trends.js turns this raw data into the same JSON shapes the stats API returns
# (overview, sites, country), so every control on the page can be checked offline.
import json, math, os, random
from datetime import date, timedelta

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
R = random.Random(20261130)
DAYS = 90
END = date(2026, 11, 29)
days = [(END - timedelta(days=DAYS - 1 - i)).isoformat() for i in range(DAYS)]

# country weights for an "average" site; GE and RU heavy (the browser is from Tbilisi)
BASE_GEO = {"GE": .24, "US": .13, "RU": .11, "UA": .08, "DE": .08, "TR": .06, "GB": .05, "PL": .05,
            "AM": .04, "KZ": .04, "FR": .04, "IN": .04, "BR": .003, "JP": .002, "ZZ": .01}
LOCAL = {"ge": {"GE": .9, "US": .03, "DE": .03, "RU": .02, "TR": .02},
         "ru": {"RU": .7, "KZ": .14, "UA": .04, "GE": .06, "AM": .04, "DE": .02},
         "ua": {"UA": .88, "PL": .07, "DE": .05},
         "pl": {"PL": .9, "DE": .05, "UA": .05},
         "tr": {"TR": .9, "DE": .06, "GE": .04}}

# host, title, category, tags, base reports/day, first seen (days ago, None = before the window), trend per 90 days
SITES = [
 ("youtube.com", "YouTube", "video", "video music streaming", 520, None, 1.05),
 ("google.com", "Google", "search", "search maps", 470, None, 1.0),
 ("github.com", "GitHub", "dev", "code git repositories", 260, None, 1.12),
 ("wikipedia.org", "Wikipedia", "reference", "encyclopedia wiki", 240, None, 0.98),
 ("chatgpt.com", "ChatGPT", "ai", "ai chat assistant", 230, None, 1.25),
 ("reddit.com", "Reddit", "social", "forum community", 190, None, 1.02),
 ("claude.ai", "Claude", "ai", "ai chat assistant", 150, None, 1.6),
 ("x.com", "X", "social", "twitter news", 140, None, 0.9),
 ("stackoverflow.com", "Stack Overflow", "dev", "code questions", 130, None, 0.92),
 ("facebook.com", "Facebook", "social", "social friends", 125, None, 0.95),
 ("instagram.com", "Instagram", "social", "photos social", 115, None, 1.0),
 ("myhome.ge", "MyHome.ge", "shopping", "real estate apartments tbilisi", 95, None, 1.08, "ge"),
 ("ss.ge", "SS.ge", "shopping", "classifieds real estate", 70, None, 1.0, "ge"),
 ("interpressnews.ge", "InterPressNews", "news", "news georgia", 65, None, 1.04, "ge"),
 ("netflix.com", "Netflix", "video", "movies series streaming", 90, None, 1.0),
 ("twitch.tv", "Twitch", "video", "streaming games live", 75, None, 1.1),
 ("amazon.com", "Amazon", "shopping", "shop store", 80, None, 1.15),
 ("linkedin.com", "LinkedIn", "social", "jobs career", 60, None, 1.0),
 ("bbc.com", "BBC", "news", "news world", 55, None, 0.97),
 ("spotify.com", "Spotify", "music", "music podcasts", 50, None, 1.03),
 ("developer.mozilla.org", "MDN Web Docs", "dev", "docs javascript css html", 48, None, 1.0),
 ("npmjs.com", "npm", "dev", "packages javascript node", 35, None, 1.05),
 ("yandex.ru", "Yandex", "search", "search maps", 85, None, 0.96, "ru"),
 ("vk.com", "VK", "social", "social", 60, None, 0.97, "ru"),
 ("habr.com", "Habr", "dev", "articles code it", 30, None, 1.06, "ru"),
 ("kinopoisk.ru", "Kinopoisk", "video", "movies series", 28, None, 1.0, "ru"),
 ("rozetka.com.ua", "Rozetka", "shopping", "shop electronics", 30, None, 1.0, "ua"),
 ("allegro.pl", "Allegro", "shopping", "shop auctions", 28, None, 1.02, "pl"),
 ("hepsiburada.com", "Hepsiburada", "shopping", "shop", 22, None, 1.0, "tr"),
 ("duckduckgo.com", "DuckDuckGo", "search", "search private", 40, None, 1.2),
 ("figma.com", "Figma", "tools", "design ui", 26, None, 1.1),
 ("notion.so", "Notion", "tools", "notes docs", 24, None, 1.0),
 ("store.steampowered.com", "Steam", "games", "games store", 34, None, 1.18),
 ("imdb.com", "IMDb", "reference", "movies ratings", 20, None, 0.95),
 ("tabula.ge", "Tabula", "news", "news georgia", 18, None, 1.0, "ge"),
 ("gemini.google.com", "Gemini", "ai", "ai chat assistant", 40, 62, 1.5),
 ("deepseek.com", "DeepSeek", "ai", "ai chat", 32, 45, 1.3),
 ("bolt.new", "Bolt", "dev", "ai code apps", 16, 30, 1.4),
 ("chess.com", "Chess.com", "games", "chess games", 22, 21, 1.2),
 ("lichess.org", "Lichess", "games", "chess games open source", 14, 9, 1.3),
]

def geo_for(local):
    g = dict(LOCAL[local]) if local else {k: v * R.uniform(.7, 1.3) for k, v in BASE_GEO.items()}
    s = sum(g.values())
    return {k: round(v / s, 4) for k, v in g.items()}

out_sites = []
for row in SITES:
    host, title, cat, tags, base, ago, trend = row[:7]
    local = row[7] if len(row) > 7 else None
    start = 0 if ago is None else DAYS - ago
    daily = []
    for i, d in enumerate(days):
        if i < start: daily.append(0); continue
        wd = date.fromisoformat(d).weekday()
        week = 0.86 if wd >= 5 else 1.04
        growth = trend ** (i / (DAYS - 1))
        ramp = 1 if ago is None else min(1, .25 + (i - start) / 10)
        v = base * week * growth * ramp * R.uniform(.85, 1.15)
        daily.append(max(0, round(v)))
    first = (date(2025, 3, 1) + timedelta(days=R.randint(0, 400))).isoformat() if ago is None else days[start]
    out_sites.append({"host": host, "title": title, "category": cat, "tags": tags, "first_seen": first,
                      "daily": daily, "geo": geo_for(local)})

# the long tail: sites under the 5 report threshold, never listed, but counted in totals
tail = []
for i in range(DAYS):
    wd = date.fromisoformat(days[i]).weekday()
    tail.append({"reports": round(R.uniform(380, 520) * (0.88 if wd >= 5 else 1.0) * (1 + i / 300)),
                 "new_sites": round(R.uniform(14, 34) * (0.8 if wd >= 5 else 1.0) * (1 + i / 200))})

data = {"note": "Fake data for local checks of /trends/?mock=1. Not real statistics.",
        "days": days, "sites": out_sites, "tail": tail, "tail_geo": geo_for(None), "tail_sites_before": 1840}
p = os.path.join(ROOT, "data", "trends-mock.json")
with open(p, "w", encoding="utf-8", newline="\n") as f:
    json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
print(p, os.path.getsize(p), "bytes")
