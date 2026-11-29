import json, os
from core import ICON, href, page_head, cta_band, ROOT

SLUG = "performance/"

# bench/RESULTS.md in the browser repo, measured 29 Nov 2026 (median of 3 runs).
GROUPS = {
 "en": [("Startup", "launch to visible window", "ms", [166, 245, 268], 268),
        ("One empty tab", "after 30 s", "MB", [109, 103, 132], 132),
        ("10 tabs", "60 s after the last one opened", "MB", [741, 2510, 1550], 2510),
        ("Same 10 tabs, 5 minutes later", "in the background", "MB", [770, 2475, 1518], 2510)],
 "ka": [("გაშვება", "ფანჯრის გამოჩენამდე", "მწმ", [166, 245, 268], 268),
        ("ერთი ცარიელი ტაბი", "30 წამის შემდეგ", "MB", [109, 103, 132], 132),
        ("10 ტაბი", "ბოლო ტაბის გახსნიდან 60 წამში", "MB", [741, 2510, 1550], 2510),
        ("იგივე 10 ტაბი, 5 წუთის შემდეგ", "ფონურ რეჟიმში", "MB", [770, 2475, 1518], 2510)],
}
NAMES = ["Light Browser", "Chrome", "Edge"]

C = {
"en": dict(
  title="Performance — Light Browser memory and speed, measured", desc="How much memory and time Light Browser uses compared with Chrome and Edge, measured on one PC with fresh profiles, with the full method, process tables and the browser's own resource monitor.",
  k="Performance", h1="Measured, not promised.",
  lead="Startup time and memory for Light Browser, Chrome and Edge on the same PC, with fresh profiles and default settings. Below the charts: how we measured, where we are not ahead, and how to check it yourself.",
  date="Measured 29–30 November 2026 · Light Browser 1.18.0 · Chrome 158 · Edge 158",
  ch_h="The numbers", ch_p="Lower is better. Memory is the private working set of every process the browser runs, summed.",
  why_h="Where the difference comes from",
  why=[("No bundled engine", "The 5 MB download is only the browser. The engine is the WebView2 Runtime that Windows already keeps up to date, shared with Edge."),
       ("Tabs go to sleep", "A tab you leave is paused after about 3 seconds, unloaded after 10 minutes idle, and the whole engine shuts down a few minutes after you minimize. Audio and video keep playing."),
       ("Ads never load", "Ads and trackers are blocked before the request leaves your PC, so there are fewer scripts, frames and processes. At 10 tabs Light Browser ran 24 processes, Chrome 60."),
       ("You set the limit", "Settings has a memory limit. Over it, background tabs are unloaded first.")],
  rm_h="See it yourself", rm_p="Light Browser has its own task manager: open lb://resources (Ctrl+Shift+M) for live CPU, memory and GPU per tab, extension and process.",
  honest_h="Where we are not ahead",
  honest=["<b>One empty tab:</b> Light Browser (109 MB) is level with Chrome (103 MB).",
          "<b>Committed memory:</b> counted as private bytes, the 10-tab gap is smaller: 1.66 GB against 3.07 GB for Chrome and 1.83 GB for Edge.",
          "<b>Ad blocking differs:</b> Light Browser blocks ads and trackers by default, Chrome blocks nothing and Edge uses Tracking Prevention (Balanced). This compares browsers as they ship, not engines.",
          "<b>One PC, one day:</b> live pages change between runs, and results on other hardware will differ."],
  method_h="How we measured",
  method=["Windows 11 Pro, Intel Core i7-10700K, 32 GB RAM.",
          "Every run starts on a new profile with default settings; each browser gets one untimed warm-up launch first.",
          "Memory: private working set (Windows performance counter) summed over the browser's whole process tree, including Light Browser's WebView2 processes.",
          "Startup: from launch until a window of at least 200×200 px is visible.",
          "10 tabs: Wikipedia, GitHub, MDN, BBC, YouTube, Reddit, The New York Times, Stack Overflow, Amazon and CNN, one new foreground tab every 3 seconds.",
          "Each scenario ran 3 times in rotating order; the charts show the median.",
          "The scripts live in the bench folder of the browser repository; ask us and we will send them."],
  ai_h="AI agents: tokens and pages per minute", ai_p="Scraping benchmarks with one and several agents at once are on the AI page.", ai_l="AI benchmarks",
),
"ka": dict(
  title="წარმადობა — Light Browser-ის მეხსიერება და სიჩქარე, გაზომილი", desc="რამდენ მეხსიერებასა და დროს ხარჯავს Light Browser Chrome-თან და Edge-თან შედარებით — გაზომილი ერთ კომპიუტერზე, ახალი პროფილებით, სრული მეთოდით, პროცესების ცხრილებითა და ბრაუზერის საკუთარი რესურსების მონიტორით.",
  k="წარმადობა", h1="გაზომილი და არა დაპირებული.",
  lead="Light Browser-ის, Chrome-ისა და Edge-ის გაშვების დრო და მეხსიერება ერთსა და იმავე კომპიუტერზე, ახალი პროფილებითა და ნაგულისხმევი პარამეტრებით. დიაგრამების ქვემოთ: როგორ ვზომავდით, სადაც წინ არ ვართ და როგორ შეამოწმოთ თავად.",
  date="გაზომილია 2026 წლის 29–30 ნოემბერს · Light Browser 1.18.0 · Chrome 158 · Edge 158",
  ch_h="ციფრები", ch_p="რაც ნაკლებია, მით უკეთესი. მეხსიერება არის ბრაუზერის ყველა პროცესის პირადი სამუშაო ნაკრების ჯამი.",
  why_h="საიდან მოდის სხვაობა",
  why=[("ძრავი ჩამოტვირთვაში არ შედის", "5 მეგაბაიტიანი ფაილი მხოლოდ თავად ბრაუზერია. ძრავი არის WebView2 Runtime, რომელსაც Windows უკვე ანახლებს და Edge-თან იზიარებს."),
       ("ტაბებს სძინავთ", "ტაბი, რომელსაც დატოვებთ, დაახლოებით 3 წამში ჩერდება, 10 წუთის უმოქმედობის შემდეგ მეხსიერებიდან იტვირთება, ფანჯრის ჩაკეცვიდან რამდენიმე წუთში კი მთელი ძრავი ითიშება. აუდიო და ვიდეო არ წყდება."),
       ("რეკლამა არ იტვირთება", "რეკლამა და ტრეკერები იბლოკება მანამ, სანამ მოთხოვნა კომპიუტერს დატოვებს, ამიტომ ნაკლები სკრიპტი, ფრეიმი და პროცესია. 10 ტაბზე Light Browser-ს 24 პროცესი ჰქონდა, Chrome-ს — 60."),
       ("ლიმიტს თქვენ ადგენთ", "პარამეტრებში მეხსიერების ლიმიტია. მისი გადაჭარბებისას ჯერ ფონური ტაბები იტვირთება მეხსიერებიდან.")],
  rm_h="ნახეთ თავად", rm_p="Light Browser-ს საკუთარი სამუშაო მენეჯერი აქვს: გახსენით lb://resources (Ctrl+Shift+M) და ნახავთ პროცესორის, მეხსიერებისა და GPU-ს ხარჯს ყოველ ტაბზე, გაფართოებასა და პროცესზე.",
  honest_h="სადაც წინ არ ვართ",
  honest=["<b>ერთი ცარიელი ტაბი:</b> Light Browser (109 MB) Chrome-ის (103 MB) დონეზეა.",
          "<b>დარეზერვებული მეხსიერება:</b> private bytes-ით დათვლისას 10 ტაბზე სხვაობა უფრო მცირეა: 1.66 GB, Chrome-ში 3.07 GB, Edge-ში 1.83 GB.",
          "<b>რეკლამის ბლოკირება განსხვავდება:</b> Light Browser რეკლამასა და ტრეკერებს თავიდანვე ბლოკავს, Chrome — არაფერს, Edge კი Tracking Prevention-ს (Balanced) იყენებს. აქ ბრაუზერებს ისე ვადარებთ, როგორც დაყენებისთანავე მუშაობენ, და არა მათ ძრავებს.",
          "<b>ერთი კომპიუტერი, ერთი დღე:</b> ცოცხალი გვერდები გაშვებიდან გაშვებამდე იცვლება, სხვა აპარატურაზე კი შედეგი განსხვავებული იქნება."],
  method_h="როგორ ვზომავდით",
  method=["Windows 11 Pro, Intel Core i7-10700K, 32 GB RAM.",
          "ყოველი გაშვება ახალ პროფილზე და ნაგულისხმევი პარამეტრებით; თითო ბრაუზერი წინასწარ ერთხელ, დროის აღრიცხვის გარეშე ეშვება.",
          "მეხსიერება: პირადი სამუშაო ნაკრები (Windows-ის მწარმოებლურობის მთვლელი), ბრაუზერის ყველა პროცესის ჯამი, Light Browser-ის WebView2 პროცესების ჩათვლით.",
          "გაშვება: გაშვებიდან მანამ, სანამ ეკრანზე მინიმუმ 200×200 პიქსელის ფანჯარა გამოჩნდება.",
          "10 ტაბი: Wikipedia, GitHub, MDN, BBC, YouTube, Reddit, The New York Times, Stack Overflow, Amazon და CNN, ახალი ტაბი ყოველ 3 წამში, წინა პლანზე.",
          "თითო სცენარი სამჯერ გავუშვით, რიგითობის მონაცვლეობით; დიაგრამებზე მედიანაა.",
          "სკრიპტები ბრაუზერის რეპოზიტორიის bench საქაღალდეშია; მოგვწერეთ და გამოგიგზავნით."],
  ai_h="AI აგენტები: ტოკენები და გვერდები წუთში", ai_p="მონაცემების შეგროვების გაზომვები ერთი და რამდენიმე აგენტით AI-ის გვერდზეა.", ai_l="AI გაზომვები",
),
}

def fmt(n, lang): s = f"{n:,}"; return s.replace(",", " ") if lang == "ka" else s

def perf_extra(lang):
    """Real screenshots and process tables from data/perf.json, when present."""
    p = os.path.join(ROOT, "data", "perf.json")
    if not os.path.exists(p): return ""
    try: d = json.load(open(p, encoding="utf-8"))
    except Exception: return ""
    out = []
    shots = d.get("site_images") or []
    if shots:
        figs = "\n".join(f'''        <figure class="shotfig"><div class="frame"><picture>{f'<source type="image/webp" srcset="{s["webp"]}">' if s.get("webp") else ""}<img src="{s["src"]}" width="{s.get("w", 1440)}" height="{s.get("h", 900)}" alt="{s.get("alt_" + lang, s.get("alt_en", ""))}" loading="lazy" decoding="async"></picture></div><figcaption>{s.get("cap_" + lang, s.get("cap_en", ""))}</figcaption></figure>''' for s in shots)
        out.append(f'      <div class="shots2">\n{figs}\n      </div>')
    tables = d.get("site_tables") or []
    for t in tables:
        th = "".join(f'<th>{c}</th>' for c in t.get("cols_" + lang, t.get("cols_en", [])))
        import re as _re
        isnum = lambda v: bool(_re.fullmatch(r"[\d.,\s%]+(MB|GB|KB|ms|მწმ|s|წმ)?", str(v).strip()))
        rows = "".join("<tr" + (' class="total"' if r.get("total") else "") + ">" + "".join(f'<td{" class=\"num\"" if i and isnum(v) else ""}>{v}</td>' for i, v in enumerate(r.get("cells_ka", r["cells"]) if lang == "ka" else r["cells"])) + "</tr>" for r in t["rows"])
        out.append(f'      <h3 class="tbl-h">{t.get("title_" + lang, t.get("title_en", ""))}</h3>\n      <div class="tbl-wrap"><table class="data"><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>\n      <p class="tbl-cap">{t.get("cap_" + lang, t.get("cap_en", ""))}</p>')
    return "\n".join(out)

def page(lang):
    s = C[lang]
    groups = []
    for title, sub, unit, vals, top in GROUPS[lang]:
        rows = "".join(f'<li{" class=\"me\"" if i == 0 else ""}><span class="bn">{n}</span><span class="bt"><i style="--w:{max(1.5, v / top * 100):.1f}%"></i></span><b>{fmt(v, lang)} <small>{unit}</small></b></li>' for i, (n, v) in enumerate(zip(NAMES, vals)))
        groups.append(f'        <figure class="bgrp reveal"><figcaption><b>{title}</b><span>{sub}</span></figcaption><ul class="bars">{rows}</ul></figure>')
    why = "\n".join(f'        <div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in s["why"])
    honest = "".join(f"<li>{x}</li>" for x in s["honest"])
    method = "".join(f"<li>{x}</li>" for x in s["method"])
    extra = perf_extra(lang)
    main = page_head(s["k"], s["h1"], s["lead"], f'      <p class="updated">{s["date"]}</p>') + f'''
    <section class="block">
      <header class="sec-h"><h2>{s["ch_h"]}</h2><p class="intro">{s["ch_p"]}</p></header>
      <div class="bench-grid">
{chr(10).join(groups)}
      </div>
    </section>

    <section class="block">
      <header class="sec-h"><h2>{s["why_h"]}</h2></header>
      <div class="cards two">
{why}
      </div>
    </section>

    <section class="block" id="resources">
      <header class="sec-h"><h2>{s["rm_h"]}</h2><p class="intro">{s["rm_p"]}</p></header>
{extra}
    </section>

    <section class="block">
      <div class="honest">
        <h3>{s["honest_h"]}</h3>
        <ul>{honest}</ul>
      </div>
      <div class="honest">
        <h3>{s["method_h"]}</h3>
        <ul>{method}</ul>
      </div>
    </section>

    <section class="block">
      <header class="sec-h"><h2>{s["ai_h"]}</h2><p class="intro">{s["ai_p"]}</p></header>
      <a class="btn ghost" href="{href("ai/", lang)}#bench">{s["ai_l"]} {ICON["arrow"]}</a>
    </section>

{cta_band(lang)}'''
    return dict(title=s["title"], desc=s["desc"], main=main, cls="sub")
