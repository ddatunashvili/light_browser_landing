# Generator v2: new copy written per language (not translated), new layout.
import re, subprocess

REPO = r"G:\Desktop\light browser landing"
GH = "https://github.com/ddatunashvili/light_browser/releases/latest"

def head_of(path):
    return subprocess.run(["git", "-C", REPO, "show", "3746bf6:" + path], capture_output=True, text=True, encoding="utf-8").stdout

DL = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12"/><path d="m7 10 5 5 5-5"/><path d="M4 19h16"/></svg>'
WIN = '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 5.5 11 4.4v7.1H3zm0 13 8 1.1v-7H3zm9 1.2L22 21v-8.4h-10zm0-15.4v7.2h10V3z"/></svg>'
TUX = '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2c-2.6 0-4 2-4 4.6 0 1.4-.6 2.3-1.4 3.5C5.4 11.9 4 13.8 4 16c0 .6.1 1.1.3 1.6-.8.4-1.3 1-1.3 1.7 0 1 1.1 1.7 2.5 1.7.9 0 1.7-.3 2.2-.8.9.5 2.1.8 3.3.8h2c1.2 0 2.4-.3 3.3-.8.5.5 1.3.8 2.2.8 1.4 0 2.5-.7 2.5-1.7 0-.7-.5-1.3-1.3-1.7.2-.5.3-1 .3-1.6 0-2.2-1.4-4.1-2.6-5.9C16.6 8.9 16 8 16 6.6 16 4 14.6 2 12 2z"/></svg>'
CHECK = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'

L = {
"en": dict(
  home="/", rel="/releases/", lang_link='<a class="lang" href="/ka/" lang="ka" hreflang="ka" title="ქართული">ქარ</a>',
  theme="Switch theme", skip="Skip to content",
  nav=[("#light", "Speed"), ("#bench", "Benchmarks"), ("#privacy", "Privacy"), ("#ai", "AI")], nav_rel="Releases", nav_dl="Download",
  eyebrow="Free and open source",
  h1="The 5 MB browser.",
  lead="Light Browser runs on the web engine already built into Windows and Linux. It opens instantly, blocks ads before they load and puts idle tabs to sleep.",
  cta="Download for Windows", cta_linux="Download for Linux", cta2="Linux and other files",
  meta="Windows 10 / 11 · 64-bit",
  mock=dict(c1="Ads blocked before they load", c2="2 agents, each in its own tabs",
    alt="Light Browser 1.18.0 on Windows in dark mode. GitHub Trending is open in front, next to two AI agent tabs, Hacker News and MDN, marked with purple and blue bars."),
  stats=[("5.2 MB", "installer", "stat-win"), ("369 KB", "Linux package", "stat-linux"), ("166 ms", "to open, cold start", None), ("741 MB", "for 10 tabs (Chrome: 2.5 GB)", None), ("1 µs", "per ad check", None)],
  light=dict(k="Speed", h="Uses less than you'd expect.",
    p="No Electron and no bundled engine. Background tabs pause after 30 seconds and free their memory after 10 minutes. Minimize the window and the engine shuts down almost entirely.",
    facts=["Opens in 0.17 s, even on a fresh profile", "Music keeps playing while minimized", "Restores your session without loading every tab", "You set the memory limit"],
    life=[("Active", "now"), ("Paused", "30 s"), ("Unloaded", "10 min"), ("Engine off", "minimized")]),
  ads=dict(k="Ad blocker", h="Ads never load.",
    p="Brave's open-source blocking engine and the full EasyList are built in, and the lists update every few hours. On YouTube, ads are removed before the player even sees them.",
    facts=["No YouTube ads, nothing to skip", "Pop-ups and redirects stopped", "Trackers and tracking links removed", "Off for any site in one click"],
    m=dict(site="youtube.com", count="blocked", r1="Blocker on this site", r2="Pop-ups and redirects", r3="AdGuard", r3n="optional", foot="Filters updated 2 hours ago")),
  priv=dict(k="Privacy", h="Choose how private each tab is.",
    p="Seven levels, from blocking trackers to a throwaway identity that disappears with the tab. Tor is built in and takes one click.",
    levels=[("Normal", "Trackers blocked"), ("Private", "Nothing saved"), ("Shadow", "Every site sealed off"), ("Mask", "You look like everyone else"), ("Ghost", "New identity per tab"), ("Disposable", "Gone when you close it"), ("Ghost Internet", "All of it at once")],
    extra=[("Tor built in", "Route every tab through Tor with one click."), ("Personas", "Separate Work and Personal profiles, side by side."), ("Privacy report", "See who tracks you on each site, and erase the trail.")]),
  sync=dict(k="Sync", h="Switch browsers in a minute.",
    p="Bring bookmarks, history and passwords from your old browser. Sync then keeps your Windows and Linux PCs up to date, encrypted with a passphrase only you know.",
    imp="Import from", enc="Encryption", encv="AES-256-GCM. The server only ever sees ciphertext."),
  bench=dict(k="Benchmarks", h="Side by side with Chrome and Edge.",
    p="Same PC, fresh profiles, default settings. Memory is the private working set of every process the browser runs. Lower is better.",
    groups=[("Startup", "launch to visible window", "ms", [166, 245, 268], 268),
            ("One empty tab", "after 30 s", "MB", [109, 103, 132], 132),
            ("10 tabs", "60 s after the last one opened", "MB", [741, 2510, 1550], 2510),
            ("Same 10 tabs, 5 minutes later", "in the background", "MB", [770, 2475, 1518], 2510)],
    method="<b>How we measured.</b> Windows 11 Pro on an Intel i7-10700K with 32 GB of RAM. Every run starts on a new profile with default settings, and each browser gets one untimed warm-up launch first. Memory is the private working set summed over the browser's whole process tree, including Light Browser's WebView2 processes. Startup counts from launch until a window of at least 200×200 px is visible. For the 10-tab test, a new page opens in a foreground tab every 3 seconds. Each scenario ran 3 times in rotating order, and the chart shows the median. Versions: Light Browser 1.18.0 on WebView2 158, Chrome 158 and Edge 158.",
    notes=["<b>Ad blocking differs.</b> Light Browser blocks ads and trackers by default, Chrome blocks nothing and Edge has Tracking Prevention set to Balanced. Much of the 10-tab lead comes from the blocker (24 processes against Chrome's 60), so this compares the browsers as they ship, not their engines.",
           "<b>Not a clean sweep.</b> With one empty tab, Light Browser is level with Chrome. Counted as committed memory (private bytes), the 10-tab gap is smaller: 1.66 GB, against 3.07 GB for Chrome and 1.83 GB for Edge.",
           "One machine, one network, one day. Live pages change between runs."],
    names=["Light Browser", "Chrome", "Edge"]),
  ai=dict(k="AI agents", h="Agents get their own tabs.",
    p="Give Claude or any other agent its own session, with its own port, key and background tabs. Several agents can work on different jobs at once while you keep browsing. They never take over the tab you are on.",
    clip_alt="Recording: two AI agents open pages in their own tabs while the user's GitHub tab stays in front.",
    cap="Two agents open and read pages in their own tabs, with purple and blue bars, while your GitHub tab stays in front. Recorded in Light Browser 1.18.0 and played at double speed.",
    feats=[("MCP server", "Claude Code, Claude Desktop and other MCP clients drive a session directly. The MCP button on lb://ai copies the command."),
           ("Kept sessions", "A session can come back after a restart with the same port and key, so the agent reconnects by itself."),
           ("Limits per agent", "Allow only certain sites, make a session read-only, or have it ask you before it pays, sends or deletes anything."),
           ("Separate cookies", "An agent can sign in to its own accounts without touching your logins."),
           ("Scheduled flows", "Record the steps once, then run them every few minutes, every hour or every day."),
           ("Your tabs stay yours", "Agents only see the tabs they opened. Private tabs and internal pages are always off limits.")],
    mcp_l="Add a session to Claude Code"),
  more_k="And more", more_h="Small things that add up.",
  more=[("The address finishes itself", "Type “you”, press Enter, and you are on YouTube."),
        ("Dark everywhere", "The browser, its menus, and sites that have no dark theme of their own."),
        ("Password manager", "Saves, fills and generates passwords. Imports keep every login."),
        ("Chrome extensions", "Install from the Chrome Web Store and see how much memory each one uses."),
        ("Tabs your way", "Pin, group and color them. With many open, they move to a side list."),
        ("Resource monitor", "Live CPU and memory for every tab and extension."),
        ("For developers", "Full DevTools on F12 and a view for any screen size."),
        ("Survives crashes", "If the engine fails, the browser restarts it and reloads your tab."),
        ("Updates itself", "Checks hourly, verifies with SHA-256 and installs when you are away."),
        ("Downloads", "Speed, time left, pause and resume."),
        ("Search your way", "Google, DuckDuckGo, Brave and more, plus shortcuts like “yt lofi”."),
        ("Linux too", "A small native GTK4 app, now with encrypted sync and the password manager.")],
  faq_h="Questions",
  faq=[("Is it Chromium?", "On Windows, pages are drawn by Microsoft's WebView2, which is Chromium and already part of Windows 10 and 11. Everything around it is ours. On Linux it uses WebKitGTK."),
       ("Why is it so small?", "The engine is not in the download. Your system already has it and keeps it updated."),
       ("Is it really free?", "Yes. It is open source under the MIT license and shows no ads of its own."),
       ("Is the Linux version complete?", "Nearly. Linux now has encrypted sync and the password manager, on the same account as Windows. Importing from other browsers, the bookmarks bar and the AI features are Windows only for now."),
       ("Can two agents work at once?", "Yes. Start a session for each on lb://ai. Every session has its own port, key and tabs, and can have its own cookies too, so it cannot touch your tabs or the other agent's."),
       ("Does it work with Claude Code?", "Yes, and with Claude Desktop or any other MCP client. Light Browser includes an MCP server. The MCP button on lb://ai copies a ready <code>claude mcp add</code> command, and Claude then works in that session's tabs."),
       ("Can I limit what an agent does?", "Yes, per session. Allow only certain sites, make the session read-only, or have it ask you first before anything that looks like paying, sending or deleting."),
       ("What leaves my PC?", "Encrypted sync data if you sign in, and the domains of sites you visit for shared suggestions unless you turn that off. Never full addresses or history.")],
  get_h="Get Light Browser", get_p="Free for Windows 10 / 11 and Linux.",
  win_t="Windows 10 / 11", win_b="Download installer", win_p="Portable .exe",
  lin_t="Linux", lin_b="Download .deb", lin_p="Tarball (.tar.gz)",
  verify='Every file ships with a SHA-256 checksum.<span id="checksum-wrap" hidden> <a id="checksum" href="#" target="_blank" rel="noopener">Latest checksum</a></span>',
  whatsnew="Release notes", ver="latest",
  madeby='Made by <b>404 Friends</b>', foot_links='Light Browser · MIT License · <a href="https://github.com/ddatunashvili/light_browser" target="_blank" rel="noopener">GitHub</a> · <a href="/releases/">Releases</a> · <a href="/security/">Security</a> · <a href="/ka/" lang="ka">ქართული</a>',
),
"ka": dict(
  home="/ka/", rel="/ka/releases/", lang_link='<a class="lang" href="/" lang="en" hreflang="en" title="English">EN</a>',
  theme="თემის შეცვლა", skip="მთავარ ნაწილზე გადასვლა",
  nav=[("#light", "სიჩქარე"), ("#bench", "გაზომვები"), ("#privacy", "დაცვა"), ("#ai", "AI")], nav_rel="ვერსიები", nav_dl="ჩამოტვირთვა",
  eyebrow="უფასო და ღია კოდის",
  h1="5 მეგაბაიტიანი ბრაუზერი.",
  lead="Light Browser მუშაობს ვებ-ძრავზე, რომელიც Windows-სა და Linux-ში უკვე ჩაშენებულია. ამიტომ წამში ირთვება, რეკლამას ჩატვირთვამდე ბლოკავს და გამოუყენებელ ტაბებს აძინებს.",
  cta="ჩამოტვირთვა Windows-ისთვის", cta_linux="ჩამოტვირთვა Linux-ისთვის", cta2="Linux და სხვა ფაილები",
  meta="Windows 10 / 11 · 64-bit",
  mock=dict(c1="რეკლამა ჩატვირთვამდე იბლოკება", c2="2 აგენტი, თითო საკუთარ ტაბებში",
    alt="Light Browser 1.18.0 Windows-ზე, მუქ თემაში. წინ GitHub Trending-ის გვერდია, გვერდით კი ორი AI აგენტის ტაბი — Hacker News და MDN, მეწამული და ლურჯი ზოლით მონიშნული."),
  stats=[("5.2 MB", "ინსტალერი", "stat-win"), ("369 KB", "Linux-ის პაკეტი", "stat-linux"), ("166 მწმ", "გაშვება ცივ სტარტზე", None), ("741 MB", "10 ტაბზე (Chrome — 2.5 GB)", None), ("1 მკწმ", "ერთი შემოწმება", None)],
  light=dict(k="სიჩქარე", h="რესურსს გაცილებით ნაკლებს ხარჯავს.",
    p="არც Electron, არც ჩაშენებული ძრავი. ფონური ტაბი 30 წამში ჩერდება, 10 წუთში კი მეხსიერებას ათავისუფლებს. ფანჯარას თუ ჩაკეცავთ, ძრავი თითქმის მთლიანად ითიშება.",
    facts=["იხსნება 0.17 წამში, ახალ პროფილზეც კი", "ჩაკეცილ ფანჯარაში მუსიკა არ წყდება", "წინა სესია ყველა ტაბის ჩატვირთვის გარეშე ბრუნდება", "მეხსიერების ლიმიტს თავად ადგენთ"],
    life=[("აქტიური", "ახლა"), ("შეჩერებული", "30 წმ"), ("გადმოტვირთული", "10 წთ"), ("ძრავი გათიშულია", "ჩაკეცვისას")]),
  ads=dict(k="რეკლამის ბლოკერი", h="რეკლამა საერთოდ არ იტვირთება.",
    p="ბრაუზერში ჩაშენებულია Brave-ის ღია კოდის ბლოკერი EasyList-ის სრული სიით, რომელიც ყოველ რამდენიმე საათში ახლდება. YouTube-ზე რეკლამა პლეერს ვერც კი აღწევს.",
    facts=["YouTube რეკლამის გარეშე — გამოსატოვებელი არაფერია", "პოპაპები და გადამისამართებები იბლოკება", "ტრეკერები და თვალთვალის ბმულები იშლება", "ნებისმიერ საიტზე ერთი დაწკაპებით ითიშება"],
    m=dict(site="youtube.com", count="დაიბლოკა", r1="ბლოკერი ამ საიტზე", r2="პოპაპები და გადამისამართებები", r3="AdGuard", r3n="არასავალდებულო", foot="ფილტრები განახლდა 2 საათის წინ")),
  priv=dict(k="დაცვა", h="თითო ტაბს — თავისი დაცვის დონე.",
    p="შვიდი დონე: ტრეკერების დაბლოკვიდან ერთჯერად იდენტობამდე, რომელიც ტაბის დახურვისას ქრება. Tor ჩაშენებულია და ერთი დაწკაპებით ირთვება.",
    levels=[("Normal", "ტრეკერები იბლოკება"), ("Private", "არაფერი ინახება"), ("Shadow", "ყველა საიტი იზოლირებულია"), ("Mask", "სხვებისგან ვერ გამოგარჩევენ"), ("Ghost", "ყოველ ტაბს ახალი იდენტობა"), ("Disposable", "დახურვისას უკვალოდ ქრება"), ("Ghost Internet", "ყველაფერი ერთად")],
    extra=[("ჩაშენებული Tor", "ყველა ტაბი Tor-ით, ერთი დაწკაპებით."), ("ცალკე პროფილები", "სამსახურის და პირადი ანგარიშები ერთმანეთში არ აირევა."), ("დაცვის ანგარიში", "ნახეთ, ვინ გითვალთვალებთ საიტზე, და წაშალეთ კვალი.")]),
  sync=dict(k="სინქრონიზაცია", h="ბრაუზერის შეცვლას ერთი წუთი სჭირდება.",
    p="გადმოიტანეთ სანიშნეები, ისტორია და პაროლები ძველი ბრაუზერიდან. შემდეგ ყველა თქვენს კომპიუტერზე, Windows-ზეც და Linux-ზეც, ყველაფერი ავტომატურად სინქრონდება — დაშიფრული ფრაზით, რომელიც მხოლოდ თქვენ იცით.",
    imp="იმპორტი", enc="დაშიფვრა", encv="AES-256-GCM. სერვერი მხოლოდ დაშიფრულ მონაცემებს ხედავს."),
  bench=dict(k="გაზომვები", h="შევადარეთ Chrome-სა და Edge-ს.",
    p="ერთი და იგივე კომპიუტერი, ახალი პროფილები, ნაგულისხმევი პარამეტრები. მეხსიერებაში ითვლება ბრაუზერის ყველა პროცესის პირადი სამუშაო ნაკრები. რაც ნაკლებია, მით უკეთესი.",
    groups=[("გაშვება", "ფანჯრის გამოჩენამდე", "მწმ", [166, 245, 268], 268),
            ("ერთი ცარიელი ტაბი", "30 წამის შემდეგ", "MB", [109, 103, 132], 132),
            ("10 ტაბი", "ბოლო ტაბის გახსნიდან 60 წამში", "MB", [741, 2510, 1550], 2510),
            ("იგივე 10 ტაბი, 5 წუთის შემდეგ", "ფონურ რეჟიმში", "MB", [770, 2475, 1518], 2510)],
    method="<b>როგორ ვზომავდით.</b> Windows 11 Pro, Intel i7-10700K პროცესორი და 32 GB ოპერატიული მეხსიერება. ყოველი გაშვება ახალ პროფილზე და ნაგულისხმევი პარამეტრებით ხდება, თითო ბრაუზერი კი წინასწარ ერთხელ, დროის აღრიცხვის გარეშე ეშვება. მეხსიერება არის ბრაუზერის ყველა პროცესის პირადი სამუშაო ნაკრების (private working set) ჯამი, Light Browser-ის შემთხვევაში WebView2-ის პროცესების ჩათვლით. გაშვების დრო ითვლება მანამ, სანამ ეკრანზე მინიმუმ 200×200 პიქსელის ფანჯარა გამოჩნდება. 10 ტაბის ტესტში ახალი გვერდი ყოველ 3 წამში იხსნება წინა პლანზე. თითო სცენარი სამჯერ გავუშვით, ბრაუზერების რიგითობის მონაცვლეობით, და დიაგრამაზე მედიანაა. ვერსიები: Light Browser 1.18.0 (WebView2 158), Chrome 158 და Edge 158.",
    notes=["<b>რეკლამის ბლოკირება განსხვავდება.</b> Light Browser რეკლამასა და ტრეკერებს თავიდანვე ბლოკავს, Chrome — არაფერს, Edge-ში კი Tracking Prevention „Balanced“ რეჟიმშია. 10 ტაბზე უპირატესობის დიდი ნაწილი ბლოკერის დამსახურებაა (24 პროცესი Chrome-ის 60-ის წინააღმდეგ), ასე რომ, აქ ბრაუზერებს ისე ვადარებთ, როგორც დაყენებისთანავე მუშაობენ, და არა მათ ძრავებს.",
           "<b>ყველგან პირველები არ ვართ.</b> ერთ ცარიელ ტაბზე Light Browser Chrome-ის დონეზეა. თუ დარეზერვებულ მეხსიერებას (private bytes) დავთვლით, 10 ტაბზე სხვაობა უფრო მცირეა: 1.66 GB, Chrome-ში 3.07 GB, Edge-ში კი 1.83 GB.",
           "ერთი კომპიუტერი, ერთი ქსელი, ერთი დღე. ცოცხალი გვერდები გაშვებიდან გაშვებამდე იცვლება."],
    names=["Light Browser", "Chrome", "Edge"]),
  ai=dict(k="AI აგენტები", h="აგენტებს — საკუთარი ტაბები.",
    p="მიეცით Claude-ს ან სხვა აგენტს საკუთარი სესია — ცალკე პორტით, გასაღებით და ფონური ტაბებით. რამდენიმე აგენტს ერთდროულად შეუძლია სხვადასხვა საქმე აკეთოს, თქვენ კი ჩვეულებრივ აგრძელებთ მუშაობას. იმ ტაბს, რომელშიც ხართ, აგენტი არასოდეს დაიკავებს.",
    clip_alt="ჩანაწერი: ორი AI აგენტი საკუთარ ტაბებში გვერდებს ხსნის, მომხმარებლის GitHub-ის ტაბი კი წინ რჩება.",
    cap="ორი აგენტი საკუთარ ტაბებში (მეწამული და ლურჯი ზოლით) გვერდებს ხსნის და კითხულობს, თქვენი GitHub-ის ტაბი კი მთელი ამ დროის განმავლობაში წინ რჩება. ჩაწერილია Light Browser 1.18.0-ში და ნაჩვენებია ორმაგი სიჩქარით.",
    feats=[("MCP სერვერი", "Claude Code, Claude Desktop და სხვა MCP კლიენტები სესიას პირდაპირ მართავენ. საჭირო ბრძანებას lb://ai-ზე MCP ღილაკი დააკოპირებს."),
           ("შენახული სესიები", "ბრაუზერის გადატვირთვის შემდეგ სესია იმავე პორტითა და გასაღებით ბრუნდება, ასე რომ, აგენტი თავად უკავშირდება."),
           ("შეზღუდვები თითო აგენტზე", "დაუშვით მხოლოდ კონკრეტული საიტები, ჩართეთ მხოლოდ წაკითხვის რეჟიმი, ან მოითხოვეთ, რომ გადახდამდე, გაგზავნამდე თუ წაშლამდე ჯერ თქვენ გკითხოთ."),
           ("ცალკე cookie-ები", "აგენტს შეუძლია საკუთარ ანგარიშებში შევიდეს ისე, რომ თქვენს ავტორიზაციას არ შეეხოს."),
           ("დაგეგმილი სცენარები", "ნაბიჯები ერთხელ ჩაიწერეთ და შემდეგ გაუშვით ყოველ რამდენიმე წუთში, ყოველ საათში ან ყოველდღე."),
           ("თქვენი ტაბები თქვენია", "აგენტი მხოლოდ იმ ტაბებს ხედავს, რომლებიც თავად გახსნა. პირადი ტაბები და შიდა გვერდები მისთვის ყოველთვის დახურულია.")],
    mcp_l="სესიის დამატება Claude Code-ში"),
  more_k="კიდევ", more_h="წვრილმანები, რომლებიც ყოველდღე გამოგადგებათ.",
  more=[("მისამართი თავად სრულდება", "აკრიფეთ „you“, დააჭირეთ Enter — და უკვე YouTube-ზე ხართ."),
        ("ყველგან მუქი", "ბრაუზერი, მენიუები და ის საიტებიც, რომლებსაც მუქი თემა არ აქვთ."),
        ("პაროლების მენეჯერი", "ინახავს, ავტომატურად ავსებს და ძლიერ პაროლებს ქმნის."),
        ("Chrome-ის გაფართოებები", "დააყენეთ Chrome Web Store-იდან და ნახეთ, რამდენ მეხსიერებას ხარჯავს თითოეული."),
        ("ტაბები, როგორც გინდათ", "ჩაამაგრეთ, დააჯგუფეთ, გააფერადეთ. როცა ბევრია, გვერდით სიაში გადადის."),
        ("რესურსების მონიტორი", "პროცესორისა და მეხსიერების ხარჯი ყველა ტაბსა და გაფართოებაზე."),
        ("დეველოპერებისთვის", "სრული DevTools F12-ზე და ნებისმიერი ეკრანის ზომის რეჟიმი."),
        ("ავარიის შემდეგ აღდგება", "თუ ძრავი გაითიშა, ბრაუზერი მას თავიდან უშვებს და ტაბს ხელახლა ტვირთავს."),
        ("თავად ახლდება", "ახალ ვერსიას ყოველ საათში ეძებს, SHA-256-ით ამოწმებს და მაშინ აყენებს, როცა კომპიუტერთან არ ხართ."),
        ("ჩამოტვირთვები", "სიჩქარე, დარჩენილი დრო, პაუზა და გაგრძელება."),
        ("ძებნა, როგორც გინდათ", "Google, DuckDuckGo, Brave და სხვები, პლუს მალსახმობები, მაგალითად „yt lofi“."),
        ("Linux-ზეც", "პატარა ნატიური GTK4 აპი — ახლა უკვე დაშიფრული სინქრონიზაციითა და პაროლების მენეჯერით.")],
  faq_h="კითხვები",
  faq=[("ეს Chromium-ია?", "Windows-ზე გვერდებს Microsoft-ის WebView2 ხატავს — ეს Chromium-ია და Windows 10-სა და 11-ში უკვე არის. დანარჩენი ყველაფერი ჩვენ გავაკეთეთ. Linux-ზე WebKitGTK გამოიყენება."),
       ("რატომ არის ასეთი პატარა?", "ძრავი ჩამოტვირთვაში არ შედის: ის თქვენს სისტემას უკვე აქვს და სისტემავე ანახლებს."),
       ("მართლა უფასოა?", "დიახ. კოდი ღიაა MIT ლიცენზიით და ბრაუზერი საკუთარ რეკლამას არ აჩვენებს."),
       ("Linux-ის ვერსიაში ყველაფერია?", "თითქმის. Linux-ზე უკვე მუშაობს დაშიფრული სინქრონიზაცია და პაროლების მენეჯერი, იმავე ანგარიშით, რაც Windows-ზე. სხვა ბრაუზერებიდან იმპორტი, სანიშნეების ზოლი და AI ფუნქციები ჯერჯერობით მხოლოდ Windows-ზეა."),
       ("შეიძლება ორი აგენტი ერთდროულად მუშაობდეს?", "დიახ. lb://ai-ზე თითოეულისთვის ცალკე სესია გახსენით. ყოველ სესიას საკუთარი პორტი, გასაღები და ტაბები აქვს, სურვილისამებრ კი ცალკე cookie-ებიც, ამიტომ ვერც თქვენს ტაბებს შეეხება, ვერც სხვა აგენტისას."),
       ("მუშაობს Claude Code-თან?", "დიახ, ისევე როგორც Claude Desktop-თან და ნებისმიერ სხვა MCP კლიენტთან. Light Browser-ში MCP სერვერი ჩაშენებულია: lb://ai-ზე MCP ღილაკი მზა <code>claude mcp add</code> ბრძანებას აკოპირებს, შემდეგ კი Claude ამ სესიის ტაბებში მუშაობს."),
       ("შემიძლია აგენტის შეზღუდვა?", "დიახ, თითოეულ სესიაზე ცალკე. დაუშვით მხოლოდ გარკვეული საიტები, ჩართეთ მხოლოდ წაკითხვის რეჟიმი, ან მოითხოვეთ, რომ ყველაფერზე, რაც გადახდას, გაგზავნას ან წაშლას ჰგავს, ჯერ თქვენ გკითხოთ."),
       ("რა იგზავნება ჩემი კომპიუტერიდან?", "თუ ანგარიშში შეხვალთ, დაშიფრული სინქრონიზაციის მონაცემები. საერთო შეთავაზებებისთვის კი — იმ საიტების დომენები, რომლებსაც სტუმრობთ, თუ ამას არ გამორთავთ. სრული მისამართები და ისტორია არასოდეს.")],
  get_h="ჩამოტვირთეთ Light Browser", get_p="უფასოდ, Windows 10 / 11-ისა და Linux-ისთვის.",
  win_t="Windows 10 / 11", win_b="ინსტალერის ჩამოტვირთვა", win_p="პორტატული .exe",
  lin_t="Linux", lin_b=".deb-ის ჩამოტვირთვა", lin_p="არქივი (.tar.gz)",
  verify='ყოველ ფაილს SHA-256 საკონტროლო ჯამი ახლავს.<span id="checksum-wrap" hidden> <a id="checksum" href="#" target="_blank" rel="noopener">უახლესი საკონტროლო ჯამი</a></span>',
  whatsnew="ვერსიების ისტორია", ver="უახლესი",
  madeby='ქმნის <b>404 Friends</b>', foot_links='Light Browser · MIT ლიცენზია · <a href="https://github.com/ddatunashvili/light_browser" target="_blank" rel="noopener">GitHub</a> · <a href="/ka/releases/">ვერსიები</a> · <a href="/ka/security/">უსაფრთხოება</a> · <a href="/" lang="en">English</a>',
  title="Light Browser — მსუბუქი და სწრაფი ბრაუზერი Windows-ისა და Linux-ისთვის",
  desc="Light Browser 5 მეგაბაიტიანი ბრაუზერია Windows-ისა და Linux-ისთვის: ჩაშენებული რეკლამის ბლოკერი, YouTube რეკლამის გარეშე, ტაბების დაძინება და დაშიფრული სინქრონიზაცია. უფასო და ღია კოდის.",
  ogt="Light Browser — მსუბუქი და სწრაფი ბრაუზერი",
  ogd="5 მეგაბაიტიანი ბრაუზერი ჩაშენებული რეკლამის ბლოკერით, ტაბების დაძინებით და დაშიფრული სინქრონიზაციით. უფასოა Windows-ისა და Linux-ისთვის.",
),
}
BROWSERS = ["Chrome", "Edge", "Firefox", "Brave", "Opera", "Opera GX", "Vivaldi", "Yandex"]
MCP_CMD = 'claude mcp add light-browser-1 -- node "%LOCALAPPDATA%\\LightBrowser\\Profile\\ai\\lbai.mjs" mcp -s 1'
V = "10"   # cache-busting version for style.css / app.js

def fmt_num(n, lang):
    return f"{n:,}" if lang == "en" else f"{n:,}".replace(",", " ")

def bench_html(b, lang):
    out = []
    for title, sub, unit, vals, top in b["groups"]:
        rows = []
        for i, (name, v) in enumerate(zip(b["names"], vals)):
            w = max(1.5, v / top * 100)
            rows.append(f'<li{" class=\"me\"" if i == 0 else ""}><span class="bn">{name}</span><span class="bt"><i style="--w:{w:.1f}%"></i></span><b>{fmt_num(v, lang)} <small>{unit}</small></b></li>')
        out.append(f'''        <figure class="bgrp reveal">
          <figcaption><b>{title}</b><span>{sub}</span></figcaption>
          <ul class="bars">{"".join(rows)}</ul>
        </figure>''')
    return "\n".join(out)

def fix_head(head, lang):
    head = head.replace("~2 MB", "~5 MB").replace('"fileSize": "2MB"', '"fileSize": "5MB"')
    head = head.replace("https://lightbrowser.net/screenshot.jpg", "https://lightbrowser.net/img/hero.jpg")
    head = head.replace('<meta name="theme-color" content="#2563eb">',
        '<meta name="theme-color" content="#101114" media="(prefers-color-scheme: dark)">\n  <meta name="theme-color" content="#f5f5f3" media="(prefers-color-scheme: light)">')
    head = re.sub(r'<link rel="stylesheet" href="/style.css\?v=\d+">',
        '<link rel="preload" href="/fonts/Geist-Variable.woff2" as="font" type="font/woff2" crossorigin>\n  <link rel="stylesheet" href="/style.css?v=' + V + '">', head)
    if lang == "ka":
        s = L["ka"]
        head = re.sub(r"<title>.*?</title>", f"<title>{s['title']}</title>", head)
        head = re.sub(r'(<meta name="description" content=")[^"]*', r"\g<1>" + s["desc"], head)
        for k in ("og:title", "twitter:title"):
            head = re.sub(rf'(<meta (?:property|name)="{k}" content=")[^"]*', r"\g<1>" + s["ogt"], head)
        for k in ("og:description", "twitter:description"):
            head = re.sub(rf'(<meta (?:property|name)="{k}" content=")[^"]*', r"\g<1>" + s["ogd"], head)
        head = re.sub(r'("description": ")[^"]*', r"\g<1>" + s["desc"], head)
    return head

def facts(lst):
    return "".join(f"<li>{CHECK}<span>{x}</span></li>" for x in lst)

def build(lang, path):
    s = L[lang]
    src = head_of(path)
    head = fix_head(src[: src.index("</head>")], lang)
    m = s["mock"]; li = s["light"]; ad = s["ads"]; pv = s["priv"]; sy = s["sync"]; ai = s["ai"]; bn = s["bench"]
    bench = bench_html(bn, lang)
    bnotes = "\n".join(f"          <p>{x}</p>" for x in bn["notes"])
    feats = "\n".join(f'        <div><h3>{a}</h3><p>{b}</p></div>' for a, b in ai["feats"])
    nav = "\n".join(f'      <a href="{h}">{t}</a>' for h, t in s["nav"])
    stats = "\n".join(f'        <li><b{f" id=\"{i}\"" if i else ""}>{v}</b><span>{t}</span></li>' for v, t, i in s["stats"])
    life = "".join(f'<li><i></i><b>{a}</b><span>{b}</span></li>' for a, b in li["life"])
    levels = "\n".join(f'          <li style="--i:{n}"><span class="lv-n">{n+1}</span><b>{a}</b><span class="lv-d">{b}</span></li>' for n, (a, b) in enumerate(pv["levels"]))
    extra = "\n".join(f'        <div><h3>{a}</h3><p>{b}</p></div>' for a, b in pv["extra"])
    chips = "".join(f"<li>{b}</li>" for b in BROWSERS)
    more = "\n".join(f'        <div class="mi"><h3>{a}</h3><p>{b}</p></div>' for a, b in s["more"])
    faq = "\n".join(f'        <div class="qa"><h3>{q}</h3><p>{a}</p></div>' for q, a in s["faq"])
    am = ad["m"]
    page = f'''{head}</head>
<body>
  <a class="skip" href="#main">{s["skip"]}</a>
  <header class="top">
    <a class="brand" href="{s["home"]}"><img src="/logo.svg" alt="" width="26" height="26"> Light Browser</a>
    <nav>
{nav}
      <a href="{s["rel"]}">{s["nav_rel"]}</a>
      {s["lang_link"]}
      <button id="theme-toggle" class="theme-btn" type="button" title="{s["theme"]}" aria-label="{s["theme"]}">
        <svg class="ico-sun" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M19.1 4.9l-1.4 1.4M6.3 17.7l-1.4 1.4"/></svg>
        <svg class="ico-moon" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8Z"/></svg>
      </button>
      <a class="btn primary nav-dl" href="#get">{s["nav_dl"]}</a>
    </nav>
  </header>

  <main id="main">
    <section class="hero">
      <p class="eyebrow"><span id="version" class="badge">{s["ver"]}</span><span>{s["eyebrow"]}</span></p>
      <h1>{s["h1"]}</h1>
      <p class="lead">{s["lead"]}</p>
      <div class="hero-cta">
        <a id="hero-dl" class="btn primary big" href="{GH}/download/LightBrowser-Setup.exe" data-linux="{s["cta_linux"]}">{DL}<span>{s["cta"]}</span></a>
        <a class="btn ghost big" href="#get">{s["cta2"]}</a>
      </div>
      <p class="hero-meta" id="hero-meta">{s["meta"]}</p>

      <figure class="stage">
        <div class="shot shot-frame">
          <picture>
            <source type="image/webp" srcset="/img/hero.webp">
            <img src="/img/hero.jpg" width="1584" height="992" alt="{m["alt"]}" fetchpriority="high" decoding="async">
          </picture>
        </div>
        <div class="callout c1" aria-hidden="true"><span class="co-ic co-ad">AD</span>{m["c1"]}</div>
        <div class="callout c2" aria-hidden="true"><span class="co-ic co-ai"><i></i><i></i></span>{m["c2"]}</div>
      </figure>

      <ul class="stats">
{stats}
      </ul>
    </section>

    <section id="light" class="row">
      <div class="row-text">
        <p class="kicker">{li["k"]}</p>
        <h2>{li["h"]}</h2>
        <p class="intro">{li["p"]}</p>
        <ul class="facts">{facts(li["facts"])}</ul>
      </div>
      <figure class="panel reveal">
        <ol class="life">{life}</ol>
        <div class="mem"><span style="--w:100%"></span><span style="--w:46%"></span><span style="--w:8%"></span><span style="--w:2%"></span></div>
      </figure>
    </section>

    <section id="bench" class="row stack bench">
      <div class="row-text">
        <p class="kicker">{bn["k"]}</p>
        <h2>{bn["h"]}</h2>
        <p class="intro">{bn["p"]}</p>
      </div>
      <div class="bench-grid">
{bench}
      </div>
      <div class="bench-notes">
        <p class="bench-method">{bn["method"]}</p>
        <div class="bench-caveats">
{bnotes}
        </div>
      </div>
    </section>

    <section id="ads" class="row rev">
      <div class="row-text">
        <p class="kicker">{ad["k"]}</p>
        <h2>{ad["h"]}</h2>
        <p class="intro">{ad["p"]}</p>
        <ul class="facts">{facts(ad["facts"])}</ul>
      </div>
      <figure class="panel adp reveal" aria-hidden="true">
        <div class="adp-head"><span class="adp-badge">AD</span><span class="adp-site">{am["site"]}</span><span class="adp-count"><b>128</b> {am["count"]}</span></div>
        <div class="adp-row"><span>{am["r1"]}</span><span class="tg on"></span></div>
        <div class="adp-row"><span>{am["r2"]}</span><span class="tg on"></span></div>
        <div class="adp-row"><span>{am["r3"]} <small>{am["r3n"]}</small></span><span class="tg"></span></div>
        <p class="adp-foot"><i></i>{am["foot"]}</p>
      </figure>
    </section>

    <section id="privacy" class="row stack">
      <div class="row-text">
        <p class="kicker">{pv["k"]}</p>
        <h2>{pv["h"]}</h2>
        <p class="intro">{pv["p"]}</p>
      </div>
      <ol class="ladder reveal">
{levels}
      </ol>
      <div class="trio">
{extra}
      </div>
    </section>

    <section id="sync" class="row">
      <div class="row-text">
        <p class="kicker">{sy["k"]}</p>
        <h2>{sy["h"]}</h2>
        <p class="intro">{sy["p"]}</p>
      </div>
      <figure class="panel reveal">
        <p class="pl">{sy["imp"]}</p>
        <ul class="chips">{chips}</ul>
        <p class="pl">{sy["enc"]}</p>
        <p class="enc"><i class="lock"></i>{sy["encv"]}</p>
      </figure>
    </section>

    <section id="ai" class="row stack">
      <div class="row-text">
        <p class="kicker">{ai["k"]}</p>
        <h2>{ai["h"]}</h2>
        <p class="intro">{ai["p"]}</p>
      </div>
      <figure class="clip reveal">
        <div class="clip-frame">
          <video class="clip-v" width="1280" height="800" muted loop playsinline preload="none" poster="/img/agents-poster.webp" aria-label="{ai["clip_alt"]}">
            <source src="/img/agents.mp4" type="video/mp4">
          </video>
        </div>
        <figcaption>{ai["cap"]}</figcaption>
      </figure>
      <div class="trio ai-feats">
{feats}
      </div>
      <div class="mcp">
        <p class="pl">{ai["mcp_l"]}</p>
        <pre><code>{MCP_CMD}</code></pre>
      </div>
    </section>

    <section id="features" class="more">
      <p class="kicker">{s["more_k"]}</p>
      <h2>{s["more_h"]}</h2>
      <div class="more-grid">
{more}
      </div>
    </section>

    <section id="faq" class="faq">
      <h2>{s["faq_h"]}</h2>
      <div class="qas">
{faq}
      </div>
    </section>

    <section id="get" class="get">
      <img src="/logo.svg" alt="" width="64" height="64" class="get-logo">
      <h2>{s["get_h"]}</h2>
      <p class="intro">{s["get_p"]}</p>
      <div class="platforms">
        <div class="plat">
          <div class="plat-h">{WIN}<span>{s["win_t"]}</span></div>
          <a id="download" class="btn primary" href="{GH}/download/LightBrowser-Setup.exe">{DL}{s["win_b"]}</a>
          <a id="portable" class="btn ghost small" href="{GH}/download/LightBrowser.exe">{s["win_p"]}</a>
          <p class="plat-meta" id="details">64-bit</p>
        </div>
        <div class="plat">
          <div class="plat-h">{TUX}<span>{s["lin_t"]}</span></div>
          <a id="deb" class="btn primary" href="{GH}">{DL}{s["lin_b"]}</a>
          <a id="tgz" class="btn ghost small" href="{GH}">{s["lin_p"]}</a>
          <p class="plat-meta" id="linux-details">Ubuntu 24.04+ · Debian 12+ · amd64</p>
        </div>
      </div>
      <p class="verify">{s["verify"]}</p>
      <p class="meta"><a href="{s["rel"]}">{s["whatsnew"]} →</a></p>
    </section>
  </main>

  <footer>
    <a class="madeby" href="https://404friends.ge" target="_blank" rel="noopener">
      <img src="/404friends.png" alt="404 Friends" width="34" height="34">
      <span>{s["madeby"]}<small>404friends.ge</small></span>
    </a>
    <p>{s["foot_links"]}</p>
    <p id="release-notes-link" hidden></p>
  </footer>

  <script src="/app.js?v={V}"></script>
</body>
</html>
'''
    write(path, page)

def write(path, page):
    import os
    full = REPO + "\\" + path.replace("/", "\\")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(page)
    print("wrote", path)

build("en", "index.html")
build("ka", "ka/index.html")

# ---------- /security/ and /ka/security/ (summary of SECURITY.md) ----------
ADV = "https://github.com/ddatunashvili/light_browser/security/advisories/new"
MAIL = "contact@404friends.ge"
SEC = {
"en": dict(
  path="security/index.html", url="https://lightbrowser.net/security/", locale="en_US",
  title="Security — Light Browser", desc="How to report a security problem in Light Browser privately, what to include, what is in scope, and how the browser protects the AI connection, sync and updates.",
  nav=[("/#light", "Speed"), ("/#privacy", "Privacy"), ("/releases/", "Releases")],
  lang_link='<a class="lang" href="/ka/security/" lang="ka" hreflang="ka" title="ქართული">ქარ</a>',
  h1="Security", lead="Found a security problem in Light Browser? Please tell us privately first, so we can fix it before anyone can misuse it.",
  ways=[("GitHub private report", "Preferred", "Open “Report a vulnerability” on the Security tab of ddatunashvili/light_browser. Only the maintainers can see it.", ADV, "Report on GitHub"),
        ("Email", None, f"Write to {MAIL}. Please do not report security problems in a public issue, discussion or pull request.", f"mailto:{MAIL}?subject=Light%20Browser%20security", MAIL)],
  sections=[
    ("What to include", [
      "Your Light Browser version (Settings, About) and your Windows version, or your Linux distribution for the GTK build.",
      "The part of the browser that is affected (see the scope below).",
      "Clear steps to reproduce, or a proof of concept: a small page, script or command line.",
      "What an attacker needs to start with, such as a page you visit, a local program or a network position, and what they can do in the end.",
      "Logs, screenshots or crash details that help. Please remove your own personal data first.",
      "Whether you would like to be credited, and under what name."]),
    ("What happens next", [
      "We confirm that your report arrived, check it and tell you how serious we think it is.",
      "We keep you posted while we work on a fix, and agree on a disclosure date with you. Please give us a fair chance to ship the fix before you publish details.",
      "Only the latest release is supported. The browser updates itself, so fixes go out as a new release rather than as patches for old versions. If you are on an older version, update first and check that the problem is still there."]),
    ("In scope", [
      "<b>The browser</b> on Windows (WebView2) and Linux (WebKitGTK), including internal lb:// pages, privacy modes, downloads and saved passwords and forms.",
      "<b>AI Connection</b>: the local endpoints, per-session keys, isolation between sessions, the lb://ai page and the lbai CLI.",
      "<b>Sync</b>: the end-to-end encryption and the client side of the sync protocol.",
      "<b>Updater</b>: finding, downloading and verifying releases.",
      "<b>Import helper</b> (lbimport.exe): how it is downloaded and verified, and how it reads other browsers' profiles.",
      "<b>Filter lists</b>: hostile list content that causes crashes, code execution or a bypass that affects safety."]),
    ("Out of scope", [
      "Bugs in the engine itself. Report those to Microsoft (MSRC) for WebView2, to Chromium, or to WebKit. If Light Browser makes an engine bug worse, for example by turning off a protection, that part is in scope.",
      "Third-party websites and services, including the sites behind the filter lists.",
      "Attacks that need someone who already runs code as your Windows user or has admin rights.",
      "Missing hardening with no shown impact, self-XSS and social engineering."]),
    ("Safe harbour", [
      "We will not take legal action against people who research and report security problems in good faith under this policy, and we will not ask anyone else to.",
      "Good faith means you test only your own installation, accounts and data, you do not access, change or keep other people's data and stop as soon as you see any, you do not degrade our services such as the sync server, and you report privately and give us reasonable time before disclosure.",
      f"Not sure whether something is allowed? Ask us first at {MAIL}."]),
    ("How it is protected today", [
      "<b>AI Connection.</b> Every agent session has its own server on 127.0.0.1 only, with its own random key. Requests without the key are refused, and so is anything that carries an Origin header, so web pages cannot reach it. A session only sees the tabs it opened. Private tabs, internal pages and the account page are never reachable.",
      "<b>Sync.</b> Everything is sealed on your device with AES-256-GCM. The key is derived from your passphrase with PBKDF2-HMAC-SHA256 at 210,000 iterations. The server stores ciphertext and never sees the passphrase or the keys. Traffic uses TLS 1.2 or 1.3.",
      "<b>Updates.</b> Releases come from GitHub over HTTPS, and every installer must match its published SHA-256 checksum, or it is deleted. Release builds are code-signed when the certificate is configured, but the updater itself checks the SHA-256, not the signature.",
      "<b>Import helper.</b> Reading other browsers' profiles lives in a separate lbimport.exe that is downloaded only when you click Import and refused unless its SHA-256 matches.",
      "<b>Filter lists.</b> Lists are downloaded over HTTPS and parsed only as data, and the main page itself is never blocked."])],
  foot_links='Light Browser · MIT License · <a href="https://github.com/ddatunashvili/light_browser" target="_blank" rel="noopener">GitHub</a> · <a href="/">Home</a> · <a href="/releases/">Releases</a> · <a href="/ka/security/" lang="ka">ქართული</a>',
  madeby='Made by <b>404 Friends</b>', theme="Switch theme", skip="Skip to content", home="/"),
"ka": dict(
  path="ka/security/index.html", url="https://lightbrowser.net/ka/security/", locale="ka_GE",
  title="უსაფრთხოება — Light Browser", desc="როგორ შეგვატყობინოთ Light Browser-ის უსაფრთხოების პრობლემის შესახებ კონფიდენციალურად, რა უნდა მიუთითოთ, რა შედის შემოწმების ფარგლებში და როგორ არის დაცული AI კავშირი, სინქრონიზაცია და განახლებები.",
  nav=[("/ka/#light", "სიჩქარე"), ("/ka/#privacy", "დაცვა"), ("/ka/releases/", "ვერსიები")],
  lang_link='<a class="lang" href="/security/" lang="en" hreflang="en" title="English">EN</a>',
  h1="უსაფრთხოება", lead="იპოვეთ უსაფრთხოების პრობლემა Light Browser-ში? გთხოვთ, ჯერ კონფიდენციალურად შეგვატყობინოთ, რომ გამოვასწოროთ მანამ, სანამ ვინმე ბოროტად გამოიყენებს.",
  ways=[("კონფიდენციალური შეტყობინება GitHub-ზე", "სასურველია", "ddatunashvili/light_browser-ის Security ჩანართზე აირჩიეთ „Report a vulnerability“. შეტყობინებას მხოლოდ პროექტის შემქმნელები ნახავენ.", ADV, "შეტყობინება GitHub-ზე"),
        ("ელფოსტა", None, f"მოგვწერეთ მისამართზე {MAIL}. გთხოვთ, უსაფრთხოების პრობლემებზე საჯარო issue-ს, დისკუსიას ან pull request-ს ნუ გახსნით.", f"mailto:{MAIL}?subject=Light%20Browser%20security", MAIL)],
  sections=[
    ("რა უნდა მიუთითოთ", [
      "Light Browser-ის ვერსია (პარამეტრები → შესახებ) და Windows-ის ვერსია, GTK-ის ვერსიის შემთხვევაში კი Linux-ის დისტრიბუტივი.",
      "ბრაუზერის რომელ ნაწილს ეხება პრობლემა (იხილეთ ქვემოთ).",
      "პრობლემის გამეორების მკაფიო ნაბიჯები ან მაგალითი: პატარა გვერდი, სკრიპტი ან ბრძანება.",
      "რა სჭირდება თავდამსხმელს დასაწყებად — მაგალითად, გვერდი, რომელსაც სტუმრობთ, ლოკალური პროგრამა ან ქსელში პოზიცია — და რისი გაკეთება შეუძლია ბოლოს.",
      "ლოგები, სკრინშოტები ან ავარიის დეტალები, თუ დაგვეხმარება. წინასწარ ამოიღეთ საკუთარი პერსონალური მონაცემები.",
      "გსურთ თუ არა, რომ აღმოჩენა თქვენ მოგეწეროთ, და რა სახელით."]),
    ("რა ხდება შემდეგ", [
      "დაგიდასტურებთ, რომ შეტყობინება მივიღეთ, შევამოწმებთ და გეტყვით, რამდენად სერიოზულად მიგვაჩნია.",
      "გამოსწორებაზე მუშაობისას საქმის კურსში გამყოფებთ, გამოქვეყნების თარიღს კი ერთად შევთანხმდებით. გთხოვთ, დეტალების გასაჯაროებამდე მოგვეცით გონივრული დრო, რომ გამოსწორება გამოვუშვათ.",
      "მხარდაჭერილია მხოლოდ უახლესი ვერსია. ბრაუზერი თავად ახლდება, ამიტომ გამოსწორება ახალ ვერსიაში გამოდის და ძველ ვერსიებს ცალკე არ ვასწორებთ. თუ ძველი ვერსია გაქვთ, ჯერ განაახლეთ და შეამოწმეთ, ისევ მეორდება თუ არა პრობლემა."]),
    ("რა შედის ფარგლებში", [
      "<b>თავად ბრაუზერი</b> Windows-ზე (WebView2) და Linux-ზე (WebKitGTK), მათ შორის შიდა lb:// გვერდები, დაცვის რეჟიმები, ჩამოტვირთვები, შენახული პაროლები და ფორმები.",
      "<b>AI კავშირი</b>: ლოკალური წერტილები, სესიების გასაღებები, სესიების ერთმანეთისგან იზოლაცია, lb://ai გვერდი და lbai CLI.",
      "<b>სინქრონიზაცია</b>: ბოლომდე დაშიფვრა და სინქრონიზაციის პროტოკოლის კლიენტის მხარე.",
      "<b>განახლებები</b>: ახალი ვერსიის პოვნა, ჩამოტვირთვა და შემოწმება.",
      "<b>იმპორტის დამხმარე</b> (lbimport.exe): როგორ ჩამოიტვირთება და მოწმდება, და როგორ კითხულობს სხვა ბრაუზერების პროფილებს.",
      "<b>ფილტრების სიები</b>: მავნე შიგთავსი, რომელიც ავარიას, კოდის გაშვებას ან უსაფრთხოებისთვის საშიშ გვერდის ავლას იწვევს."]),
    ("რა არ შედის ფარგლებში", [
      "თავად ძრავის ხარვეზები. მათ შესახებ შეატყობინეთ Microsoft-ს (MSRC) WebView2-ისთვის, Chromium-ს ან WebKit-ს. თუ Light Browser ძრავის ხარვეზს ამძიმებს, მაგალითად, რომელიმე დაცვის გათიშვით, ეს ნაწილი ფარგლებში შედის.",
      "სხვა საიტები და სერვისები, მათ შორის ფილტრების სიების საიტები.",
      "შეტევები, რომლებსაც სჭირდება, რომ თავდამსხმელი უკვე თქვენი Windows-ის მომხმარებლის სახელით ან ადმინისტრატორის უფლებებით უშვებდეს კოდს.",
      "დამატებითი დაცვის ნაკლებობა დადასტურებული ზიანის გარეშე, self-XSS და სოციალური ინჟინერია."]),
    ("სამართლებრივი გარანტია", [
      "იმ ადამიანების წინააღმდეგ, ვინც ამ წესების მიხედვით, კეთილსინდისიერად იკვლევს და გვატყობინებს უსაფრთხოების პრობლემებს, სამართლებრივ ზომებს არ მივიღებთ და არც სხვას ვთხოვთ ამას.",
      "კეთილსინდისიერება ნიშნავს, რომ ამოწმებთ მხოლოდ საკუთარ ინსტალაციას, ანგარიშებსა და მონაცემებს; სხვის მონაცემებს არ ხსნით, არ ცვლით და არ ინახავთ, ხოლო თუ შემთხვევით დაინახავთ, მაშინვე ჩერდებით; ჩვენს სერვისებს, მაგალითად სინქრონიზაციის სერვერს, ხელს არ უშლით; და გვატყობინებთ კონფიდენციალურად, გამოქვეყნებამდე კი გონივრულ დროს გვაძლევთ.",
      f"არ ხართ დარწმუნებული, დასაშვებია თუ არა რამე? ჯერ გვკითხეთ: {MAIL}."]),
    ("როგორ არის დაცული ახლა", [
      "<b>AI კავშირი.</b> ყოველ სესიას საკუთარი სერვერი აქვს, მხოლოდ 127.0.0.1-ზე, და საკუთარი შემთხვევითი გასაღები. გასაღების გარეშე მოთხოვნა უარყოფილია, ისევე როგორც ყველა მოთხოვნა Origin სათაურით, ამიტომ ვებგვერდები მას ვერ მიწვდება. სესია მხოლოდ საკუთარ ტაბებს ხედავს. პირადი ტაბები, შიდა გვერდები და ანგარიშის გვერდი მისთვის ყოველთვის მიუწვდომელია.",
      "<b>სინქრონიზაცია.</b> ყველაფერი თქვენსავე მოწყობილობაზე იშიფრება AES-256-GCM-ით. გასაღები თქვენი ფრაზიდან PBKDF2-HMAC-SHA256-ით, 210 000 იტერაციით მიიღება. სერვერზე მხოლოდ დაშიფრული მონაცემები ინახება — ფრაზას და გასაღებებს ის ვერასოდეს ხედავს. კავშირი TLS 1.2-ით ან 1.3-ით მყარდება.",
      "<b>განახლებები.</b> ახალი ვერსიები GitHub-იდან HTTPS-ით მოდის და ყოველი ინსტალერი გამოქვეყნებულ SHA-256 საკონტროლო ჯამს უნდა ემთხვეოდეს, თორემ წაიშლება. ვერსიები ციფრული ხელმოწერით იწერება, როცა სერტიფიკატი დაყენებულია, თუმცა განახლების სისტემა თავად SHA-256-ს ამოწმებს და არა ხელმოწერას.",
      "<b>იმპორტის დამხმარე.</b> სხვა ბრაუზერების პროფილების წაკითხვა ცალკე lbimport.exe-ში ხდება, რომელიც მხოლოდ იმპორტზე დაწკაპებისას ჩამოიტვირთება და უარყოფილია, თუ მისი SHA-256 არ ემთხვევა.",
      "<b>ფილტრების სიები.</b> სიები HTTPS-ით ჩამოიტვირთება და მხოლოდ მონაცემებად მუშავდება, თავად მთავარი გვერდი კი არასოდეს იბლოკება."])],
  foot_links='Light Browser · MIT ლიცენზია · <a href="https://github.com/ddatunashvili/light_browser" target="_blank" rel="noopener">GitHub</a> · <a href="/ka/">მთავარი</a> · <a href="/ka/releases/">ვერსიები</a> · <a href="/security/" lang="en">English</a>',
  madeby='ქმნის <b>404 Friends</b>', theme="თემის შეცვლა", skip="მთავარ ნაწილზე გადასვლა", home="/ka/"),
}

def sec_page(lang):
    s = SEC[lang]
    other = SEC["ka" if lang == "en" else "en"]
    en, ka = SEC["en"]["url"], SEC["ka"]["url"]
    nav = "\n".join(f'      <a href="{h}">{t}</a>' for h, t in s["nav"])
    ways = "\n".join(f'''        <div class="plat sec-way">
          <div class="plat-h"><span>{t}</span>{f'<span class="badge">{tag}</span>' if tag else ""}</div>
          <p>{p}</p>
          <a class="btn {"primary" if i == 0 else "ghost"}" href="{href}"{' target="_blank" rel="noopener"' if href.startswith("http") else ""}>{btn}</a>
        </div>''' for i, (t, tag, p, href, btn) in enumerate(s["ways"]))
    secs = "\n".join(f'''    <section class="howto">
      <h2>{h}</h2>
      <ul>{"".join(f"<li>{x}</li>" for x in items)}</ul>
    </section>''' for h, items in s["sections"])
    page = f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{s["title"]}</title>
  <meta name="description" content="{s["desc"]}">
  <meta name="author" content="404 Friends">
  <meta name="robots" content="index, follow">
  <meta name="theme-color" content="#101114" media="(prefers-color-scheme: dark)">
  <meta name="theme-color" content="#f5f5f3" media="(prefers-color-scheme: light)">
  <link rel="canonical" href="{s["url"]}">
  <link rel="alternate" hreflang="en" href="{en}">
  <link rel="alternate" hreflang="ka" href="{ka}">
  <link rel="alternate" hreflang="x-default" href="{en}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{s["url"]}">
  <meta property="og:site_name" content="Light Browser">
  <meta property="og:locale" content="{s["locale"]}">
  <meta property="og:locale:alternate" content="{other["locale"]}">
  <meta property="og:title" content="{s["title"]}">
  <meta property="og:description" content="{s["desc"]}">
  <meta property="og:image" content="https://lightbrowser.net/og-image.png">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" href="/logo.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="/logo.png">
  <link rel="preload" href="/fonts/Geist-Variable.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/style.css?v={V}">
</head>
<body>
  <a class="skip" href="#main">{s["skip"]}</a>
  <header class="top">
    <a class="brand" href="{s["home"]}"><img src="/logo.svg" alt="" width="26" height="26"> Light Browser</a>
    <nav>
{nav}
      {s["lang_link"]}
      <button id="theme-toggle" class="theme-btn" type="button" title="{s["theme"]}" aria-label="{s["theme"]}">
        <svg class="ico-sun" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M19.1 4.9l-1.4 1.4M6.3 17.7l-1.4 1.4"/></svg>
        <svg class="ico-moon" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8Z"/></svg>
      </button>
    </nav>
  </header>

  <main id="main" class="page sec">
    <section class="page-head">
      <h1>{s["h1"]}</h1>
      <p class="lead">{s["lead"]}</p>
      <div class="sec-ways">
{ways}
      </div>
    </section>
{secs}
  </main>

  <footer>
    <a class="madeby" href="https://404friends.ge" target="_blank" rel="noopener">
      <img src="/404friends.png" alt="404 Friends" width="34" height="34">
      <span>{s["madeby"]}<small>404friends.ge</small></span>
    </a>
    <p>{s["foot_links"]}</p>
  </footer>

  <script src="/app.js?v={V}"></script>
</body>
</html>
'''
    write(s["path"], page)

sec_page("en")
sec_page("ka")
