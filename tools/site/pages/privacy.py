# /privacy/: plain-language privacy page (EN + KA + RU).
# The network tables were derived from the browser source (G:\Desktop\light browser project):
#   updater.cpp (GitHub API, hourly, 15 s after launch), privacy_ui.cpp (8 filter lists, 6 h,
#   conditional GET; Tor/pool routing; CNAME checks via cloudflare-dns.com), window.cpp (DoH,
#   disabled SmartScreen/Translate/OptimizationHints), chrome_ui.cpp (shared pool: ReportVisit
#   gated by shareSites + non-private, non-agent tabs; FetchRemoteSuggestionsNow gated by shareSites
#   and private tabs since 1.19.0, commit 924f5af), syncclient.cpp (back.lightbrowser.net, email+password
#   at login, sealed items, history capped at kMaxHistory = 3000, avatar in synced prefs), insights.cpp
#   (insights.json, 400 days; /v1/sites/counts at most every 12 h while shareSites; recommend sends top
#   categories), backend src/geo.mjs + sites.mjs + stats.mjs (country per report, k-anonymity 5/10),
#   backend app.mjs reqSerializer (logs: method + path only), admin.mjs / security.mjs (admin panel), tor.cpp,
#   proxypool.cpp, extensions.cpp (AdGuard, Web Store crx), importclient.cpp, privacypage.h
#   (api.ipify.org on click), linux/main.cpp (5 lists daily, update notice every 6 h).
# No telemetry, crash reporting or install ID exists in src/ or linux/.
from core import ICON, href, page_head, cta_band

SLUG = "privacy/"

C = {
"en": dict(
  title="Privacy levels, Tor and network requests | Light Browser",
  desc="Private browser privacy in plain language: seven privacy levels, what Tor and proxies can and cannot do, and every request Light Browser sends on its own.",
  kicker="Privacy", h1="What stays on your PC, and what leaves it.",
  lead="Plain answers, checked against the browser's own code: what each privacy level changes, what Tor and proxies can and cannot do, and every request the browser makes by itself.",
  toc_label="On this page",
  updated="Last updated 30 November 2026 · Light Browser 1.19.0",
  toc=[("levels", "Privacy levels"), ("tor", "Tor & proxies"), ("personas", "Personas"), ("dashboard", "Dashboard"), ("insights", "Usage insights"), ("network", "What the browser sends"), ("server", "Our server"), ("website", "This website")],
  sum_h="In short",
  sum=["<b>No telemetry.</b> No usage statistics, no crash reports, no install or device ID.",
       "<b>Usage insights stay on this PC.</b> The time and visit figures on lb://insights are kept in a local file and never synced or sent.",
       "<b>Sync is end-to-end encrypted.</b> While you are signed in, bookmarks, passwords, settings and your latest 3,000 history entries sync as ciphertext our server cannot read.",
       "<b>One thing is on by default:</b> shared site suggestions send the domains you visit, without your identity. The server counts them per day and per country and does not keep your IP address. You can turn that off. Details are in the tables below."],

  lv_k="Privacy levels", lv_h="Seven levels, one per tab.",
  lv_p="Each level includes the ones before it. Pick a default on the privacy dashboard, or open any tab directly in a level from the ⋮ menu. Every level has its own color, shown as a badge in the tab strip.",
  lv_cols=["Level", "What it changes", "Good for", "What it costs"],
  levels=[("Normal", "Blocks ads, trackers and crypto-miners, including trackers hidden behind a site's own subdomain. Removes tracking parameters from links, trims the referrer to the site's origin across sites, and sends no cookies to known trackers.", "Everyday browsing where you stay signed in.", "Nothing. This is the fastest level."),
          ("Private", "Like incognito. Cookies, storage, cache and permissions last only as long as the tab. No history, no saved passwords, and downloads leave the list when you close it.", "Checking something without leaving traces, or a second account for a moment.", "You are signed out of everything in that tab. Sites still see your real device and IP."),
          ("Shadow", "Private, plus every site gets its own sealed environment, so a tracker on one site cannot link you to another. The environment switches by itself when you change site.", "Reading many unrelated sites in one tab.", "Slightly slower site switches, and no single sign-on between sites."),
          ("Mask", "Private, plus a standard device. Fingerprinting scripts get the answers of a very common PC: 1920×1080 screen, 8 cores, 8 GB, standard fonts, WebGL and user agent, UTC time zone, with noise on canvas and audio. Device hint headers are removed and known fingerprinting hosts are blocked.", "Sites that track your device instead of cookies.", "Wrong local time on some sites."),
          ("Ghost", "Shadow and Mask together, with a fresh temporary identity in every tab, such as GHOST #A71F. WebRTC goes through relays only.", "Looking like a brand-new visitor for one task.", "The costs of Shadow and Mask combined."),
          ("Disposable", "A Ghost tab whose identity, cookies, storage, cache and download list are deleted the moment it closes.", "One-off visits to sites you do not trust.", "A closed Disposable tab cannot be reopened."),
          ("Ghost Internet", "The whole ladder at once, plus strict header trimming and third-party cookies blocked for every site.", "The most privacy for a whole session.", "Some sites break: sign-ins, embedded video, payments.")],
  lv_note="Private-level tabs are never unloaded to save memory, because their data would be lost. AI agents can never see or use them.",

  tor_k="Tor & proxies", tor_h="What hiding your IP does and does not do.",
  tor_p="Hide my IP on the privacy dashboard routes your tabs through Tor, a pool of free public proxies, or a proxy of your own. Check my IP shows the address sites see.",
  tor=[("Is Light Browser with Tor the same as Tor Browser?", "No. Tor hides your IP address from the sites you visit. Tor Browser also makes every user look the same, and Light Browser's engine is not built for that. Ghost and Mask help, but if your safety depends on staying anonymous, use Tor Browser."),
       ("Does the route apply to one tab or to everything?", "To the whole browser. WebView2 has one network stack, so Tor or a proxy cannot be set per tab or per persona. Switching the route on or off needs one restart."),
       ("Do the browser's own requests go through Tor?", "No. Update checks, filter lists, sync and suggestions use your normal connection and your system's proxy settings. Only the traffic of your tabs goes through the chosen route."),
       ("Are the free proxies safe?", "Treat them as untrusted. They are run by strangers, who can see and change anything that is not encrypted. The browser marks them as untrusted for that reason. Use them for HTTPS sites only, and never sign in through them."),
       ("Can WebRTC reveal my real IP?", "By default, WebRTC only uses your public interface and never exposes local network addresses. Ghost tabs use relays only. With a proxy, turn on the strict WebRTC engine switch in Settings so calls cannot go around it."),
       ("Where do Tor and the proxy lists come from?", "Tor is downloaded from torproject.org the first time you choose it (about 20 MB) and runs as a hidden process. Proxy lists are downloaded from public sources and each proxy is tested before use.")],

  per_k="Personas", per_h="Work and personal, side by side.",
  per_p="Personas are lasting profiles such as Work, Personal or Anonymous. Each has its own cookies, storage, history, permissions and downloads, and several can be open at once.",
  per=[("Personas", "Stay signed in to a work and a personal account on the same site at the same time. Deleting a persona wipes its whole profile."),
       ("Hide me", "Reopen the current page as a Ghost tab with one click."),
       ("Erase trail", "Clear a tab's site data, session permissions and history entries. Identity tabs move to a fresh identity."),
       ("Destroy identity", "Close every tab of one identity, which deletes its environment."),
       ("Session-only permissions", "In private levels, camera, microphone, location, notifications and clipboard permissions are forgotten when the session ends.")],

  db_k="Privacy dashboard", db_h="See who is watching.",
  db_p="Open lb://privacy or click the shield button. For the current tab, the dashboard counts what was stopped and shows how exposed your identity is.",
  db_facts=["Trackers, cookies and scripts blocked", "Fingerprinting attempts, credited to the script that made them", "Tracking links cleaned, referrers trimmed, device hints stripped",
            "Third parties by kind: advertising, analytics, social, crypto-mining, fingerprinting", "A tracker tree that marks trackers hidden behind a site's own subdomain", "Network status: DNS over HTTPS, WebRTC policy, route"],

  ins_k="Usage insights", ins_h="Your usage figures stay on this PC.",
  ins_p="lb://insights (Ctrl+Shift+U) shows how you use the browser. The figures are kept in <code>insights.json</code> in your profile folder for 400 days, and they are never synced or sent. Windows only.",
  ins_facts=["Time per site while a tab is in front and you are at the PC, plus time with audio or video playing", "Visits per site, the hours you browse, downloads and ads blocked per day", "Searches, read from the history on this PC",
             "Private-level tabs, agent tabs and lb:// pages are never counted", "Settings → Keep usage insights on this PC turns it off and deletes the file at once", "The Community tab asks our server only for public statistics, as listed in the table below"],

  net_k="Network", net_h="Everything the browser sends by itself.",
  net_p="These tables list every request Light Browser 1.19.0 makes without you opening a page, taken from the browser's own code. Pages you open, and the extensions you install, make their own requests on top of this. Unless marked Linux, the rows describe Windows.",
  net_cols=["What", "When", "Goes to", "What is sent", "How to turn it off"],
  net_a="Automatic",
  net_b="Only when signed in, or when you use a feature",
  rows_a=[("Update check", "15 seconds after launch, then at most once an hour.", "<code>api.github.com</code>, or <code>github.com</code> when GitHub's rate limit is hit", "A request for the latest release. The user agent is <code>LightBrowser-Updater/1.0</code>: no ID, no version, nothing about you.", "Cannot be turned off. With automatic updates off (Settings → Updates), the browser asks before downloading. Linux: every 6 hours, and it only shows a notice."),
          ("Update download", "When a newer version exists.", "<code>github.com</code> release files", "Nothing. The installer and its SHA-256 checksum are downloaded, and a file that does not match is deleted.", "Turn off automatic updates to be asked first."),
          ("Filter lists", "At launch when the lists are older than 6 hours (checked hourly while running), and when you click Update ad filters now.", "<code>lightbrowser.net</code>, <code>easylist.to</code>, <code>raw.githubusercontent.com</code>, <code>adaway.org</code>, <code>pgl.yoyo.org</code>", "Plain downloads of eight public lists. The browser sends the tag of the copy it already has, so an unchanged list is not sent again.", "Always on, even with the blocker off. Linux: five lists, once a day."),
          ("DNS lookups", "Whenever a page needs a site's address.", "<code>cloudflare-dns.com</code>, over HTTPS", "The names of the sites and files pages load, encrypted on the way. Cloudflare sees them instead of your internet provider.", "No setting. Linux uses your system's DNS."),
          ("Hidden-tracker check", "Once per session for each subdomain a page loads from its own site, such as <code>metrics.example.com</code>.", "<code>cloudflare-dns.com</code>", "That host name, to see whether it secretly points to a tracker.", "No setting. The same names already go to Cloudflare for DNS. Not on Linux."),
          ("Shared suggestions: reports", "After a page loads in a Normal or persona tab, at most once per site per session, sent in batches about every 20 seconds.", "<code>back.lightbrowser.net</code>", "The site's domain, its meta keywords, and its title when you are on the home page. No page address, no search terms, no account, no ID. Never from Private or higher levels or from agent tabs. The server drops mail, banking, messaging and sign-in sites. It adds the report to that domain's count for the day and for your country, which it looks up from your IP address and then discards.", "Settings → Shared site suggestions (on by default). Linux sends the page address without its query, the title and the meta description, once per page."),
          ("Shared suggestions: stars", "When you star a page in a Normal or persona tab, once per site, and when you remove the last star on that site (Windows, since 1.37.0).", "<code>back.lightbrowser.net</code>", "The site's domain and whether the star was added or removed. No page address, no account, no ID. The server keeps only a count per domain.", "Settings → Shared site suggestions."),
          ("Shared suggestions: lookups", "While you type two or more characters in the address bar, after a short pause.", "<code>back.lightbrowser.net</code>", "The text you typed, so the server can return matching sites. Repeated text is answered from a local cache. The server keeps the answer in memory for about a minute and does not log the text.", "The same setting stops it. Since 1.19.0 lookups are also never made from Private or higher levels. In 1.18.0 they ignored the setting."),
          ("Preconnect", "At launch and on the new-tab page (at most once a minute), when you hover a link, and while you type in the address bar.", "The sites themselves: your ~6 most visited sites, the hovered link's site, your search engine", "Only a connection is opened (DNS and the encrypted handshake). Hovering a link on the same site may also load that page into the cache. Other sites are never preloaded.", "Settings → Preconnect. Most-visited sites are never preconnected from private tabs or personas.")],
  rows_b=[("Sync", "Always while signed in: at sign-in, every 2 minutes, when the window regains focus, and after changes.", "<code>back.lightbrowser.net</code>", "At sign-in: your email and account password, over HTTPS. After that: session tokens, data type names, hashed item IDs and encrypted items, including your latest 3,000 history entries and your profile picture (inside the encrypted settings). The server reads your browser version and platform from the request. Never your sync passphrase or keys.", "Sign out on lb://account. There is no switch per data type."),
          ("Insights: categories", "When lb://insights is open, at most every 12 hours, and only while shared site suggestions are on.", "<code>back.lightbrowser.net</code>", "The domains this browser has already reported to the shared pool (up to 500), to get their categories back. The server learns nothing it was not already sent.", "Turn off shared site suggestions or usage insights."),
          ("Insights: Community tab", "When you open the Community tab on lb://insights.", "<code>back.lightbrowser.net</code>", "The period you pick and any search word or country you choose. Recommended sites: the names of your top 3 categories, such as video or news. Sites you shared (signed in only): the list of domains this browser already reported.", "Only when you use it."),
          ("Your extensions on a new PC", "Signed in, when your account lists Web Store extensions this PC does not have yet.", "<code>clients2.google.com</code> (Chrome Web Store)", "The extension's ID and the engine version, the same request Chrome makes.", "Remove the extension, or sign out."),
          ("Import helper", "The first time you click Detect browsers.", "<code>github.com</code> release files", "Nothing. <code>lbimport.exe</code> and its checksum are downloaded and refused unless the SHA-256 matches.", "Happens only when you import."),
          ("Tor", "The first time you choose Tor under Hide my IP.", "<code>aus1.torproject.org</code>, <code>dist.torproject.org</code>, then the Tor network", "The Tor Expert Bundle is downloaded (about 20 MB). After that, your tabs' traffic goes through Tor.", "Choose Direct."),
          ("Free proxy pool", "When you choose the free proxy pool.", "<code>api.proxyscrape.com</code>, <code>raw.githubusercontent.com</code>, then each proxy", "Public proxy lists are downloaded, and each proxy is tested with a connection to <code>www.cloudflare.com</code>.", "Choose another route."),
          ("AdGuard", "When you turn AdGuard on.", "<code>github.com</code> (AdGuard's release)", "The AdGuard extension is downloaded. Once installed, it can make its own requests, like any extension.", "Off by default."),
          ("Adding an extension", "When you install one from the Chrome Web Store.", "<code>clients2.google.com</code>", "The extension's ID.", "Only when you use it."),
          ("Discover page", "When you search on lb://discover.", "<code>back.lightbrowser.net</code>", "The word or category you entered.", "Only when you use it."),
          ("Check my IP", "When you click it on the privacy dashboard.", "<code>api.ipify.org</code>", "A request that returns the IP address sites see.", "Only when you use it.")],
  net_notes=["<b>Every server sees your IP address</b>, ours included. Requests to <code>back.lightbrowser.net</code> pass through Cloudflare first. Our server uses the address in memory for rate limits and the one-off country lookup. It stores only a shortened form, and only for failed sign-ins and blocked requests. Its request logs keep the method, path, status and timing, with no IP address and no query string.",
             "<b>The engine on Windows is Microsoft's.</b> WebView2 is part of Windows and is updated by Microsoft, not by us. We switch off its SmartScreen URL checks, Translate and Optimization Hints, which also means there are no SmartScreen warnings for dangerous sites. What the runtime does beyond that is up to Microsoft."],

  srv_k="Our server", srv_h="What back.lightbrowser.net keeps.",
  srv_p="One server runs sync, the shared site pool and the community statistics. This is what it holds and who can see it.",
  srv=[("Sync accounts", "Your email, a hash of your account password and your encrypted items. For each signed-in device: the browser version, platform and last sync time, plus the days the account synced. Item contents are ciphertext that only your devices can decrypt."),
       ("Site counts", "For each domain: a title, a category, tags and a total. For each day: reports per domain, and reports per domain per country as a 2-letter code such as GE. No IP address, page address, search term or user is stored with a report."),
       ("Public statistics", "The Trends page and lb://insights show a site only after 5 reports and a country only after 10 reports in the chosen period."),
       ("Admin panel", "Our operators see account metadata: email, created date, last sync, device versions and item counts. They can lock or delete an account. They cannot see synced contents, passwords or history, or which sites a person visits or where they are."),
       ("Audit and security logs", "Every admin action is written to an audit log that cannot be edited. Failed sign-ins and blocked requests are stored with a shortened IP address (/24 or /48) and a hashed email."),
       ("Feedback", "Feedback sent to our server is stored with its text, browser version, platform and language, and an email address only if you type one.")],

  web_k="This website", web_h="This website does not track you.",
  web=["Hosted on GitHub Pages. Like any host, GitHub sees the IP address of each visit.", "No cookies, no analytics, no trackers, no ads. Fonts and images are served from this site.",
       "Your browser's local storage keeps two things: your light or dark choice, and the latest release details for 15 minutes.", "Pages that show the current version ask GitHub for the latest release, straight from your browser.",
       "The Trends page loads public statistics from <code>back.lightbrowser.net</code>, straight from your browser. That server sees your IP address and does not log it."],
  links_h="Read more",
  links=[("legal/privacy/", "The full privacy policy"), ("security/", "Security: updates, sync encryption, AI endpoints")],
),
"ka": dict(
  title="კონფიდენციალურობა: დაცვის დონეები, Tor, ქსელი | Light Browser",
  desc="როგორ იცავს Light Browser კონფიდენციალურობას: დაცვის შვიდი დონე, რა შეუძლია Tor-სა და პროქსის და ყველა მოთხოვნა, რომელსაც ბრაუზერი თავად აგზავნის.",
  kicker="კონფიდენციალურობა", h1="რა რჩება თქვენს კომპიუტერზე და რა ტოვებს მას.",
  lead="მარტივი პასუხები, ბრაუზერის კოდთან შემოწმებული: რას ცვლის დაცვის თითოეული დონე, რა შეუძლია და რა არ შეუძლია Tor-სა და პროქსის, და ყველა მოთხოვნა, რომელსაც ბრაუზერი თავისით აგზავნის.",
  toc_label="ამ გვერდზე",
  updated="ბოლო განახლება: 2026 წლის 30 ნოემბერი · Light Browser 1.19.0",
  toc=[("levels", "დაცვის დონეები"), ("tor", "Tor და პროქსი"), ("personas", "პროფილები"), ("dashboard", "დაცვის პანელი"), ("insights", "გამოყენების სტატისტიკა"), ("network", "რას აგზავნის ბრაუზერი"), ("server", "ჩვენი სერვერი"), ("website", "ეს საიტი")],
  sum_h="მოკლედ",
  sum=["<b>ტელემეტრია არ არის.</b> არც გამოყენების სტატისტიკა, არც ავარიების ანგარიშები, არც ინსტალაციის ან მოწყობილობის იდენტიფიკატორი.",
       "<b>გამოყენების სტატისტიკა ამ კომპიუტერზე რჩება.</b> lb://insights-ის მონაცემები დროისა და ვიზიტების შესახებ ლოკალურ ფაილში ინახება და არც სინქრონდება, არც სადმე იგზავნება.",
       "<b>სინქრონიზაცია ბოლომდე დაშიფრულია.</b> სანამ ანგარიშში შესული ხართ, სანიშნეები, პაროლები, პარამეტრები და ისტორიის ბოლო 3 000 ჩანაწერი დაშიფრული სახით სინქრონდება. ჩვენი სერვერი მათ ვერ წაიკითხავს.",
       "<b>ნაგულისხმევად ჩართულია მხოლოდ ერთი რამ:</b> საიტების საერთო შეთავაზებები, რომლებიც თქვენ მიერ მონახულებული საიტების დომენებს აგზავნის, თქვენი ვინაობის გარეშე. სერვერი მათ დღეებისა და ქვეყნების მიხედვით ითვლის, თქვენს IP მისამართს კი არ ინახავს. ამის გამორთვა შეგიძლიათ. დეტალები ქვემოთ, ცხრილებშია."],

  lv_k="დაცვის დონეები", lv_h="შვიდი დონე, თითო ტაბზე.",
  lv_p="ყოველი დონე წინა დონეებსაც მოიცავს. ნაგულისხმევი დონე დაცვის პანელზე აირჩიეთ, ან ნებისმიერი ტაბი ⋮ მენიუდან პირდაპირ სასურველ დონეზე გახსენით. ყოველ დონეს თავისი ფერი აქვს, რომელიც ტაბების ზოლში ნიშნად ჩანს.",
  lv_cols=["დონე", "რას ცვლის", "როდის გამოგადგებათ", "რის ფასად"],
  levels=[("Normal", "ბლოკავს რეკლამას, ტრეკერებს და კრიპტომაინერებს, მათ შორის იმ ტრეკერებსაც, რომლებიც საიტის საკუთარ ქვედომენს ამოეფარნენ. ბმულებიდან სათვალთვალო პარამეტრებს შლის, სხვა საიტებზე გადასვლისას მხოლოდ წყარო საიტის მისამართს გადასცემს და ცნობილ ტრეკერებს cookie-ებს არ უგზავნის.", "ყოველდღიური დათვალიერება, როცა ანგარიშებში შესული გინდათ დარჩეთ.", "არაფრის. ეს ყველაზე სწრაფი დონეა."),
          ("Private", "ინკოგნიტოს მსგავსი რეჟიმი. Cookie-ები, საიტის მონაცემები, ქეში და ნებართვები მხოლოდ ტაბის დახურვამდე ინახება. ისტორია არ იწერება, პაროლები არ ინახება, ჩამოტვირთვები კი დახურვისას სიიდან ქრება.", "რაღაცის შემოწმება კვალის დატოვების გარეშე ან მეორე ანგარიშში ცოტა ხნით შესვლა.", "ამ ტაბში ყველა ანგარიშიდან გამოსული ხართ. საიტები მაინც ხედავენ თქვენს რეალურ მოწყობილობასა და IP-ს."),
          ("Shadow", "Private, დამატებით კი ყოველ საიტს საკუთარი, იზოლირებული გარემო აქვს, ამიტომ ერთ საიტზე მყოფი ტრეკერი თქვენს კვალს მეორეზე ვერ დაუკავშირებს. საიტის შეცვლისას გარემოც თავისით იცვლება.", "ერთ ტაბში ბევრი ერთმანეთთან დაუკავშირებელი საიტის კითხვა.", "საიტებს შორის გადასვლა ოდნავ ნელია, ერთიანი ავტორიზაცია კი საიტებს შორის არ მუშაობს."),
          ("Mask", "Private, დამატებით კი სტანდარტული მოწყობილობა. თვალთვალის სკრიპტები ძალიან გავრცელებული კომპიუტერის პასუხებს იღებენ: ეკრანი 1920×1080, 8 ბირთვი, 8 GB, სტანდარტული შრიფტები, WebGL და user agent, დროის სარტყელი UTC, canvas-სა და აუდიოზე კი ხმაური ემატება. მოწყობილობის შესახებ სათაურები იშლება, ცნობილი თვალთვალის სერვერები კი იბლოკება.", "საიტები, რომლებიც cookie-ების ნაცვლად მოწყობილობის „ანაბეჭდით“ გითვალთვალებენ.", "ზოგიერთ საიტზე ადგილობრივი დრო არასწორად ჩანს."),
          ("Ghost", "Shadow და Mask ერთად, დამატებით კი ყოველ ტაბს ახალი დროებითი იდენტობა აქვს, მაგალითად GHOST #A71F. WebRTC მხოლოდ შუამავალი სერვერებით მუშაობს.", "ერთი საქმისთვის სრულიად ახალ სტუმრად გამოჩენა.", "Shadow-ისა და Mask-ის ფასი ერთად."),
          ("Disposable", "Ghost ტაბი, რომლის იდენტობა, cookie-ები, მონაცემები, ქეში და ჩამოტვირთვების სია დახურვისთანავე იშლება.", "ერთჯერადი ვიზიტი საიტზე, რომელსაც არ ენდობით.", "დახურულ Disposable ტაბს ვეღარ აღადგენთ."),
          ("Ghost Internet", "მთელი კიბე ერთად, დამატებით კი სათაურების მკაცრი შეკვეცა და მესამე მხარის cookie-ების დაბლოკვა ყველა საიტზე.", "მაქსიმალური დაცვა მთელი სესიის განმავლობაში.", "ზოგი საიტი აღარ იმუშავებს: ავტორიზაცია, ჩაშენებული ვიდეო, გადახდები.")],
  lv_note="პირადი დონის ტაბებს ბრაუზერი მეხსიერების დაზოგვის მიზნით არასოდეს ხურავს, რადგან მათი მონაცემები დაიკარგებოდა. AI აგენტებს მათი დანახვა და გამოყენება არასოდეს შეუძლიათ.",

  tor_k="Tor და პროქსი", tor_h="რას აკეთებს IP-ის დამალვა და რას ვერ.",
  tor_p="დაცვის პანელზე „IP-ის დამალვა“ თქვენს ტაბებს Tor-ის, უფასო საჯარო პროქსების ან თქვენივე პროქსის გავლით ატარებს. „ჩემი IP-ის შემოწმება“ გაჩვენებთ მისამართს, რომელსაც საიტები ხედავენ.",
  tor=[("Light Browser Tor-ით იგივეა, რაც Tor Browser?", "არა. Tor თქვენს IP მისამართს საიტებისგან მალავს. Tor Browser ამასთან ერთად ყველა მომხმარებელს ერთნაირად აჩენს, Light Browser-ის ძრავი კი ამისთვის არ არის შექმნილი. Ghost და Mask გეხმარებათ, მაგრამ თუ თქვენი უსაფრთხოება ანონიმურობაზეა დამოკიდებული, გამოიყენეთ Tor Browser."),
       ("მარშრუტი ერთ ტაბზე მოქმედებს თუ ყველაფერზე?", "მთელ ბრაუზერზე. WebView2-ს ერთი ქსელური სტეკი აქვს, ამიტომ Tor-ს ან პროქსის ცალკე ტაბზე ან პროფილზე ვერ დააყენებთ. მარშრუტის ჩართვა-გამორთვას ბრაუზერის ერთი გადატვირთვა სჭირდება."),
       ("ბრაუზერის საკუთარი მოთხოვნებიც Tor-ით მიდის?", "არა. განახლების შემოწმება, ფილტრების სიები, სინქრონიზაცია და შეთავაზებები თქვენს ჩვეულებრივ კავშირს და სისტემის პროქსის პარამეტრებს იყენებს. არჩეულ მარშრუტზე მხოლოდ თქვენი ტაბების ტრაფიკი გადის."),
       ("უფასო პროქსები უსაფრთხოა?", "ჩათვალეთ, რომ არა. მათ უცნობი ადამიანები მართავენ, რომლებსაც დაუშიფრავი ტრაფიკის ნახვაც შეუძლიათ და შეცვლაც. ამიტომ ბრაუზერი მათ არასანდოდ მონიშნავს. გამოიყენეთ მხოლოდ HTTPS საიტებზე და მათი გავლით ანგარიშებში არასოდეს შეხვიდეთ."),
       ("შეუძლია WebRTC-ს ჩემი ნამდვილი IP გამოაჩინოს?", "ნაგულისხმევად WebRTC მხოლოდ საჯარო ინტერფეისს იყენებს და ლოკალური ქსელის მისამართებს არ აჩენს. Ghost ტაბებში ის მხოლოდ შუამავალი სერვერებით მუშაობს. პროქსით სარგებლობისას პარამეტრებში ჩართეთ WebRTC-ის მკაცრი რეჟიმი, რომ ზარებმა პროქსის გვერდის ავლა ვერ შეძლონ."),
       ("საიდან მოდის Tor და პროქსების სიები?", "Tor პირველი არჩევისას torproject.org-იდან ჩამოიტვირთება (დაახლოებით 20 მეგაბაიტი) და დამალულ პროცესად ეშვება. პროქსების სიები საჯარო წყაროებიდან მოდის და ყოველი პროქსი გამოყენებამდე მოწმდება.")],

  per_k="პროფილები", per_h="სამსახური და პირადი, გვერდიგვერდ.",
  per_p="პროფილები (Personas) მუდმივი, სახელდებული გარემოებია, მაგალითად „სამსახური“, „პირადი“ ან „ანონიმური“. თითოეულს საკუთარი cookie-ები, მონაცემები, ისტორია, ნებართვები და ჩამოტვირთვები აქვს, და რამდენიმე ერთდროულად შეიძლება იყოს გახსნილი.",
  per=[("პროფილები", "ერთსა და იმავე საიტზე ერთდროულად შედით სამსახურის და პირადი ანგარიშით. პროფილის წაშლისას მისი ყველა მონაცემი იშლება."),
       ("Hide me", "მიმდინარე გვერდი ერთი დაწკაპებით Ghost ტაბში ხელახლა გაიხსნება."),
       ("კვალის წაშლა", "შლის ტაბის საიტის მონაცემებს, სესიის ნებართვებს და ისტორიის ჩანაწერებს. იდენტობის მქონე ტაბი ახალ იდენტობაზე გადადის."),
       ("იდენტობის განადგურება", "ხურავს ერთი იდენტობის ყველა ტაბს და მასთან ერთად მის გარემოსაც შლის."),
       ("ნებართვები მხოლოდ სესიაზე", "პირად დონეებში კამერის, მიკროფონის, მდებარეობის, შეტყობინებებისა და ბუფერის ნებართვები სესიის დასრულებისას ავიწყდება.")],

  db_k="დაცვის პანელი", db_h="ნახეთ, ვინ გითვალთვალებთ.",
  db_p="გახსენით lb://privacy ან დააწკაპეთ ფარის ღილაკს. მიმდინარე ტაბისთვის პანელი ითვლის, რა დაიბლოკა, და გაჩვენებთ, რამდენად ჩანს თქვენი ვინაობა.",
  db_facts=["დაბლოკილი ტრეკერები, cookie-ები და სკრიპტები", "მოწყობილობის „ანაბეჭდის“ აღების მცდელობები და ის სკრიპტი, ვინც ეს სცადა", "გასუფთავებული ბმულები, შეკვეცილი წყაროს მისამართები, წაშლილი მოწყობილობის მინიშნებები",
            "მესამე მხარეები ტიპების მიხედვით: რეკლამა, ანალიტიკა, სოციალური ქსელები, კრიპტომაინინგი, „ანაბეჭდის“ აღება", "ტრეკერების ხე, სადაც საიტის ქვედომენს ამოფარებული ტრეკერებიც აღნიშნულია", "ქსელის მდგომარეობა: DNS HTTPS-ით, WebRTC-ის წესი, მარშრუტი"],

  ins_k="გამოყენების სტატისტიკა", ins_h="თქვენი მონაცემები ამ კომპიუტერზე რჩება.",
  ins_p="lb://insights (Ctrl+Shift+U) გაჩვენებთ, როგორ იყენებთ ბრაუზერს. მონაცემები 400 დღის განმავლობაში ინახება ფაილში <code>insights.json</code> თქვენი პროფილის საქაღალდეში და არასოდეს სინქრონდება ან იგზავნება. მხოლოდ Windows-ზე.",
  ins_facts=["თითო საიტზე გატარებული დრო, როცა ტაბი წინ არის და კომპიუტერთან ხართ, ასევე აუდიოსა და ვიდეოს დაკვრის დრო", "ვიზიტები საიტების მიხედვით, საათები, როცა ინტერნეტში ხართ, ჩამოტვირთვები და დღეში დაბლოკილი რეკლამა", "ძიებები, ამ კომპიუტერზე შენახული ისტორიიდან ამოკითხული",
             "პირადი დონის ტაბები, აგენტების ტაბები და lb:// გვერდები არასოდეს ითვლება", "პარამეტრები → Keep usage insights on this PC თიშავს ფუნქციას და ფაილს მაშინვე შლის", "Community ჩანართი ჩვენს სერვერს მხოლოდ საჯარო სტატისტიკას სთხოვს, როგორც ქვემოთ, ცხრილშია აღწერილი"],

  net_k="ქსელი", net_h="ყველაფერი, რასაც ბრაუზერი თავისით აგზავნის.",
  net_p="ამ ცხრილებში ჩამოთვლილია ყველა მოთხოვნა, რომელსაც Light Browser 1.19.0 გვერდის გახსნის გარეშე აგზავნის. სია ბრაუზერის კოდის მიხედვით შედგა. თქვენ მიერ გახსნილი გვერდები და დაყენებული გაფართოებები ამის გარდა საკუთარ მოთხოვნებს აგზავნიან. თუ Linux არ არის მითითებული, რიგები Windows-ს ეხება.",
  net_cols=["რა", "როდის", "სად მიდის", "რა იგზავნება", "როგორ გამოვრთოთ"],
  net_a="ავტომატური",
  net_b="მხოლოდ ანგარიშში შესვლისას ან ფუნქციის გამოყენებისას",
  rows_a=[("განახლების შემოწმება", "გაშვებიდან 15 წამში, შემდეგ არაუმეტეს საათში ერთხელ.", "<code>api.github.com</code>, ან <code>github.com</code>, თუ GitHub-ის მოთხოვნების ლიმიტი ამოიწურა", "მოთხოვნა უახლეს ვერსიაზე. User agent არის <code>LightBrowser-Updater/1.0</code>: არც იდენტიფიკატორი, არც ვერსია, არაფერი თქვენ შესახებ.", "ვერ გამოირთვება. თუ ავტომატურ განახლებას გამორთავთ (პარამეტრები → განახლებები), ბრაუზერი ჩამოტვირთვამდე გკითხავთ. Linux: ყოველ 6 საათში და მხოლოდ შეტყობინებას აჩვენებს."),
          ("განახლების ჩამოტვირთვა", "როცა ახალი ვერსია გამოდის.", "<code>github.com</code>, ვერსიის ფაილები", "არაფერი. ჩამოიტვირთება ინსტალერი და მისი SHA-256 საკონტროლო ჯამი, შეუსაბამო ფაილი კი იშლება.", "გამორთეთ ავტომატური განახლება და ბრაუზერი ჯერ გკითხავთ."),
          ("ფილტრების სიები", "გაშვებისას, თუ სიები 6 საათზე ძველია (მუშაობისას ყოველ საათში მოწმდება), და როცა დააჭერთ „ფილტრების განახლებას“.", "<code>lightbrowser.net</code>, <code>easylist.to</code>, <code>raw.githubusercontent.com</code>, <code>adaway.org</code>, <code>pgl.yoyo.org</code>", "რვა საჯარო სიის ჩამოტვირთვა. ბრაუზერი არსებული ასლის ნიშნულს აგზავნის, ამიტომ უცვლელ სიას სერვერი ხელახლა აღარ გზავნის.", "ყოველთვის ჩართულია, გამორთული ბლოკერის დროსაც. Linux: ხუთი სია, დღეში ერთხელ."),
          ("DNS მოთხოვნები", "როცა გვერდს საიტის მისამართის გაგება სჭირდება.", "<code>cloudflare-dns.com</code>, HTTPS-ით", "იმ საიტებისა და ფაილების სახელები, რომლებსაც გვერდები ტვირთავს, გზაში დაშიფრული. მათ თქვენი პროვაიდერის ნაცვლად Cloudflare ხედავს.", "პარამეტრი არ არის. Linux სისტემის DNS-ს იყენებს."),
          ("დამალული ტრეკერების შემოწმება", "სესიაში ერთხელ თითო ქვედომენზე, რომელსაც გვერდი საკუთარი საიტიდან ტვირთავს, მაგალითად <code>metrics.example.com</code>.", "<code>cloudflare-dns.com</code>", "ეს სახელი, რათა გაირკვეს, ფარულად ტრეკერზე ხომ არ მიუთითებს.", "პარამეტრი არ არის. იგივე სახელები DNS-ისთვის ისედაც Cloudflare-ს მიდის. Linux-ზე არ ხდება."),
          ("საერთო შეთავაზებები: შეტყობინებები", "Normal ან პროფილის ტაბში გვერდის ჩატვირთვის შემდეგ, თითო საიტზე სესიაში არაუმეტეს ერთხელ, დაჯგუფებულად, დაახლოებით ყოველ 20 წამში.", "<code>back.lightbrowser.net</code>", "საიტის დომენი, მისი meta საკვანძო სიტყვები და სათაური, თუ მთავარ გვერდზე ხართ. არც გვერდის მისამართი, არც საძიებო სიტყვები, არც ანგარიში, არც იდენტიფიკატორი. Private და უფრო მაღალი დონეებიდან და აგენტების ტაბებიდან არასოდეს. ფოსტის, ბანკის, მესენჯერებისა და ავტორიზაციის საიტებს სერვერი არ ინახავს. შეტყობინებას სერვერი ამ დომენის დღიურ მთვლელს და თქვენი ქვეყნის მთვლელს უმატებს. ქვეყანას თქვენი IP მისამართით ადგენს, მისამართს კი მაშინვე ივიწყებს.", "პარამეტრები → საიტების საერთო შეთავაზებები (ნაგულისხმევად ჩართულია). Linux აგზავნის გვერდის მისამართს query-ის გარეშე, სათაურს და meta აღწერას, თითო გვერდზე ერთხელ."),
          ("საერთო შეთავაზებები: ვარსკვლავები", "როცა Normal ან პროფილის ტაბში გვერდს ვარსკვლავით ინახავთ, თითო საიტზე ერთხელ, და როცა ამ საიტზე ბოლო ვარსკვლავს ხსნით (Windows, 1.37.0-დან).", "<code>back.lightbrowser.net</code>", "საიტის დომენი და ის, ვარსკვლავი დაისვა თუ მოიხსნა. არც გვერდის მისამართი, არც ანგარიში, არც იდენტიფიკატორი. სერვერი დომენზე მხოლოდ რაოდენობას ინახავს.", "პარამეტრები → Shared site suggestions."),
          ("საერთო შეთავაზებები: ძებნა", "მისამართის ზოლში ორი ან მეტი სიმბოლოს აკრეფისას, მცირე პაუზის შემდეგ.", "<code>back.lightbrowser.net</code>", "აკრეფილი ტექსტი, რომ სერვერმა შესაბამისი საიტები დააბრუნოს. განმეორებულ ტექსტზე პასუხი ადგილობრივი ქეშიდან მოდის. სერვერი პასუხს დაახლოებით ერთი წუთით მეხსიერებაში ინახავს, ტექსტს კი ჟურნალში არ იწერს.", "იგივე პარამეტრი თიშავს. 1.19.0-დან ეს მოთხოვნები Private და უფრო მაღალი დონეებიდან აღარასოდეს იგზავნება. 1.18.0-ში პარამეტრი მათ არ თიშავდა."),
          ("წინასწარი დაკავშირება", "გაშვებისას და ახალი ტაბის გვერდზე (წუთში არაუმეტეს ერთხელ), ბმულზე მაუსის მიტანისას და მისამართის ზოლში აკრეფისას.", "თავად საიტები: თქვენი ~6 ყველაზე ხშირად მონახულებული საიტი, ბმულის საიტი, საძიებო სისტემა", "მხოლოდ კავშირი იხსნება (DNS და დაშიფრული კავშირის დამყარება). იმავე საიტის ბმულზე მაუსის მიტანისას გვერდი შეიძლება ქეშშიც ჩაიტვირთოს. სხვა საიტების გვერდები წინასწარ არასოდეს იტვირთება.", "პარამეტრები → Preconnect. ხშირად მონახულებულ საიტებთან კავშირი პირადი ტაბებიდან და პროფილებიდან არასოდეს იხსნება.")],
  rows_b=[("სინქრონიზაცია", "ყოველთვის, სანამ ანგარიშში შესული ხართ: შესვლისას, ყოველ 2 წუთში, ფანჯარაში დაბრუნებისას და ცვლილებების შემდეგ.", "<code>back.lightbrowser.net</code>", "შესვლისას: ელფოსტა და ანგარიშის პაროლი, HTTPS-ით. შემდეგ: სესიის ტოკენები, მონაცემების ტიპის სახელები, ჰეშირებული იდენტიფიკატორები და დაშიფრული ჩანაწერები, მათ შორის ისტორიის ბოლო 3 000 ჩანაწერი და პროფილის სურათი (დაშიფრულ პარამეტრებში). ბრაუზერის ვერსიასა და პლატფორმას სერვერი მოთხოვნიდან კითხულობს. სინქრონიზაციის ფრაზა და გასაღებები არასოდეს.", "გამოდით ანგარიშიდან lb://account-ზე. ცალკეული ტიპის მონაცემების გამორთვა არ შეიძლება."),
          ("სტატისტიკა: კატეგორიები", "როცა lb://insights გახსნილია, არაუმეტეს 12 საათში ერთხელ და მხოლოდ მაშინ, თუ საიტების საერთო შეთავაზებები ჩართულია.", "<code>back.lightbrowser.net</code>", "დომენები, რომლებიც ამ ბრაუზერმა საერთო ბაზას უკვე გაუგზავნა (არაუმეტეს 500), რომ მათი კატეგორიები დაბრუნდეს. სერვერი ახალს ვერაფერს იგებს.", "გამორთეთ საიტების საერთო შეთავაზებები ან გამოყენების სტატისტიკა."),
          ("სტატისტიკა: Community ჩანართი", "როცა lb://insights-ზე Community ჩანართს ხსნით.", "<code>back.lightbrowser.net</code>", "არჩეული პერიოდი და საძიებო სიტყვა ან ქვეყანა, თუ მიუთითებთ. რეკომენდებული საიტებისთვის: თქვენი სამი მთავარი კატეგორიის სახელი, მაგალითად video ან news. გაზიარებული საიტებისთვის (მხოლოდ ანგარიშით): დომენების სია, რომლებიც ამ ბრაუზერმა უკვე გაგზავნა.", "მხოლოდ თქვენი მოქმედებისას."),
          ("გაფართოებები ახალ კომპიუტერზე", "ანგარიშში შესული ყოფნისას, თუ ანგარიშში არის Web Store-ის გაფართოება, რომელიც ამ კომპიუტერზე ჯერ არ დგას.", "<code>clients2.google.com</code> (Chrome Web Store)", "გაფართოების იდენტიფიკატორი და ძრავის ვერსია, ზუსტად ისე, როგორც Chrome აგზავნის.", "წაშალეთ გაფართოება ან გამოდით ანგარიშიდან."),
          ("იმპორტის დამხმარე", "როცა პირველად დააჭერთ „ბრაუზერების მოძებნას“.", "<code>github.com</code>, ვერსიის ფაილები", "არაფერი. ჩამოიტვირთება <code>lbimport.exe</code> და მისი საკონტროლო ჯამი; თუ SHA-256 არ ემთხვევა, ფაილი უარიყოფა.", "ხდება მხოლოდ იმპორტისას."),
          ("Tor", "როცა „IP-ის დამალვაში“ პირველად აირჩევთ Tor-ს.", "<code>aus1.torproject.org</code>, <code>dist.torproject.org</code>, შემდეგ Tor-ის ქსელი", "ჩამოიტვირთება Tor Expert Bundle (დაახლოებით 20 მეგაბაიტი). ამის შემდეგ თქვენი ტაბების ტრაფიკი Tor-ით მიდის.", "აირჩიეთ პირდაპირი კავშირი."),
          ("უფასო პროქსები", "როცა უფასო პროქსების ნაკრებს აირჩევთ.", "<code>api.proxyscrape.com</code>, <code>raw.githubusercontent.com</code>, შემდეგ თითოეული პროქსი", "ჩამოიტვირთება საჯარო სიები, ყოველი პროქსი კი მოწმდება <code>www.cloudflare.com</code>-თან დაკავშირებით.", "აირჩიეთ სხვა მარშრუტი."),
          ("AdGuard", "როცა AdGuard-ს ჩართავთ.", "<code>github.com</code> (AdGuard-ის ვერსია)", "ჩამოიტვირთება AdGuard-ის გაფართოება. დაყენების შემდეგ მას, ნებისმიერი გაფართოების მსგავსად, საკუთარი მოთხოვნების გაგზავნა შეუძლია.", "ნაგულისხმევად გამორთულია."),
          ("გაფართოების დამატება", "როცა Chrome Web Store-იდან გაფართოებას აყენებთ.", "<code>clients2.google.com</code>", "გაფართოების იდენტიფიკატორი.", "მხოლოდ თქვენი მოქმედებისას."),
          ("Discover გვერდი", "როცა lb://discover-ზე ეძებთ.", "<code>back.lightbrowser.net</code>", "თქვენ მიერ შეყვანილი სიტყვა ან კატეგორია.", "მხოლოდ თქვენი მოქმედებისას."),
          ("ჩემი IP-ის შემოწმება", "როცა დაცვის პანელზე ამ ღილაკს დააჭერთ.", "<code>api.ipify.org</code>", "მოთხოვნა, რომელიც აბრუნებს IP მისამართს, რომელსაც საიტები ხედავენ.", "მხოლოდ თქვენი მოქმედებისას.")],
  net_notes=["<b>ყველა სერვერი ხედავს თქვენს IP მისამართს</b>, ჩვენიც. <code>back.lightbrowser.net</code>-ის მოთხოვნები ჯერ Cloudflare-ზე გადის. ჩვენი სერვერი მისამართს მეხსიერებაში იყენებს მოთხოვნების ლიმიტისა და ქვეყნის ერთჯერადი განსაზღვრისთვის. შემოკლებული სახით მას მხოლოდ წარუმატებელი შესვლისა და დაბლოკილი მოთხოვნის შემთხვევაში ინახავს. სერვერის ჟურნალში იწერება მეთოდი, მისამართის გზა, სტატუსი და დრო, IP მისამართისა და query-ის გარეშე.",
             "<b>Windows-ზე ძრავი Microsoft-ისაა.</b> WebView2 Windows-ის ნაწილია და მას Microsoft ანახლებს და არა ჩვენ. ჩვენ მასში ვთიშავთ SmartScreen-ის მიერ მისამართების შემოწმებას, Translate-სა და Optimization Hints-ს. ეს იმასაც ნიშნავს, რომ საშიშ საიტებზე SmartScreen-ის გაფრთხილებები არ გამოჩნდება. დანარჩენს, რასაც ეს ძრავი აკეთებს, Microsoft განსაზღვრავს."],

  srv_k="ჩვენი სერვერი", srv_h="რას ინახავს back.lightbrowser.net.",
  srv_p="ერთი სერვერი ემსახურება სინქრონიზაციას, საიტების საერთო ბაზასა და საზოგადოების სტატისტიკას. აი, რას ინახავს ის და ვის შეუძლია ამის ნახვა.",
  srv=[("სინქრონიზაციის ანგარიშები", "თქვენი ელფოსტა, ანგარიშის პაროლის ჰეში და დაშიფრული ჩანაწერები. ყოველ შესულ მოწყობილობაზე: ბრაუზერის ვერსია, პლატფორმა და ბოლო სინქრონიზაციის დრო, ასევე დღეები, როცა ანგარიში სინქრონდა. ჩანაწერების შინაარსი დაშიფრულია და მისი გაშიფვრა მხოლოდ თქვენს მოწყობილობებს შეუძლიათ."),
       ("საიტების მთვლელები", "თითო დომენზე: სათაური, კატეგორია, თეგები და ჯამური რაოდენობა. თითო დღეზე: შეტყობინებების რაოდენობა დომენების მიხედვით და დომენებისა და ქვეყნების მიხედვით, ქვეყანა ორასოიანი კოდით, მაგალითად GE. შეტყობინებასთან ერთად არ ინახება არც IP მისამართი, არც გვერდის მისამართი, არც საძიებო სიტყვა, არც მომხმარებელი."),
       ("საჯარო სტატისტიკა", "ტენდენციების გვერდი და lb://insights საიტს მხოლოდ 5 შეტყობინების შემდეგ აჩვენებს, ქვეყანას კი არჩეულ პერიოდში 10 შეტყობინების შემდეგ."),
       ("ადმინისტრატორის პანელი", "ჩვენი ოპერატორები ხედავენ ანგარიშის მეტამონაცემებს: ელფოსტას, შექმნის თარიღს, ბოლო სინქრონიზაციას, მოწყობილობების ვერსიებს და ჩანაწერების რაოდენობას. მათ შეუძლიათ ანგარიშის დაბლოკვა ან წაშლა. სინქრონიზებულ შინაარსს, პაროლებს, ისტორიას, ან იმას, ვინ რომელ საიტს სტუმრობს და სად იმყოფება, ისინი ვერ ხედავენ."),
       ("აუდიტისა და უსაფრთხოების ჟურნალები", "ადმინისტრატორის ყოველი მოქმედება აუდიტის ჟურნალში იწერება, რომლის შეცვლაც შეუძლებელია. წარუმატებელი შესვლები და დაბლოკილი მოთხოვნები ინახება შემოკლებული IP მისამართით (/24 ან /48) და ჰეშირებული ელფოსტით."),
       ("უკუკავშირი", "ჩვენს სერვერზე გამოგზავნილი შეტყობინება ინახება ტექსტით, ბრაუზერის ვერსიით, პლატფორმითა და ენით. ელფოსტა მხოლოდ მაშინ, თუ თავად ჩაწერთ.")],

  web_k="ეს საიტი", web_h="ეს საიტი თვალს არ გადევნებთ.",
  web=["საიტი GitHub Pages-ზეა განთავსებული. ნებისმიერი ჰოსტინგის მსგავსად, GitHub ყოველი ვიზიტის IP მისამართს ხედავს.", "არც cookie-ები, არც ანალიტიკა, არც ტრეკერები, არც რეკლამა. შრიფტები და სურათები ამავე საიტიდან იტვირთება.",
       "თქვენი ბრაუზერის ლოკალურ მეხსიერებაში ორი რამ ინახება: ნათელი ან მუქი თემის არჩევანი და უახლესი ვერსიის მონაცემები 15 წუთით.", "გვერდები, რომლებზეც მიმდინარე ვერსია ჩანს, უახლეს ვერსიას GitHub-ს პირდაპირ თქვენი ბრაუზერიდან ეკითხებიან.",
       "ტენდენციების გვერდი საჯარო სტატისტიკას <code>back.lightbrowser.net</code>-იდან პირდაპირ თქვენი ბრაუზერით ტვირთავს. ეს სერვერი თქვენს IP მისამართს ხედავს, მაგრამ ჟურნალში არ იწერს."],
  links_h="დაწვრილებით",
  links=[("legal/privacy/", "კონფიდენციალურობის სრული პოლიტიკა"), ("security/", "უსაფრთხოება: განახლებები, სინქრონიზაციის დაშიფვრა, AI-ის კავშირი")],
),
"ru": dict(
  title="Приватный браузер: уровни защиты и Tor | Light Browser",
  desc="Как Light Browser защищает приватность: семь уровней приватности, что могут и чего не могут Tor и прокси, и все запросы, которые браузер отправляет сам.",
  kicker="Конфиденциальность", h1="Что остаётся на вашем компьютере, а что его покидает.",
  lead="Простые ответы, сверенные с кодом браузера: что меняет каждый уровень приватности, что могут и чего не могут Tor и прокси, и все запросы, которые браузер делает сам.",
  toc_label="На этой странице",
  updated="Последнее обновление: 30 ноября 2026 года · Light Browser 1.19.0",
  toc=[("levels", "Уровни приватности"), ("tor", "Tor и прокси"), ("personas", "Персоны"), ("dashboard", "Панель"), ("insights", "Статистика использования"), ("network", "Что отправляет браузер"), ("server", "Наш сервер"), ("website", "Этот сайт")],
  sum_h="Коротко",
  sum=["<b>Телеметрии нет.</b> Ни статистики использования, ни отчётов о сбоях, ни идентификатора установки или устройства.",
       "<b>Статистика использования остаётся на этом компьютере.</b> Данные о времени и посещениях на lb://insights хранятся в локальном файле, не синхронизируются и никуда не отправляются.",
       "<b>Синхронизация защищена сквозным шифрованием.</b> Пока вы в аккаунте, закладки, пароли, настройки и последние 3 000 записей истории синхронизируются в виде шифротекста, который наш сервер прочитать не может.",
       "<b>По умолчанию включено одно:</b> общие подсказки сайтов отправляют домены посещённых сайтов без данных о вас. Сервер считает их по дням и по странам и не хранит ваш IP-адрес. Это можно отключить. Подробности в таблицах ниже."],

  lv_k="Уровни приватности", lv_h="Семь уровней, для каждой вкладки свой.",
  lv_p="Каждый уровень включает все предыдущие. Выберите уровень по умолчанию на панели приватности или откройте любую вкладку сразу на нужном уровне через меню ⋮. У каждого уровня свой цвет, он виден значком на панели вкладок.",
  lv_cols=["Уровень", "Что меняет", "Когда пригодится", "Чем платите"],
  levels=[("Normal", "Блокирует рекламу, трекеры и криптомайнеры, включая трекеры, спрятанные за собственным поддоменом сайта. Удаляет трекинговые параметры из ссылок, при переходе между сайтами сокращает referrer до адреса сайта и не отправляет cookie известным трекерам.", "Обычный сёрфинг, когда вы хотите оставаться в своих аккаунтах.", "Ничем. Это самый быстрый уровень."),
          ("Private", "Как режим инкогнито. Cookie, хранилище, кеш и разрешения живут, пока открыта вкладка. Истории нет, пароли не сохраняются, а загрузки исчезают из списка при его закрытии.", "Что-то проверить, не оставив следов, или ненадолго зайти во второй аккаунт.", "В этой вкладке вы не авторизованы нигде. Сайты всё равно видят ваше настоящее устройство и IP."),
          ("Shadow", "Private, плюс каждый сайт получает собственную изолированную среду, поэтому трекер на одном сайте не свяжет вас с другим. Среда сама меняется при переходе на другой сайт.", "Чтение множества несвязанных сайтов в одной вкладке.", "Переход между сайтами чуть медленнее, единый вход между сайтами не работает."),
          ("Mask", "Private, плюс стандартное устройство. Скрипты снятия отпечатка получают ответы очень распространённого ПК: экран 1920×1080, 8 ядер, 8 ГБ, стандартные шрифты, WebGL и user agent, часовой пояс UTC, с шумом в canvas и аудио. Заголовки с подсказками об устройстве удаляются, известные хосты снятия отпечатков блокируются.", "Сайты, которые следят по устройству, а не по cookie.", "На некоторых сайтах неверное местное время."),
          ("Ghost", "Shadow и Mask вместе, и в каждой вкладке новая временная личность, например GHOST #A71F. WebRTC идёт только через ретрансляторы.", "Выглядеть совершенно новым посетителем ради одной задачи.", "Издержки Shadow и Mask вместе."),
          ("Disposable", "Вкладка Ghost, у которой личность, cookie, хранилище, кеш и список загрузок удаляются сразу при закрытии.", "Разовые визиты на сайты, которым вы не доверяете.", "Закрытую вкладку Disposable нельзя открыть снова."),
          ("Ghost Internet", "Вся лестница сразу, плюс строгая обрезка заголовков и блокировка сторонних cookie на всех сайтах.", "Максимальная приватность на всю сессию.", "Некоторые сайты ломаются: вход, встроенное видео, платежи.")],
  lv_note="Вкладки приватных уровней никогда не выгружаются ради экономии памяти, потому что их данные пропали бы. ИИ-агенты не могут видеть их или пользоваться ими.",

  tor_k="Tor и прокси", tor_h="Что даёт скрытие IP, а чего не даёт.",
  tor_p="«Скрыть мой IP» на панели приватности пускает трафик вкладок через Tor, пул бесплатных публичных прокси или ваш собственный прокси. «Проверить мой IP» показывает адрес, который видят сайты.",
  tor=[("Light Browser с Tor это то же, что Tor Browser?", "Нет. Tor скрывает ваш IP-адрес от посещаемых сайтов. Tor Browser вдобавок делает всех пользователей одинаковыми, а движок Light Browser для этого не создан. Ghost и Mask помогают, но если ваша безопасность зависит от анонимности, используйте Tor Browser."),
       ("Маршрут действует на одну вкладку или на всё?", "На весь браузер. У WebView2 один сетевой стек, поэтому Tor или прокси нельзя задать для отдельной вкладки или персоны. Чтобы включить или выключить маршрут, нужен один перезапуск."),
       ("Собственные запросы браузера идут через Tor?", "Нет. Проверка обновлений, списки фильтров, синхронизация и подсказки идут через обычное соединение и системные настройки прокси. Через выбранный маршрут идёт только трафик ваших вкладок."),
       ("Бесплатные прокси безопасны?", "Считайте их недоверенными. Их держат незнакомые люди, которые могут видеть и менять всё незашифрованное. Поэтому браузер помечает их как недоверенные. Используйте их только для HTTPS-сайтов и никогда не входите в аккаунты через них."),
       ("Может ли WebRTC раскрыть мой настоящий IP?", "По умолчанию WebRTC использует только публичный интерфейс и не раскрывает адреса локальной сети. Вкладки Ghost используют только ретрансляторы. С прокси включите в настройках строгий режим WebRTC, чтобы звонки не шли в обход."),
       ("Откуда берутся Tor и списки прокси?", "Tor скачивается с torproject.org при первом выборе (около 20 МБ) и работает скрытым процессом. Списки прокси загружаются из публичных источников, и каждый прокси проверяется перед использованием.")],

  per_k="Персоны", per_h="Работа и личное, бок о бок.",
  per_p="Персоны это постоянные профили, например «Работа», «Личное» или «Аноним». У каждой свои cookie, хранилище, история, разрешения и загрузки, и открыть можно несколько сразу.",
  per=[("Персоны", "Оставайтесь одновременно в рабочем и личном аккаунте на одном сайте. Удаление персоны стирает весь её профиль."),
       ("Hide me", "Одним кликом открывает текущую страницу заново во вкладке Ghost."),
       ("Стереть след", "Очищает данные сайта во вкладке, разрешения сессии и записи истории. Вкладки с личностью получают новую."),
       ("Уничтожить личность", "Закрывает все вкладки одной личности, и её среда удаляется."),
       ("Разрешения только на сессию", "На приватных уровнях разрешения на камеру, микрофон, геолокацию, уведомления и буфер обмена забываются в конце сессии.")],

  db_k="Панель приватности", db_h="Смотрите, кто за вами следит.",
  db_p="Откройте lb://privacy или нажмите кнопку со щитом. Для текущей вкладки панель считает, что было остановлено, и показывает, насколько заметна ваша личность.",
  db_facts=["Заблокированные трекеры, cookie и скрипты", "Попытки снять отпечаток, с указанием скрипта, который это сделал", "Очищенные ссылки, сокращённые referrer, удалённые подсказки об устройстве",
            "Третьи стороны по типу: реклама, аналитика, соцсети, криптомайнинг, снятие отпечатков", "Дерево трекеров, где отмечены трекеры за собственным поддоменом сайта", "Состояние сети: DNS по HTTPS, политика WebRTC, маршрут"],

  ins_k="Статистика использования", ins_h="Ваши данные остаются на этом компьютере.",
  ins_p="lb://insights (Ctrl+Shift+U) показывает, как вы пользуетесь браузером. Данные хранятся 400 дней в файле <code>insights.json</code> в папке профиля, не синхронизируются и никуда не отправляются. Только в Windows.",
  ins_facts=["Время на каждом сайте, пока вкладка на переднем плане и вы за компьютером, а также время звука и видео", "Посещения по сайтам, часы, когда вы в сети, загрузки и заблокированная реклама по дням", "Поисковые запросы, прочитанные из истории на этом компьютере",
             "Вкладки приватных уровней, вкладки агентов и страницы lb:// не учитываются", "Настройки → Keep usage insights on this PC выключает функцию и сразу удаляет файл", "Вкладка Community запрашивает у нашего сервера только публичную статистику, как указано в таблице ниже"],

  net_k="Сеть", net_h="Всё, что браузер отправляет сам.",
  net_p="В этих таблицах перечислены все запросы, которые Light Browser 1.19.0 делает без того, чтобы вы открыли страницу. Список составлен по коду браузера. Открытые вами страницы и установленные расширения делают свои запросы сверх этого. Если не указано Linux, строки относятся к Windows.",
  net_cols=["Что", "Когда", "Куда", "Что отправляется", "Как отключить"],
  net_a="Автоматически",
  net_b="Только при входе в аккаунт или при использовании функции",
  rows_a=[("Проверка обновлений", "Через 15 секунд после запуска, затем не чаще раза в час.", "<code>api.github.com</code> или <code>github.com</code>, если исчерпан лимит запросов GitHub", "Запрос последней версии. User agent: <code>LightBrowser-Updater/1.0</code>, без ID, без версии, без данных о вас.", "Не отключается. Если выключить автообновления (Настройки → Обновления), браузер спросит перед загрузкой. Linux: каждые 6 часов, только уведомление."),
          ("Загрузка обновления", "Когда есть новая версия.", "Файлы релизов на <code>github.com</code>", "Ничего. Скачиваются установщик и его контрольная сумма SHA-256, несовпадающий файл удаляется.", "Выключите автообновления, чтобы браузер сначала спрашивал."),
          ("Списки фильтров", "При запуске, если списки старше 6 часов (во время работы проверяется каждый час), и по кнопке «Обновить фильтры рекламы».", "<code>lightbrowser.net</code>, <code>easylist.to</code>, <code>raw.githubusercontent.com</code>, <code>adaway.org</code>, <code>pgl.yoyo.org</code>", "Обычная загрузка восьми публичных списков. Браузер отправляет метку имеющейся копии, поэтому неизменённый список повторно не передаётся.", "Включено всегда, даже при выключенном блокировщике. Linux: пять списков раз в день."),
          ("DNS-запросы", "Когда странице нужен адрес сайта.", "<code>cloudflare-dns.com</code> по HTTPS", "Имена сайтов и файлов, которые загружают страницы, в зашифрованном виде. Их видит Cloudflare вместо вашего провайдера.", "Настройки нет. Linux использует системный DNS."),
          ("Проверка скрытых трекеров", "Раз за сессию для каждого поддомена, с которого страница грузится со своего же сайта, например <code>metrics.example.com</code>.", "<code>cloudflare-dns.com</code>", "Это имя хоста, чтобы узнать, не указывает ли оно тайно на трекер.", "Настройки нет. Те же имена и так уходят в Cloudflare для DNS. В Linux нет."),
          ("Общие подсказки: отчёты", "После загрузки страницы во вкладке Normal или персоны, не чаще раза на сайт за сессию, пакетами примерно каждые 20 секунд.", "<code>back.lightbrowser.net</code>", "Домен сайта, его meta keywords и заголовок, если вы на главной. Без адреса страницы, поисковых запросов, аккаунта и ID. Из уровней Private и выше и из вкладок агентов никогда. Сервер отбрасывает почту, банки, мессенджеры и страницы входа. Отчёт добавляется к счётчику домена за день и к счётчику вашей страны. Страну сервер определяет по IP-адресу, а сам адрес сразу отбрасывает.", "Настройки → Общие подсказки сайтов (включено по умолчанию). Linux отправляет адрес страницы без query, заголовок и meta description, раз на страницу."),
          ("Общие подсказки: звёздочки", "Когда вы отмечаете страницу звёздочкой во вкладке Normal или персоны, один раз на сайт, и когда снимаете последнюю звёздочку с этого сайта (Windows, с 1.37.0).", "<code>back.lightbrowser.net</code>", "Домен сайта и то, поставлена звёздочка или снята. Без адреса страницы, аккаунта и ID. Сервер хранит только число на домен.", "Настройки → Shared site suggestions."),
          ("Общие подсказки: поиск", "Когда вы набираете в адресной строке два символа и больше, после короткой паузы.", "<code>back.lightbrowser.net</code>", "Набранный текст, чтобы сервер вернул подходящие сайты. На повторный текст отвечает локальный кеш. Сервер держит ответ в памяти около минуты и не пишет текст в журнал.", "Отключается той же настройкой. С версии 1.19.0 эти запросы никогда не отправляются с уровней Private и выше. В 1.18.0 настройка на них не действовала."),
          ("Предварительное соединение", "При запуске и на странице новой вкладки (не чаще раза в минуту), при наведении на ссылку и при наборе в адресной строке.", "Сами сайты: ~6 самых посещаемых, сайт ссылки под курсором, ваш поисковик", "Открывается только соединение (DNS и зашифрованное рукопожатие). При наведении на ссылку того же сайта страница может загрузиться в кеш. Страницы других сайтов заранее не загружаются.", "Настройки → Preconnect. С самыми посещаемыми сайтами из приватных вкладок и персон соединение заранее не открывается.")],
  rows_b=[("Синхронизация", "Всегда, пока вы в аккаунте: при входе, каждые 2 минуты, при возврате фокуса окну и после изменений.", "<code>back.lightbrowser.net</code>", "При входе: email и пароль аккаунта по HTTPS. Потом: токены сессии, названия типов данных, хешированные ID записей и зашифрованные записи, включая последние 3 000 записей истории и фото профиля (внутри зашифрованных настроек). Версию браузера и платформу сервер берёт из запроса. Фраза синхронизации и ключи не отправляются никогда.", "Выйдите из аккаунта на lb://account. Отключить отдельные типы данных нельзя."),
          ("Статистика: категории", "Когда открыта страница lb://insights, не чаще раза в 12 часов и только при включённых общих подсказках сайтов.", "<code>back.lightbrowser.net</code>", "Домены, которые этот браузер уже отправил в общую базу (до 500), чтобы получить их категории. Ничего нового сервер не узнаёт.", "Выключите общие подсказки сайтов или статистику использования."),
          ("Статистика: вкладка Community", "Когда вы открываете вкладку Community на lb://insights.", "<code>back.lightbrowser.net</code>", "Выбранный период, а также слово для поиска или страна, если вы их указали. Для рекомендаций: названия трёх ваших главных категорий, например video или news. Для «Ваших сайтов» (только с аккаунтом): список доменов, которые этот браузер уже отправил.", "Только когда вы этим пользуетесь."),
          ("Ваши расширения на новом ПК", "При входе, если в аккаунте есть расширения Web Store, которых на этом ПК ещё нет.", "<code>clients2.google.com</code> (Chrome Web Store)", "ID расширения и версия движка, такой же запрос, как у Chrome.", "Удалите расширение или выйдите из аккаунта."),
          ("Помощник импорта", "При первом нажатии «Найти браузеры».", "Файлы релизов на <code>github.com</code>", "Ничего. Скачиваются <code>lbimport.exe</code> и его контрольная сумма; при несовпадении SHA-256 файл отклоняется.", "Только при импорте."),
          ("Tor", "Когда вы впервые выбираете Tor в «Скрыть мой IP».", "<code>aus1.torproject.org</code>, <code>dist.torproject.org</code>, затем сеть Tor", "Скачивается Tor Expert Bundle (около 20 МБ). После этого трафик ваших вкладок идёт через Tor.", "Выберите «Напрямую»."),
          ("Пул бесплатных прокси", "Когда вы выбираете пул бесплатных прокси.", "<code>api.proxyscrape.com</code>, <code>raw.githubusercontent.com</code>, затем каждый прокси", "Скачиваются публичные списки прокси, и каждый прокси проверяется соединением с <code>www.cloudflare.com</code>.", "Выберите другой маршрут."),
          ("AdGuard", "Когда вы включаете AdGuard.", "<code>github.com</code> (релиз AdGuard)", "Скачивается расширение AdGuard. После установки оно может делать свои запросы, как любое расширение.", "Выключено по умолчанию."),
          ("Установка расширения", "Когда вы ставите расширение из Chrome Web Store.", "<code>clients2.google.com</code>", "ID расширения.", "Только когда вы этим пользуетесь."),
          ("Страница Discover", "Когда вы ищете на lb://discover.", "<code>back.lightbrowser.net</code>", "Введённое слово или категория.", "Только когда вы этим пользуетесь."),
          ("Проверить мой IP", "Когда вы нажимаете эту кнопку на панели приватности.", "<code>api.ipify.org</code>", "Запрос, который возвращает IP-адрес, видимый сайтам.", "Только когда вы этим пользуетесь.")],
  net_notes=["<b>Каждый сервер видит ваш IP-адрес</b>, наш тоже. Запросы к <code>back.lightbrowser.net</code> сначала проходят через Cloudflare. Наш сервер использует адрес в памяти для ограничения частоты запросов и разового определения страны. В сокращённом виде он сохраняется только при неудачном входе и заблокированном запросе. Журнал запросов хранит метод, путь, статус и время ответа, без IP-адреса и без query.",
             "<b>Движок в Windows принадлежит Microsoft.</b> WebView2 входит в Windows и обновляется Microsoft, а не нами. Мы отключаем в нём проверку адресов SmartScreen, Translate и Optimization Hints, поэтому предупреждений SmartScreen об опасных сайтах тоже нет. Что ещё делает среда выполнения, решает Microsoft."],

  srv_k="Наш сервер", srv_h="Что хранит back.lightbrowser.net.",
  srv_p="Один сервер обслуживает синхронизацию, общую базу сайтов и статистику сообщества. Вот что на нём хранится и кто это видит.",
  srv=[("Аккаунты синхронизации", "Ваш email, хеш пароля аккаунта и зашифрованные записи. Для каждого устройства, где выполнен вход: версия браузера, платформа и время последней синхронизации, а также дни, когда аккаунт синхронизировался. Содержимое записей зашифровано, и расшифровать его могут только ваши устройства."),
       ("Счётчики сайтов", "Для каждого домена: заголовок, категория, теги и общее число. За каждый день: отчёты по доменам и отчёты по доменам в разрезе стран, страна в виде двухбуквенного кода, например GE. Вместе с отчётом не хранятся ни IP-адрес, ни адрес страницы, ни поисковый запрос, ни пользователь."),
       ("Публичная статистика", "Страница трендов и lb://insights показывают сайт только после 5 отчётов, а страну только после 10 отчётов за выбранный период."),
       ("Панель администратора", "Наши операторы видят метаданные аккаунта: email, дату создания, последнюю синхронизацию, версии на устройствах и число записей. Они могут заблокировать или удалить аккаунт. Синхронизированное содержимое, пароли, историю, а также то, какие сайты посещает человек и где он находится, они не видят."),
       ("Журналы аудита и безопасности", "Каждое действие администратора записывается в журнал аудита, который нельзя изменить. Неудачные входы и заблокированные запросы сохраняются с сокращённым IP-адресом (/24 или /48) и хешем email."),
       ("Отзывы", "Отзыв, отправленный на наш сервер, хранится с текстом, версией браузера, платформой и языком. Email сохраняется, только если вы сами его укажете.")],

  web_k="Этот сайт", web_h="Этот сайт за вами не следит.",
  web=["Сайт размещён на GitHub Pages. Как и любой хостинг, GitHub видит IP-адрес каждого посещения.", "Без cookie, аналитики, трекеров и рекламы. Шрифты и картинки загружаются с этого же сайта.",
       "Локальное хранилище вашего браузера хранит две вещи: выбор светлой или тёмной темы и данные о последней версии на 15 минут.", "Страницы, где показана текущая версия, запрашивают последний релиз у GitHub прямо из вашего браузера.",
       "Страница трендов загружает публичную статистику с <code>back.lightbrowser.net</code> прямо из вашего браузера. Этот сервер видит ваш IP-адрес, но не пишет его в журнал."],
  links_h="Подробнее",
  links=[("legal/privacy/", "Полная политика конфиденциальности"), ("security/", "Безопасность: обновления, шифрование синхронизации, ИИ-подключения")],
),
}

def tbl(cols, rows, cls=""):
    head = "".join(f"<th>{c}</th>" for c in cols)
    body = "\n".join("          <tr>" + "".join(f'<td data-l="{cols[i]}">{"<b>" + v + "</b>" if i == 0 else v}</td>' for i, v in enumerate(r)) + "</tr>" for r in rows)
    return f'''      <div class="tbl-wrap pv-tbl{cls}">
        <table class="data">
          <thead><tr>{head}</tr></thead>
          <tbody>
{body}
          </tbody>
        </table>
      </div>'''

def sec_h(k, h, p=None):
    intro = f'<p class="intro">{p}</p>' if p else ""
    return f'      <header class="sec-h"><p class="kicker">{k}</p><h2>{h}</h2>{intro}</header>'

def page(lang):
    s = C[lang]
    toc = "".join(f'<a href="#{i}">{t}</a>' for i, t in s["toc"])
    summary = "".join(f"<li>{x}</li>" for x in s["sum"])
    extra = f'''      <p class="updated">{s["updated"]}</p>
      <nav class="toc" aria-label="{s["toc_label"]}">{toc}</nav>
      <div class="summary-box pv-sum"><h2>{s["sum_h"]}</h2><ul>{summary}</ul></div>'''
    ladder = "\n".join(f'        <li style="--i:{n}"><span class="lv-n">{n + 1}</span><b>{lv[0]}</b></li>' for n, lv in enumerate(s["levels"]))
    tor = "\n".join(f'        <div class="qa"><h3>{q}</h3><p>{a}</p></div>' for q, a in s["tor"])
    per = "\n".join(f'        <div class="card"><h3>{h}</h3><p>{p}</p></div>' for h, p in s["per"])
    dbf = "".join(f'<li>{ICON["check"]}<span>{x}</span></li>' for x in s["db_facts"])
    insf = "".join(f'<li>{ICON["check"]}<span>{x}</span></li>' for x in s["ins_facts"])
    srv = "\n".join(f'        <div class="card"><h3>{h}</h3><p>{p}</p></div>' for h, p in s["srv"])
    notes = "\n".join(f"        <p>{x}</p>" for x in s["net_notes"])
    web = "".join(f'<li>{ICON["check"]}<span>{x}</span></li>' for x in s["web"])
    links = "".join(f'<a class="btn ghost" href="{href(sl, lang)}">{t} {ICON["arrow"]}</a>' for sl, t in s["links"])

    main = f'''{page_head(s["kicker"], s["h1"], s["lead"], extra)}
    <section id="levels" class="block pv-sec">
{sec_h(s["lv_k"], s["lv_h"], s["lv_p"])}
      <ol class="ladder pv-ladder reveal" aria-hidden="true">
{ladder}
      </ol>
{tbl(s["lv_cols"], s["levels"], " pv-levels")}
      <p class="tbl-cap">{s["lv_note"]}</p>
    </section>

    <section id="tor" class="block pv-sec">
      <div class="pv-split">
{sec_h(s["tor_k"], s["tor_h"], s["tor_p"])}
        <div class="qas">
{tor}
        </div>
      </div>
    </section>

    <section id="personas" class="block pv-sec">
{sec_h(s["per_k"], s["per_h"], s["per_p"])}
      <div class="cards">
{per}
      </div>
    </section>

    <section id="dashboard" class="block pv-sec">
      <div class="pv-split">
{sec_h(s["db_k"], s["db_h"], s["db_p"])}
        <ul class="facts pv-facts">{dbf}</ul>
      </div>
    </section>

    <section id="insights" class="block pv-sec">
      <div class="pv-split">
{sec_h(s["ins_k"], s["ins_h"], s["ins_p"])}
        <ul class="facts pv-facts">{insf}</ul>
      </div>
    </section>

    <section id="network" class="block pv-sec">
{sec_h(s["net_k"], s["net_h"], s["net_p"])}
      <h3 class="pv-tbl-h">{s["net_a"]}</h3>
{tbl(s["net_cols"], s["rows_a"], " pv-net")}
      <h3 class="pv-tbl-h">{s["net_b"]}</h3>
{tbl(s["net_cols"], s["rows_b"], " pv-net")}
      <div class="pv-notes">
{notes}
      </div>
    </section>

    <section id="server" class="block pv-sec">
{sec_h(s["srv_k"], s["srv_h"], s["srv_p"])}
      <div class="cards">
{srv}
      </div>
    </section>

    <section id="website" class="block pv-sec">
      <div class="pv-split">
{sec_h(s["web_k"], s["web_h"])}
        <div>
          <ul class="facts pv-facts">{web}</ul>
          <p class="pl pv-links-h">{s["links_h"]}</p>
          <div class="pv-links">{links}</div>
        </div>
      </div>
    </section>

{cta_band(lang)}'''
    return dict(title=s["title"], desc=s["desc"], main=main, cls="sub")
