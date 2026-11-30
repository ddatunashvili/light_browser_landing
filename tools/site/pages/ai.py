from core import ICON, href, page_head, cta_band

SLUG = "ai/"
MCP_CMD = 'claude mcp add light-browser-1 -- node "%LOCALAPPDATA%\\LightBrowser\\Profile\\ai\\lbai.mjs" mcp -s 1'

# Measured 30 Nov 2026 (bench/ai in the browser repo). Tokens: tiktoken o200k_base over 5 pages.
MULTI = [(1, 91, 46, 1.3, 2.3, 6.3, 35.6, 1.4, 0.9), (2, 155, 71, 1.1, 2.4, 14.8, 175, 1.8, 2.0),
         (4, 167, 109, 2.2, 3.6, 23.3, 766, 2.4, 4.0), (8, 205, 149, 3.3, 4.8, 44, 1500, 3.6, 8.7)]

C = {
"en": dict(
  title="AI agents — Light Browser", desc="Give Claude or any AI agent its own browser session with its own port, key and background tabs. Built-in MCP server, per-agent limits, separate cookies and scheduled flows. Measured: fewer tokens and more pages per minute.",
  k="AI agents", h1="Agents work in their own tabs. You keep yours.",
  lead="Light Browser gives every AI agent its own session: its own local port, key and background tabs. Several agents can scrape, read and fill in forms at the same time while you keep browsing. They never take over the tab you are using.",
  cta1="Download", cta2="Set up Claude Code",
  clip_alt="Recording: two AI agents open pages in their own tabs while the user's GitHub tab stays in front.",
  cap="Two agents (purple and blue tab bars) open and read pages while the user's GitHub tab stays in front. Recorded in Light Browser 1.18.0, played at double speed.",
  feats_h="What an agent gets",
  feats=[("Its own session", "Own port on 127.0.0.1, own random key, own tabs. Sessions cannot see each other or your tabs."),
         ("MCP server built in", "Claude Code, Claude Desktop and other MCP clients connect directly. 23 tools: open, read, snapshot, click, type, extract, screenshot, flows, map."),
         ("Tabs that keep working", "Agent tabs render off-screen in the background, so clicks, typing and screenshots work without bringing them to the front."),
         ("Limits you set", "Allowed sites only, read-only mode, or ask me first before anything that looks like paying, sending or deleting."),
         ("Separate cookies", "An agent can sign in to its own accounts on its own profile, without touching your logins."),
         ("Flows and schedules", "Record steps once, replay them in one command, or run them every few minutes, hourly or daily.")],
  bench_k="Measured", bench_h="Fewer tokens. More pages per minute.",
  bench_p="We ran the same scraping jobs through Light Browser, Playwright MCP and the Claude in Chrome extension, on the same PC and the same public pages, on 30 November 2026. Tokens are what the model has to read; fewer tokens means cheaper and faster agents.",
  t1_h="Tokens the model reads, 5 pages", t1_cols=["Task", "Light Browser", "Playwright MCP", "Claude in Chrome"],
  t1=[("Read the main text", "6,154", "80,842", "8,762"),
      ("Page structure to act on", "10,496", "80,842", "15,206"),
      ("Check again after a change", "25", "80,842", "15,206"),
      ("Scrape 30 Hacker News stories", "855", "12,388", "4,466"),
      ("Read all 5 pages", "6,479 · 1.8 s", "80,361 · 7.5 s", "9,067 · ~13 s")],
  t1_cap="Counted with the o200k_base tokenizer on the exact text each tool returns. Claude's own tokenizer differs, so read these as relative sizes. Light Browser's \"read\" returns up to 6,000 characters per page per call; the full text is 11,016 tokens.",
  m_h="Several agents at once", m_p="Each agent opened 10 pages and saved structured JSON (Wikipedia infobox rows, GitHub trending repos, MDN text). Median of 3 runs. No errors for either tool.",
  m_cols=["Agents", "Pages / min", "p95 per page", "Tokens", "Peak memory"],
  bars_h="Pages per minute", bars_sub="higher is better",
  cap_h="Can it run several agents in isolation?",
  caps=[("Light Browser", "Yes. Each session has its own port, key and tabs, inside one browser. Your foreground tab never changed during the test."),
        ("Playwright MCP", "Yes, by starting a separate headless browser per agent (104 processes and 8.7 GB at 8 agents)."),
        ("Claude in Chrome", "No isolated parallel mode: agents share your one Chrome profile. Measured as a single agent only."),
        ("Kimi WebBridge", "Not measured: the extension was not running on the test PC.")],
  honest_h="Where Light Browser is not ahead",
  honest=["For plain reading, Claude in Chrome's get_page_text is about as small as Light Browser's full read, and smaller on MDN.",
          "Claude in Chrome's interactive read_page was smaller than Light Browser's snap on Wikipedia and BBC.",
          "A single Playwright snapshot call (50–170 ms) is as fast as a Light Browser CLI call, which spends ~100 ms starting Node. Through MCP or HTTP, Light Browser answers in 2–80 ms.",
          "With one agent, Light Browser used more memory (1.4 GB against 0.9 GB): its test instance kept 8 idle session tabs open.",
          "Light Browser ran with its ad blocker on and a visible window; Playwright ran headless without one. Live sites change between runs."],
  method="<b>Method.</b> Light Browser 1.18.0 (Chromium 158 engine), Playwright MCP 0.0.86 headless with isolated profiles, the installed Claude in Chrome extension in one fresh tab, headless Chrome 158 for baselines. Pages: Wikipedia, Hacker News, GitHub Trending, MDN and BBC News. Every tool waits 1.5 s after load before reading. Speeds are medians of 3 runs; Claude in Chrome ran once. Windows 11, Intel i7-10700K, 32 GB RAM.",
  qs_h="Connect Claude Code", qs_p="Start a session on lb://ai, press MCP on its card, or run:",
  qs_alt="Or drive it from any script: the session card's connection string works as plain HTTP.",
),
"ka": dict(
  title="AI აგენტები — Light Browser", desc="მიეცით Claude-ს ან ნებისმიერ AI აგენტს საკუთარი სესია — ცალკე პორტით, გასაღებით და ფონური ტაბებით. ჩაშენებული MCP სერვერი, შეზღუდვები, ცალკე cookie-ები და დაგეგმილი სცენარები. გაზომილი: ნაკლები ტოკენი და მეტი გვერდი წუთში.",
  k="AI აგენტები", h1="აგენტები საკუთარ ტაბებში მუშაობენ. თქვენი ტაბები თქვენთან რჩება.",
  lead="Light Browser ყოველ AI აგენტს საკუთარ სესიას აძლევს — ცალკე ლოკალური პორტით, გასაღებით და ფონური ტაბებით. რამდენიმე აგენტს ერთდროულად შეუძლია მონაცემების შეგროვება, გვერდების კითხვა და ფორმების შევსება, თქვენ კი ჩვეულებრივ აგრძელებთ მუშაობას. იმ ტაბს, რომელშიც ხართ, აგენტი არასოდეს დაიკავებს.",
  cta1="ჩამოტვირთვა", cta2="Claude Code-ის დაკავშირება",
  clip_alt="ჩანაწერი: ორი AI აგენტი საკუთარ ტაბებში გვერდებს ხსნის, მომხმარებლის GitHub-ის ტაბი კი წინ რჩება.",
  cap="ორი აგენტი (მეწამული და ლურჯი ზოლით) გვერდებს ხსნის და კითხულობს, მომხმარებლის GitHub-ის ტაბი კი წინ რჩება. ჩაწერილია Light Browser 1.18.0-ში, ნაჩვენებია ორმაგი სიჩქარით.",
  feats_h="რას იღებს აგენტი",
  feats=[("საკუთარი სესია", "ცალკე პორტი 127.0.0.1-ზე, საკუთარი შემთხვევითი გასაღები და საკუთარი ტაბები. სესიები ერთმანეთს და თქვენს ტაბებს ვერ ხედავენ."),
         ("ჩაშენებული MCP სერვერი", "Claude Code, Claude Desktop და სხვა MCP კლიენტები პირდაპირ უკავშირდებიან. 23 ინსტრუმენტი: გახსნა, წაკითხვა, სტრუქტურა, დაწკაპება, აკრეფა, მონაცემების ამოღება, სკრინშოტი, სცენარები."),
         ("ტაბები, რომლებიც ფონზეც მუშაობს", "აგენტის ტაბი ეკრანს მიღმა იხატება, ამიტომ დაწკაპება, აკრეფა და სკრინშოტი ისე მუშაობს, რომ ტაბის წინ გამოტანა საჭირო არ არის."),
         ("შეზღუდვები, რომლებსაც თქვენ ადგენთ", "მხოლოდ დაშვებული საიტები, მხოლოდ წაკითხვის რეჟიმი, ან ჯერ თქვენი თანხმობა ყველაფერზე, რაც გადახდას, გაგზავნას ან წაშლას ჰგავს."),
         ("ცალკე cookie-ები", "აგენტს შეუძლია საკუთარ ანგარიშებში საკუთარი პროფილით შევიდეს ისე, რომ თქვენს ავტორიზაციას არ შეეხოს."),
         ("სცენარები და განრიგი", "ნაბიჯები ერთხელ ჩაიწერეთ, შემდეგ ერთი ბრძანებით გაიმეორეთ ან გაუშვით ყოველ რამდენიმე წუთში, ყოველ საათში თუ ყოველდღე.")],
  bench_k="გაზომილი", bench_h="ნაკლები ტოკენი. მეტი გვერდი წუთში.",
  bench_p="ერთი და იგივე ამოცანები გავუშვით Light Browser-ში, Playwright MCP-სა და Claude in Chrome გაფართოებაში — ერთსა და იმავე კომპიუტერზე, ერთსა და იმავე საჯარო გვერდებზე, 2026 წლის 30 ნოემბერს. ტოკენები ის ტექსტია, რომელიც მოდელმა უნდა წაიკითხოს: რაც ნაკლებია, მით იაფი და სწრაფია აგენტი.",
  t1_h="რამდენ ტოკენს კითხულობს მოდელი, 5 გვერდი", t1_cols=["ამოცანა", "Light Browser", "Playwright MCP", "Claude in Chrome"],
  t1=[("მთავარი ტექსტის წაკითხვა", "6 154", "80 842", "8 762"),
      ("გვერდის სტრუქტურა მოქმედებისთვის", "10 496", "80 842", "15 206"),
      ("ხელახალი შემოწმება ცვლილების შემდეგ", "25", "80 842", "15 206"),
      ("Hacker News-ის 30 სტატიის ამოღება", "855", "12 388", "4 466"),
      ("5-ვე გვერდის წაკითხვა", "6 479 · 1.8 წმ", "80 361 · 7.5 წმ", "9 067 · ~13 წმ")],
  t1_cap="დათვლილია o200k_base ტოკენაიზერით, ზუსტად იმ ტექსტზე, რომელსაც თითოეული ინსტრუმენტი აბრუნებს. Claude-ის ტოკენაიზერი განსხვავდება, ამიტომ ციფრები შედარებით ზომად აღიქვით. Light Browser-ის „read“ ერთ ჯერზე გვერდიდან 6 000 სიმბოლომდე აბრუნებს; სრული ტექსტი 11 016 ტოკენია.",
  m_h="რამდენიმე აგენტი ერთდროულად", m_p="თითოეულმა აგენტმა 10 გვერდი გახსნა და სტრუქტურირებული JSON შეინახა (Wikipedia-ის ინფობოქსი, GitHub-ის პოპულარული რეპოზიტორიები, MDN-ის ტექსტი). სამი გაშვების მედიანა. შეცდომა არცერთ ინსტრუმენტს არ ჰქონია.",
  m_cols=["აგენტები", "გვერდი წუთში", "p95 გვერდზე", "ტოკენები", "მეხსიერების პიკი"],
  bars_h="გვერდი წუთში", bars_sub="რაც მეტია, მით უკეთესი",
  cap_h="შეუძლია რამდენიმე აგენტის იზოლირებულად გაშვება?",
  caps=[("Light Browser", "დიახ. თითოეულ სესიას საკუთარი პორტი, გასაღები და ტაბები აქვს, ერთი ბრაუზერის შიგნით. ტესტის განმავლობაში თქვენი აქტიური ტაბი არ შეცვლილა."),
        ("Playwright MCP", "დიახ, თითოეული აგენტისთვის ცალკე ბრაუზერის გაშვებით (8 აგენტზე — 104 პროცესი და 8.7 GB)."),
        ("Claude in Chrome", "იზოლირებული პარალელური რეჟიმი არ აქვს: აგენტები თქვენს ერთ Chrome-ის პროფილს იზიარებენ. გაზომილია მხოლოდ ერთი აგენტით."),
        ("Kimi WebBridge", "არ გაზომილა: სატესტო კომპიუტერზე გაფართოება გაშვებული არ იყო.")],
  honest_h="სადაც Light Browser წინ არ არის",
  honest=["უბრალო კითხვისას Claude in Chrome-ის get_page_text დაახლოებით ისეთივე მცირეა, როგორც Light Browser-ის სრული წაკითხვა, MDN-ზე კი უფრო მცირეც.",
          "Claude in Chrome-ის ინტერაქტიული read_page Wikipedia-სა და BBC-ზე Light Browser-ის snap-ზე მცირე იყო.",
          "Playwright-ის ერთი snapshot (50–170 მწმ) ისეთივე სწრაფია, როგორც Light Browser-ის CLI ბრძანება, რომელიც Node-ის გაშვებას ~100 მწმ-ს ხარჯავს. MCP-ით ან HTTP-ით Light Browser 2–80 მწმ-ში პასუხობს.",
          "ერთ აგენტზე Light Browser-მა მეტი მეხსიერება გამოიყენა (1.4 GB, 0.9 GB-ის წინააღმდეგ): სატესტო ეგზემპლარში 8 უმოქმედო სესიის ტაბი იყო გახსნილი.",
          "Light Browser ჩართული ბლოკერითა და ხილული ფანჯრით მუშაობდა, Playwright კი ფანჯრის გარეშე და ბლოკერის გარეშე. ცოცხალი საიტები გაშვებიდან გაშვებამდე იცვლება."],
  method="<b>მეთოდი.</b> Light Browser 1.18.0 (Chromium 158), Playwright MCP 0.0.86 ფანჯრის გარეშე, იზოლირებული პროფილებით, დაყენებული Claude in Chrome გაფართოება ერთ ახალ ტაბში, საბაზისო მონაცემებისთვის — Chrome 158 ფანჯრის გარეშე. გვერდები: Wikipedia, Hacker News, GitHub Trending, MDN და BBC News. ყოველი ინსტრუმენტი წაკითხვამდე ჩატვირთვიდან 1.5 წამს ელოდება. სიჩქარე სამი გაშვების მედიანაა; Claude in Chrome ერთხელ გაეშვა. Windows 11, Intel i7-10700K, 32 GB RAM.",
  qs_h="Claude Code-ის დაკავშირება", qs_p="გახსენით სესია lb://ai-ზე და დააჭირეთ MCP-ს მის ბარათზე, ან გაუშვით:",
  qs_alt="ან მართეთ ნებისმიერი სკრიპტიდან: სესიის ბარათზე მოცემული კავშირის სტრიქონი ჩვეულებრივ HTTP-ად მუშაობს.",
),
}

def fmt(n, lang):
    s = f"{n:,}"
    return s.replace(",", " ") if lang == "ka" else s

TOOLS = ["Light Browser", "Playwright MCP", "Claude in Chrome"]
# tokens per task (5 pages): LB, Playwright MCP, Claude in Chrome
TOK = [("read", 6154, 80842, 8762), ("struct", 10496, 80842, 15206), ("recheck", 25, 80842, 15206), ("hn", 855, 12388, 4466), ("all5", 6479, 80361, 9067)]
AX = {
 "en": dict(kpi=[("14×", "fewer tokens to scrape 30 stories", "855 vs 12,388 with Playwright MCP"),
                 ("1.8 s", "to read 5 pages in parallel", "Playwright MCP 7.5 s, one after another"),
                 ("205", "pages per minute with 8 agents", "Playwright MCP 149"),
                 ("3.6 GB", "for 8 agents at once", "Playwright MCP 8.7 GB, 104 processes")],
            tok_p="Fewer is better. Each task is scaled on its own, so bars compare tools within a task.",
            tasks={"read": "Read the main text", "struct": "Page structure to act on", "recheck": "Check again after a change",
                   "hn": "Scrape 30 Hacker News stories", "all5": "Read all 5 pages"},
            thr_t="Throughput", thr_s="pages per minute, higher is better", mem_t="Peak memory", mem_s="whole process tree, lower is better",
            agents="agents", ppm="pages/min", tv1="Show the token table", tv2="Show the multi-agent table", unit="tokens"),
 "ka": dict(kpi=[("14×", "ნაკლები ტოკენი 30 სტატიის ამოსაღებად", "855, Playwright MCP-ში — 12 388"),
                 ("1.8 წმ", "5 გვერდის პარალელურად წასაკითხად", "Playwright MCP — 7.5 წმ, თანმიმდევრობით"),
                 ("205", "გვერდი წუთში 8 აგენტით", "Playwright MCP — 149"),
                 ("3.6 GB", "8 აგენტზე ერთდროულად", "Playwright MCP — 8.7 GB, 104 პროცესი")],
            tok_p="რაც ნაკლებია, მით უკეთესი. თითო ამოცანა საკუთარ მასშტაბშია, ამიტომ ზოლები ინსტრუმენტებს ერთი ამოცანის ფარგლებში ადარებს.",
            tasks={"read": "მთავარი ტექსტის წაკითხვა", "struct": "გვერდის სტრუქტურა მოქმედებისთვის", "recheck": "ხელახალი შემოწმება ცვლილების შემდეგ",
                   "hn": "Hacker News-ის 30 სტატიის ამოღება", "all5": "5-ვე გვერდის წაკითხვა"},
            thr_t="გამტარუნარიანობა", thr_s="გვერდი წუთში, რაც მეტია, მით უკეთესი", mem_t="მეხსიერების პიკი", mem_s="ყველა პროცესის ჯამი, რაც ნაკლებია, მით უკეთესი",
            agents="აგენტი", ppm="გვ./წთ", tv1="ტოკენების ცხრილის ჩვენება", tv2="რამდენიმე აგენტის ცხრილის ჩვენება", unit="ტოკენი"),
}

def page(lang):
    import charts
    s = C[lang]; X = AX[lang]
    nf = (lambda v: f"{v:,}".replace(",", " ")) if lang == "ka" else (lambda v: f"{v:,}")
    tokbars = [charts.rel_bars(X["tasks"][k], "", list(zip(TOOLS, [a, b, c])), X["unit"], fmtv=nf) for k, a, b, c in TOK]
    feats = "\n".join(f'        <div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in s["feats"])
    th = "".join(f'<th{" class=\"num\"" if i else ""}>{c}</th>' for i, c in enumerate(s["t1_cols"]))
    rows = "\n".join(f'          <tr><td>{a}</td><td class="num me-c"><b>{b}</b></td><td class="num">{c}</td><td class="num">{d}</td></tr>' for a, b, c, d in s["t1"])
    mth = "".join(f'<th{" class=\"num\"" if i else ""}>{c}</th>' for i, c in enumerate(s["m_cols"]))
    sec = "წმ" if lang == "ka" else "s"
    mrows = []
    for n, lbp, pwp, l95, p95, lt, pt, lm, pm in MULTI:
        ptk = f"{pt/1000:.1f}M" if pt >= 1000 else f"{fmt(pt, lang) if isinstance(pt, int) else pt}k"
        mrows.append(f'          <tr><td>{n}</td><td class="num"><b>{lbp}</b> · {pwp}</td><td class="num"><b>{l95} {sec}</b> · {p95} {sec}</td>'
                     f'<td class="num"><b>{lt}k</b> · {ptk}</td><td class="num"><b>{lm} GB</b> · {pm} GB</td></tr>')
    legend = "<b>Light Browser</b> · Playwright MCP" if lang == "en" else "<b>Light Browser</b> · Playwright MCP"
    top = 210
    bars = []
    for n, lbp, pwp, *_ in MULTI:
        lab = f'{n} {"agent" if n == 1 else "agents"}' if lang == "en" else f"{n} აგენტი"
        bars.append(f'''        <figure class="bgrp">
          <figcaption><b>{lab}</b></figcaption>
          <ul class="bars"><li class="me"><span class="bn">Light Browser</span><span class="bt"><i style="--w:{lbp/top*100:.1f}%"></i></span><b>{lbp}</b></li><li><span class="bn">Playwright MCP</span><span class="bt"><i style="--w:{pwp/top*100:.1f}%"></i></span><b>{pwp}</b></li></ul>
        </figure>''')
    caps = "\n".join(f'          <tr{" class=\"me\"" if i == 0 else ""}><td><b>{a}</b></td><td>{b}</td></tr>' for i, (a, b) in enumerate(s["caps"]))
    honest = "".join(f"<li>{x}</li>" for x in s["honest"])
    extra = f'''      <div class="hero-cta"><a class="btn primary big" href="{href("download/", lang)}">{ICON["dl"]}<span>{s["cta1"]}</span></a><a class="btn ghost big" href="#mcp">{s["cta2"]}</a></div>'''
    main = page_head(s["k"], s["h1"], s["lead"], extra) + f'''
    <section class="block">
      <figure class="clip reveal">
        <div class="clip-frame">
          <video class="clip-v" width="1280" height="800" muted loop playsinline preload="none" poster="/img/agents-poster.webp" aria-label="{s["clip_alt"]}">
            <source src="/img/agents.mp4" type="video/mp4">
          </video>
        </div>
        <figcaption>{s["cap"]}</figcaption>
      </figure>
    </section>

    <section class="block">
      <header class="sec-h"><h2>{s["feats_h"]}</h2></header>
      <div class="cards">
{feats}
      </div>
    </section>

    <section class="block" id="bench">
      <header class="sec-h"><p class="kicker">{s["bench_k"]}</p><h2>{s["bench_h"]}</h2><p class="intro">{s["bench_p"]}</p></header>
      {charts.tiles(X["kpi"])}

      <h3 class="tbl-h">{s["t1_h"]}</h3>
      <p class="tbl-intro">{X["tok_p"]}</p>
      {charts.legend(TOOLS)}
      <div class="bench-grid">
{chr(10).join(tokbars)}
      </div>
      <p class="tbl-cap">{s["t1_cap"]}</p>
      {charts.table_view(X["tv1"], f'<div class="tbl-wrap"><table class="data ai-t"><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>')}

      <h3 class="tbl-h">{s["m_h"]}</h3>
      <p class="tbl-intro">{s["m_p"]}</p>
      <div class="ch-grid">
        {charts.line_chart(X["thr_t"], X["thr_s"], [1, 2, 4, 8], X["agents"], [("Light Browser", [m[1] for m in MULTI]), ("Playwright MCP", [m[2] for m in MULTI])], X["ppm"], lambda v: f"{v:,.0f}", W=470)}
        {charts.line_chart(X["mem_t"], X["mem_s"], [1, 2, 4, 8], X["agents"], [("Light Browser", [m[7] for m in MULTI]), ("Playwright MCP", [m[8] for m in MULTI])], "GB", lambda v: f"{v:g}", W=470)}
      </div>
      {charts.table_view(X["tv2"], f'<div class="tbl-wrap"><table class="data"><thead><tr>{mth}</tr></thead><tbody>{chr(10).join(mrows)}</tbody></table></div><p class="tbl-cap">{legend}</p>')}

      <h3 class="tbl-h">{s["cap_h"]}</h3>
      <div class="tbl-wrap"><table class="data"><tbody>
{caps}
      </tbody></table></div>

      <div class="honest">
        <h3>{s["honest_h"]}</h3>
        <ul>{honest}</ul>
        <p class="tbl-cap">{s["method"]}</p>
      </div>
    </section>

    <section class="block" id="mcp">
      <header class="sec-h"><h2>{s["qs_h"]}</h2><p class="intro">{s["qs_p"]}</p></header>
      <pre class="cmd"><code>{MCP_CMD}</code></pre>
      <p class="tbl-cap">{s["qs_alt"]}</p>
    </section>

{cta_band(lang)}'''
    return dict(title=s["title"], desc=s["desc"], main=main, cls="sub")
