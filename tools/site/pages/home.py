from core import ICON, GH, REPO_URL, href, cta_band

SLUG = ""

C = {
"en": dict(
  title="Light Browser — fast, private browser for Windows and Linux",
  desc="Light Browser is a free 5 MB browser for Windows and Linux. Built-in ad blocker, tab sleeping, seven privacy levels, end-to-end encrypted sync and AI agents that work in their own tabs.",
  eyebrow="Free · no ads of its own", h1="The 5 MB browser.",
  lead="Light Browser runs on the web engine already built into Windows and Linux. It opens instantly, blocks ads before they load and puts idle tabs to sleep.",
  cta="Download for Windows", cta_linux="Download for Linux", cta2="All downloads", meta="Windows 10 / 11 · 64-bit",
  alt="Light Browser 1.18.0 on Windows in dark mode. GitHub Trending is open in front, next to two AI agent tabs, Hacker News and MDN, marked with purple and blue bars.",
  c1="Ads blocked before they load", c2="2 agents, each in its own tabs",
  stats=[("5.2 MB", "installer", "stat-win"), ("166 ms", "cold start", None), ("631 MB", "for 10 tabs · Chrome 2.5 GB", None), ("7", "privacy levels", None), ("0", "trackers on this website", None)],
  pillars_k="Why Light Browser", pillars_h="Everything you need. Nothing that slows you down.",
  pillars=[("performance/", "Light on your PC", "Background tabs pause a few seconds after you leave them and free their memory after 10 minutes. Measured against Chrome and Edge, with the method published.", "See the measurements"),
           ("features/", "Ads never load", "Brave's open-source blocker and the full EasyList are built in. On YouTube, ads are removed before the player sees them.", "All features"),
           ("privacy/", "Private by default", "Seven privacy levels per tab, Tor in one click, and sync encrypted with a passphrase only you know.", "How privacy works"),
           ("ai/", "Agents in their own tabs", "Give Claude or another AI agent its own session, tabs and limits. It never takes over the tab you are using.", "AI agents")],
  ai_k="AI agents", ai_h="Two agents at work. Your tab stays in front.",
  ai_p="Each agent gets its own session with its own port, key and background tabs. Use it from Claude Code or Claude Desktop through the built-in MCP server.",
  clip_alt="Recording: two AI agents open pages in their own tabs while the user's GitHub tab stays in front.",
  cap="Recorded in Light Browser 1.18.0, played at double speed.",
  trust_k="Honest by design", trust_h="Nothing hidden from you.",
  trust=[("Public release history", "Every build is published on GitHub with its notes, size and download count.", "releases/", "Release notes"),
         ("No telemetry", "The browser sends no usage statistics. This website sets no cookies.", "privacy/", "What leaves your PC"),
         ("Verified updates", "Every release ships SHA-256 checksums, and the updater refuses files that do not match.", "security/", "Security"),
         ("Made in Tbilisi", "Built by 404 Friends, a small studio in Georgia. Reach us directly.", "about/", "About us")],
),
"ka": dict(
  title="Light Browser — სწრაფი და დაცული ბრაუზერი Windows-ისა და Linux-ისთვის",
  desc="Light Browser უფასო, 5 მეგაბაიტიანი ბრაუზერია Windows-ისა და Linux-ისთვის: ჩაშენებული რეკლამის ბლოკერი, ტაბების დაძინება, დაცვის შვიდი დონე, დაშიფრული სინქრონიზაცია და AI აგენტები საკუთარ ტაბებში.",
  eyebrow="უფასო · საკუთარი რეკლამის გარეშე", h1="5 მეგაბაიტიანი ბრაუზერი.",
  lead="Light Browser მუშაობს ვებ-ძრავზე, რომელიც Windows-სა და Linux-ში უკვე ჩაშენებულია. ამიტომ წამში ირთვება, რეკლამას ჩატვირთვამდე ბლოკავს და გამოუყენებელ ტაბებს აძინებს.",
  cta="ჩამოტვირთვა Windows-ისთვის", cta_linux="ჩამოტვირთვა Linux-ისთვის", cta2="ყველა ვერსია", meta="Windows 10 / 11 · 64-bit",
  alt="Light Browser 1.18.0 Windows-ზე, მუქ თემაში. წინ GitHub Trending-ის გვერდია, გვერდით კი ორი AI აგენტის ტაბი — Hacker News და MDN, მეწამული და ლურჯი ზოლით მონიშნული.",
  c1="რეკლამა ჩატვირთვამდე იბლოკება", c2="2 აგენტი, თითო საკუთარ ტაბებში",
  stats=[("5.2 MB", "ინსტალერი", "stat-win"), ("166 მწმ", "გაშვება ცივ სტარტზე", None), ("631 MB", "10 ტაბზე · Chrome 2.5 GB", None), ("7", "დაცვის დონე", None), ("0", "ტრეკერი ამ საიტზე", None)],
  pillars_k="რატომ Light Browser", pillars_h="ყველაფერი, რაც გჭირდებათ. არაფერი ზედმეტი.",
  pillars=[("performance/", "კომპიუტერს არ ტვირთავს", "ფონური ტაბი რამდენიმე წამში ჩერდება, 10 წუთში კი მეხსიერებას ათავისუფლებს. შედარებულია Chrome-სა და Edge-თან, გაზომვის მეთოდი კი საჯაროა.", "გაზომვები"),
           ("features/", "რეკლამა არ იტვირთება", "ჩაშენებულია Brave-ის ღია კოდის ბლოკერი და EasyList-ის სრული სია. YouTube-ზე რეკლამა პლეერს ვერც კი აღწევს.", "ყველა შესაძლებლობა"),
           ("privacy/", "თავიდანვე დაცული", "დაცვის შვიდი დონე თითოეულ ტაბზე, Tor ერთი დაწკაპებით და სინქრონიზაცია, რომელიც მხოლოდ თქვენთვის ცნობილი ფრაზით იშიფრება.", "როგორ მუშაობს დაცვა"),
           ("ai/", "აგენტები საკუთარ ტაბებში", "მიეცით Claude-ს ან სხვა AI აგენტს საკუთარი სესია, ტაბები და შეზღუდვები. იმ ტაბს, რომელშიც ხართ, ის არასოდეს დაიკავებს.", "AI აგენტები")],
  ai_k="AI აგენტები", ai_h="ორი აგენტი მუშაობს. თქვენი ტაბი წინ რჩება.",
  ai_p="ყოველ აგენტს საკუთარი სესია აქვს — ცალკე პორტით, გასაღებით და ფონური ტაბებით. მართეთ Claude Code-იდან ან Claude Desktop-იდან, ჩაშენებული MCP სერვერის საშუალებით.",
  clip_alt="ჩანაწერი: ორი AI აგენტი საკუთარ ტაბებში გვერდებს ხსნის, მომხმარებლის GitHub-ის ტაბი კი წინ რჩება.",
  cap="ჩაწერილია Light Browser 1.18.0-ში, ნაჩვენებია ორმაგი სიჩქარით.",
  trust_k="გულწრფელობა", trust_h="არაფერს ვმალავთ.",
  trust=[("საჯარო ვერსიები", "ყოველი ვერსია GitHub-ზე ქვეყნდება — ცვლილებებით, ზომითა და ჩამოტვირთვების რაოდენობით.", "releases/", "ვერსიების ისტორია"),
         ("ტელემეტრიის გარეშე", "ბრაუზერი გამოყენების სტატისტიკას არ აგზავნის. ეს საიტი cookie-ებს არ იყენებს.", "privacy/", "რა ტოვებს კომპიუტერს"),
         ("შემოწმებული განახლებები", "ყოველ ვერსიას SHA-256 საკონტროლო ჯამი ახლავს, შეუსაბამო ფაილს კი განახლების სისტემა არ მიიღებს.", "security/", "უსაფრთხოება"),
         ("შექმნილია თბილისში", "ბრაუზერს ქმნის 404 Friends — პატარა სტუდია საქართველოში. მოგვწერეთ პირდაპირ.", "about/", "ჩვენ შესახებ")],
),
}

def page(lang):
    s = C[lang]
    stats = "\n".join(f'        <li><b{f" id=\"{i}\"" if i else ""}>{v}</b><span>{t}</span></li>' for v, t, i in s["stats"])
    pillars = "\n".join(f'''        <a class="pillar reveal" href="{href(sl, lang)}">
          <h3>{h}</h3><p>{p}</p><span class="more-link">{m} {ICON["arrow"]}</span>
        </a>''' for sl, h, p, m in s["pillars"])
    trust = "\n".join(f'''        <div class="tcard">
          <h3>{h}</h3><p>{p}</p>
          <a href="{u if u.startswith("http") else href(u, lang)}"{' target="_blank" rel="noopener"' if u.startswith("http") else ""}>{m} {ICON["arrow"]}</a>
        </div>''' for h, p, u, m in s["trust"])
    main = f'''    <section class="hero">
      <p class="eyebrow"><span id="version" class="badge">{"უახლესი" if lang == "ka" else "latest"}</span><span>{s["eyebrow"]}</span></p>
      <h1>{s["h1"]}</h1>
      <p class="lead">{s["lead"]}</p>
      <div class="hero-cta">
        <a id="hero-dl" class="btn primary big" href="{GH}/download/LightBrowser-Setup.exe" data-linux="{s["cta_linux"]}">{ICON["dl"]}<span>{s["cta"]}</span></a>
        <a class="btn ghost big" href="{href("download/", lang)}">{s["cta2"]}</a>
      </div>
      <p class="hero-meta" id="hero-meta">{s["meta"]}</p>
      <figure class="stage">
        <div class="shot shot-frame">
          <picture>
            <source type="image/webp" srcset="/img/hero.webp">
            <img src="/img/hero.jpg" width="1584" height="992" alt="{s["alt"]}" fetchpriority="high" decoding="async">
          </picture>
        </div>
        <div class="callout c1" aria-hidden="true"><span class="co-ic co-ad">AD</span>{s["c1"]}</div>
        <div class="callout c2" aria-hidden="true"><span class="co-ic co-ai"><i></i><i></i></span>{s["c2"]}</div>
      </figure>
      <ul class="stats">
{stats}
      </ul>
    </section>

    <section class="block">
      <header class="sec-h"><p class="kicker">{s["pillars_k"]}</p><h2>{s["pillars_h"]}</h2></header>
      <div class="pillars">
{pillars}
      </div>
    </section>

    <section class="row stack block">
      <div class="row-text">
        <p class="kicker">{s["ai_k"]}</p>
        <h2>{s["ai_h"]}</h2>
        <p class="intro">{s["ai_p"]}</p>
      </div>
      <figure class="clip reveal">
        <div class="clip-frame">
          <video class="clip-v" width="1280" height="800" muted loop playsinline preload="none" poster="/img/agents-poster.webp" aria-label="{s["clip_alt"]}">
            <source src="/img/agents.mp4" type="video/mp4">
          </video>
        </div>
        <figcaption>{s["cap"]} <a href="{href("ai/", lang)}">{"დაწვრილებით" if lang == "ka" else "Learn more"} {ICON["arrow"]}</a></figcaption>
      </figure>
    </section>

    <section class="block">
      <header class="sec-h"><p class="kicker">{s["trust_k"]}</p><h2>{s["trust_h"]}</h2></header>
      <div class="tgrid">
{trust}
      </div>
    </section>

{cta_band(lang)}'''
    return dict(title=s["title"], desc=s["desc"], main=main, cls="home")
