# /privacy/ — plain-language privacy page (EN + KA).
# The network tables were derived from the browser source (G:\Desktop\light browser project):
#   updater.cpp (GitHub API, hourly, 15 s after launch), privacy_ui.cpp (8 filter lists, 6 h,
#   conditional GET; Tor/pool routing; CNAME checks via cloudflare-dns.com), window.cpp (DoH,
#   disabled SmartScreen/Translate/OptimizationHints), chrome_ui.cpp (shared pool: ReportVisit
#   gated by shareSites + non-private tabs; FetchRemoteSuggestionsNow NOT gated on Windows),
#   syncclient.cpp (back.lightbrowser.net, email+password at login, sealed items), tor.cpp,
#   proxypool.cpp, extensions.cpp (AdGuard, Web Store crx), importclient.cpp, privacypage.h
#   (api.ipify.org on click), linux/main.cpp (5 lists daily, update notice every 6 h).
# No telemetry, crash reporting or install ID exists in src/ or linux/.
from core import ICON, href, page_head, cta_band

SLUG = "privacy/"

C = {
"en": dict(
  title="Privacy — Light Browser",
  desc="How Light Browser handles privacy, in plain language: the seven privacy levels, what Tor and proxies can and cannot do, personas, and every request the browser sends on its own.",
  kicker="Privacy", h1="What stays on your PC, and what leaves it.",
  lead="Plain answers, checked against the browser's own code: what each privacy level changes, what Tor and proxies can and cannot do, and every request the browser makes by itself.",
  toc_label="On this page",
  toc=[("levels", "Privacy levels"), ("tor", "Tor & proxies"), ("personas", "Personas"), ("dashboard", "Dashboard"), ("network", "What the browser sends"), ("website", "This website")],
  sum_h="In short",
  sum=["<b>No telemetry.</b> No usage statistics, no crash reports, no install or device ID.",
       "<b>History stays on this PC.</b> It is never synced or shared.",
       "<b>Sync is end-to-end encrypted.</b> Our server stores ciphertext it cannot read.",
       "<b>One thing is on by default:</b> shared site suggestions send the domains you visit, without your identity. You can turn that off. Details are in the table below."],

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

  tor_k="Tor & proxies", tor_h="Hiding your IP, honestly.",
  tor_p="Hide my IP on the privacy dashboard routes your tabs through Tor, a pool of free public proxies, or a proxy of your own. Check my IP shows the address sites see. Here is what that does and does not do.",
  tor=[("Is Light Browser with Tor the same as Tor Browser?", "No. Tor hides your IP address from the sites you visit. Tor Browser also makes every user look the same, and Light Browser's engine is not built for that. Ghost and Mask help, but if your safety depends on staying anonymous, use Tor Browser."),
       ("Does the route apply to one tab or to everything?", "To the whole browser. WebView2 has one network stack, so Tor or a proxy cannot be set per tab or per persona. Switching the route on or off needs one restart."),
       ("Do the browser's own requests go through Tor?", "No. Update checks, filter lists, sync and suggestions use your normal connection and your system's proxy settings. Only the traffic of your tabs goes through the chosen route."),
       ("Are the free proxies safe?", "Treat them as untrusted. They are run by strangers, who can see and change anything that is not encrypted. The browser marks them as untrusted for that reason. Use them for HTTPS sites only, and never sign in through them."),
       ("Can WebRTC reveal my real IP?", "By default, WebRTC only uses your public interface and never exposes local network addresses. Ghost tabs use relays only. With a proxy, turn on the strict WebRTC engine switch in Settings so calls cannot go around it."),
       ("Where do Tor and the proxy lists come from?", "Tor is downloaded from torproject.org the first time you choose it (about 20 MB) and runs as a hidden process. Proxy lists are downloaded from public sources and each proxy is tested before use.")],

  per_k="Personas", per_h="Separate lives, side by side.",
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

  net_k="Network", net_h="Everything the browser sends by itself.",
  net_p="These tables list every request Light Browser makes without you opening a page, taken from the browser's own code. Pages you open, and the extensions you install, make their own requests on top of this. Unless marked Linux, the rows describe Windows.",
  net_cols=["What", "When", "Goes to", "What is sent", "How to turn it off"],
  net_a="Automatic",
  net_b="Only when signed in, or when you use a feature",
  rows_a=[("Update check", "15 seconds after launch, then at most once an hour.", "<code>api.github.com</code>, or <code>github.com</code> when GitHub's rate limit is hit", "A request for the latest release. The user agent is <code>LightBrowser-Updater/1.0</code>: no ID, no version, nothing about you.", "Cannot be turned off. With automatic updates off (Settings → Updates), the browser asks before downloading. Linux: every 6 hours, and it only shows a notice."),
          ("Update download", "When a newer version exists.", "<code>github.com</code> release files", "Nothing. The installer and its SHA-256 checksum are downloaded, and a file that does not match is deleted.", "Turn off automatic updates to be asked first."),
          ("Filter lists", "At launch when the lists are older than 6 hours (checked hourly while running), and when you click Update ad filters now.", "<code>lightbrowser.net</code>, <code>easylist.to</code>, <code>raw.githubusercontent.com</code>, <code>adaway.org</code>, <code>pgl.yoyo.org</code>", "Plain downloads of eight public lists. The browser sends the tag of the copy it already has, so an unchanged list is not sent again.", "Always on, even with the blocker off. Linux: five lists, once a day."),
          ("DNS lookups", "Whenever a page needs a site's address.", "<code>cloudflare-dns.com</code>, over HTTPS", "The names of the sites and files pages load, encrypted on the way. Cloudflare sees them instead of your internet provider.", "No setting. Linux uses your system's DNS."),
          ("Hidden-tracker check", "Once per session for each subdomain a page loads from its own site, such as <code>metrics.example.com</code>.", "<code>cloudflare-dns.com</code>", "That host name, to see whether it secretly points to a tracker.", "No setting. The same names already go to Cloudflare for DNS. Not on Linux."),
          ("Shared suggestions: reports", "After a page loads in a Normal or persona tab, at most once per site per session, sent in batches about every 20 seconds.", "<code>back.lightbrowser.net</code>", "The site's domain, its meta keywords, and its title when you are on the home page. No page address, no search terms, no account, no ID. Never from Private or higher levels. The server drops mail, banking, messaging and sign-in sites.", "Settings → Shared site suggestions. Linux sends the page address without its query, the title and the meta description, once per page."),
          ("Shared suggestions: lookups", "While you type two or more characters in the address bar, after a short pause.", "<code>back.lightbrowser.net</code>", "The text you typed, so the server can return matching sites. Repeated text is answered from a local cache.", "Linux: the same setting stops it. Windows: the setting does not stop lookups yet, and they also happen in private tabs."),
          ("Preconnect", "At launch and on the new-tab page (at most once a minute), when you hover a link, and while you type in the address bar.", "The sites themselves: your ~6 most visited sites, the hovered link's site, your search engine", "Only a connection is opened (DNS and the encrypted handshake). Hovering a link on the same site may also load that page into the cache. Other sites are never preloaded.", "Settings → Preconnect. Most-visited sites are never preconnected from private tabs or personas.")],
  rows_b=[("Sync", "Only while signed in: at sign-in, every 2 minutes, when the window regains focus, and after changes.", "<code>back.lightbrowser.net</code>", "At sign-in: your email and account password, over HTTPS. After that: session tokens, data type names, hashed item IDs and encrypted items. Never your sync passphrase or keys.", "Sign out on lb://account."),
          ("Your extensions on a new PC", "Signed in, when your account lists Web Store extensions this PC does not have yet.", "<code>clients2.google.com</code> (Chrome Web Store)", "The extension's ID and the engine version, the same request Chrome makes.", "Remove the extension, or sign out."),
          ("Import helper", "The first time you click Detect browsers.", "<code>github.com</code> release files", "Nothing. <code>lbimport.exe</code> and its checksum are downloaded and refused unless the SHA-256 matches.", "Happens only when you import."),
          ("Tor", "The first time you choose Tor under Hide my IP.", "<code>aus1.torproject.org</code>, <code>dist.torproject.org</code>, then the Tor network", "The Tor Expert Bundle is downloaded (about 20 MB). After that, your tabs' traffic goes through Tor.", "Choose Direct."),
          ("Free proxy pool", "When you choose the free proxy pool.", "<code>api.proxyscrape.com</code>, <code>raw.githubusercontent.com</code>, then each proxy", "Public proxy lists are downloaded, and each proxy is tested with a connection to <code>www.cloudflare.com</code>.", "Choose another route."),
          ("AdGuard", "When you turn AdGuard on.", "<code>github.com</code> (AdGuard's release)", "The AdGuard extension is downloaded. Once installed, it can make its own requests, like any extension.", "Off by default."),
          ("Adding an extension", "When you install one from the Chrome Web Store.", "<code>clients2.google.com</code>", "The extension's ID.", "Only when you use it."),
          ("Discover page", "When you search on lb://discover.", "<code>back.lightbrowser.net</code>", "The word or category you entered.", "Only when you use it."),
          ("Check my IP", "When you click it on the privacy dashboard.", "<code>api.ipify.org</code>", "A request that returns the IP address sites see.", "Only when you use it.")],
  net_notes=["<b>Every server sees your IP address</b>, ours included. The shared site pool on <code>back.lightbrowser.net</code> stores a domain, a title, a category, tags and a visit count, with no user or device attached.",
             "<b>The engine on Windows is Microsoft's.</b> WebView2 is part of Windows and is updated by Microsoft, not by us. We switch off its SmartScreen URL checks, Translate and Optimization Hints, which also means there are no SmartScreen warnings for dangerous sites. What the runtime does beyond that is up to Microsoft."],

  web_k="This website", web_h="This website does not track you.",
  web=["Hosted on GitHub Pages. Like any host, GitHub sees the IP address of each visit.", "No cookies, no analytics, no trackers, no ads. Fonts and images are served from this site.",
       "Your browser's local storage keeps two things: your light or dark choice, and the latest release details for 15 minutes.", "Pages that show the current version ask GitHub for the latest release, straight from your browser."],
  links_h="Read more",
  links=[("legal/privacy/", "The full privacy policy"), ("security/", "Security: updates, sync encryption, AI endpoints")],
),
"ka": dict(
  title="კონფიდენციალურობა — Light Browser",
  desc="როგორ იცავს Light Browser თქვენს კონფიდენციალურობას, მარტივ ენაზე: დაცვის შვიდი დონე, რა შეუძლია და რა არ შეუძლია Tor-სა და პროქსის, პროფილები და ყველა მოთხოვნა, რომელსაც ბრაუზერი თავად აგზავნის.",
  kicker="კონფიდენციალურობა", h1="რა რჩება თქვენს კომპიუტერზე და რა ტოვებს მას.",
  lead="მარტივი პასუხები, ბრაუზერის კოდთან შემოწმებული: რას ცვლის დაცვის თითოეული დონე, რა შეუძლია და რა არ შეუძლია Tor-სა და პროქსის, და ყველა მოთხოვნა, რომელსაც ბრაუზერი თავისით აგზავნის.",
  toc_label="ამ გვერდზე",
  toc=[("levels", "დაცვის დონეები"), ("tor", "Tor და პროქსი"), ("personas", "პროფილები"), ("dashboard", "დაცვის პანელი"), ("network", "რას აგზავნის ბრაუზერი"), ("website", "ეს საიტი")],
  sum_h="მოკლედ",
  sum=["<b>ტელემეტრია არ არის.</b> არც გამოყენების სტატისტიკა, არც ავარიების ანგარიშები, არც ინსტალაციის ან მოწყობილობის იდენტიფიკატორი.",
       "<b>ისტორია ამ კომპიუტერზე რჩება.</b> ის არასოდეს სინქრონდება და არავის ეგზავნება.",
       "<b>სინქრონიზაცია ბოლომდე დაშიფრულია.</b> ჩვენს სერვერზე ინახება მონაცემები, რომლებსაც ის ვერ წაიკითხავს.",
       "<b>ნაგულისხმევად ჩართულია მხოლოდ ერთი რამ:</b> საიტების საერთო შეთავაზებები, რომლებიც თქვენ მიერ მონახულებული საიტების დომენებს აგზავნის, თქვენი ვინაობის გარეშე. ამის გამორთვა შეგიძლიათ. დეტალები ქვემოთ, ცხრილშია."],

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

  tor_k="Tor და პროქსი", tor_h="IP-ის დამალვა — გულწრფელად.",
  tor_p="დაცვის პანელზე „IP-ის დამალვა“ თქვენს ტაბებს Tor-ის, უფასო საჯარო პროქსების ან თქვენივე პროქსის გავლით ატარებს. „ჩემი IP-ის შემოწმება“ გაჩვენებთ მისამართს, რომელსაც საიტები ხედავენ. აი, რას აკეთებს ეს და რას — არა.",
  tor=[("Light Browser Tor-ით იგივეა, რაც Tor Browser?", "არა. Tor თქვენს IP მისამართს საიტებისგან მალავს. Tor Browser ამასთან ერთად ყველა მომხმარებელს ერთნაირად აჩენს, Light Browser-ის ძრავი კი ამისთვის არ არის შექმნილი. Ghost და Mask გეხმარებათ, მაგრამ თუ თქვენი უსაფრთხოება ანონიმურობაზეა დამოკიდებული, გამოიყენეთ Tor Browser."),
       ("მარშრუტი ერთ ტაბზე მოქმედებს თუ ყველაფერზე?", "მთელ ბრაუზერზე. WebView2-ს ერთი ქსელური სტეკი აქვს, ამიტომ Tor-ს ან პროქსის ცალკე ტაბზე ან პროფილზე ვერ დააყენებთ. მარშრუტის ჩართვა-გამორთვას ბრაუზერის ერთი გადატვირთვა სჭირდება."),
       ("ბრაუზერის საკუთარი მოთხოვნებიც Tor-ით მიდის?", "არა. განახლების შემოწმება, ფილტრების სიები, სინქრონიზაცია და შეთავაზებები თქვენს ჩვეულებრივ კავშირს და სისტემის პროქსის პარამეტრებს იყენებს. არჩეულ მარშრუტზე მხოლოდ თქვენი ტაბების ტრაფიკი გადის."),
       ("უფასო პროქსები უსაფრთხოა?", "ჩათვალეთ, რომ არა. მათ უცნობი ადამიანები მართავენ, რომლებსაც დაუშიფრავი ტრაფიკის ნახვაც შეუძლიათ და შეცვლაც. ამიტომ ბრაუზერი მათ არასანდოდ მონიშნავს. გამოიყენეთ მხოლოდ HTTPS საიტებზე და მათი გავლით ანგარიშებში არასოდეს შეხვიდეთ."),
       ("შეუძლია WebRTC-ს ჩემი ნამდვილი IP გამოაჩინოს?", "ნაგულისხმევად WebRTC მხოლოდ საჯარო ინტერფეისს იყენებს და ლოკალური ქსელის მისამართებს არ აჩენს. Ghost ტაბებში ის მხოლოდ შუამავალი სერვერებით მუშაობს. პროქსით სარგებლობისას პარამეტრებში ჩართეთ WebRTC-ის მკაცრი რეჟიმი, რომ ზარებმა პროქსის გვერდის ავლა ვერ შეძლონ."),
       ("საიდან მოდის Tor და პროქსების სიები?", "Tor პირველი არჩევისას torproject.org-იდან ჩამოიტვირთება (დაახლოებით 20 მეგაბაიტი) და დამალულ პროცესად ეშვება. პროქსების სიები საჯარო წყაროებიდან მოდის და ყოველი პროქსი გამოყენებამდე მოწმდება.")],

  per_k="პროფილები", per_h="ცალკე ცხოვრებები, გვერდიგვერდ.",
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

  net_k="ქსელი", net_h="ყველაფერი, რასაც ბრაუზერი თავისით აგზავნის.",
  net_p="ამ ცხრილებში ჩამოთვლილია ყველა მოთხოვნა, რომელსაც Light Browser გვერდის გახსნის გარეშე აგზავნის. სია ბრაუზერის კოდის მიხედვით შედგა. თქვენ მიერ გახსნილი გვერდები და დაყენებული გაფართოებები ამის გარდა საკუთარ მოთხოვნებს აგზავნიან. თუ Linux არ არის მითითებული, რიგები Windows-ს ეხება.",
  net_cols=["რა", "როდის", "სად მიდის", "რა იგზავნება", "როგორ გამოვრთოთ"],
  net_a="ავტომატური",
  net_b="მხოლოდ ანგარიშში შესვლისას ან ფუნქციის გამოყენებისას",
  rows_a=[("განახლების შემოწმება", "გაშვებიდან 15 წამში, შემდეგ არაუმეტეს საათში ერთხელ.", "<code>api.github.com</code>, ან <code>github.com</code>, თუ GitHub-ის მოთხოვნების ლიმიტი ამოიწურა", "მოთხოვნა უახლეს ვერსიაზე. User agent არის <code>LightBrowser-Updater/1.0</code>: არც იდენტიფიკატორი, არც ვერსია, არაფერი თქვენ შესახებ.", "ვერ გამოირთვება. თუ ავტომატურ განახლებას გამორთავთ (პარამეტრები → განახლებები), ბრაუზერი ჩამოტვირთვამდე გკითხავთ. Linux: ყოველ 6 საათში და მხოლოდ შეტყობინებას აჩვენებს."),
          ("განახლების ჩამოტვირთვა", "როცა ახალი ვერსია გამოდის.", "<code>github.com</code>, ვერსიის ფაილები", "არაფერი. ჩამოიტვირთება ინსტალერი და მისი SHA-256 საკონტროლო ჯამი, შეუსაბამო ფაილი კი იშლება.", "გამორთეთ ავტომატური განახლება და ბრაუზერი ჯერ გკითხავთ."),
          ("ფილტრების სიები", "გაშვებისას, თუ სიები 6 საათზე ძველია (მუშაობისას ყოველ საათში მოწმდება), და როცა დააჭერთ „ფილტრების განახლებას“.", "<code>lightbrowser.net</code>, <code>easylist.to</code>, <code>raw.githubusercontent.com</code>, <code>adaway.org</code>, <code>pgl.yoyo.org</code>", "რვა საჯარო სიის ჩამოტვირთვა. ბრაუზერი არსებული ასლის ნიშნულს აგზავნის, ამიტომ უცვლელ სიას სერვერი ხელახლა აღარ გზავნის.", "ყოველთვის ჩართულია, გამორთული ბლოკერის დროსაც. Linux: ხუთი სია, დღეში ერთხელ."),
          ("DNS მოთხოვნები", "როცა გვერდს საიტის მისამართის გაგება სჭირდება.", "<code>cloudflare-dns.com</code>, HTTPS-ით", "იმ საიტებისა და ფაილების სახელები, რომლებსაც გვერდები ტვირთავს, გზაში დაშიფრული. მათ თქვენი პროვაიდერის ნაცვლად Cloudflare ხედავს.", "პარამეტრი არ არის. Linux სისტემის DNS-ს იყენებს."),
          ("დამალული ტრეკერების შემოწმება", "სესიაში ერთხელ თითო ქვედომენზე, რომელსაც გვერდი საკუთარი საიტიდან ტვირთავს, მაგალითად <code>metrics.example.com</code>.", "<code>cloudflare-dns.com</code>", "ეს სახელი, რათა გაირკვეს, ფარულად ტრეკერზე ხომ არ მიუთითებს.", "პარამეტრი არ არის. იგივე სახელები DNS-ისთვის ისედაც Cloudflare-ს მიდის. Linux-ზე არ ხდება."),
          ("საერთო შეთავაზებები: ანგარიშები", "Normal ან პროფილის ტაბში გვერდის ჩატვირთვის შემდეგ, თითო საიტზე სესიაში არაუმეტეს ერთხელ, დაჯგუფებულად, დაახლოებით ყოველ 20 წამში.", "<code>back.lightbrowser.net</code>", "საიტის დომენი, მისი meta საკვანძო სიტყვები და სათაური, თუ მთავარ გვერდზე ხართ. არც გვერდის მისამართი, არც საძიებო სიტყვები, არც ანგარიში, არც იდენტიფიკატორი. Private და უფრო მაღალი დონეებიდან არასოდეს. ფოსტის, ბანკის, მესენჯერებისა და ავტორიზაციის საიტებს სერვერი არ ინახავს.", "პარამეტრები → საიტების საერთო შეთავაზებები. Linux აგზავნის გვერდის მისამართს query-ის გარეშე, სათაურს და meta აღწერას, თითო გვერდზე ერთხელ."),
          ("საერთო შეთავაზებები: ძებნა", "მისამართის ზოლში ორი ან მეტი სიმბოლოს აკრეფისას, მცირე პაუზის შემდეგ.", "<code>back.lightbrowser.net</code>", "აკრეფილი ტექსტი, რომ სერვერმა შესაბამისი საიტები დააბრუნოს. განმეორებულ ტექსტზე პასუხი ადგილობრივი ქეშიდან მოდის.", "Linux: იგივე პარამეტრი თიშავს. Windows: პარამეტრი ძებნას ჯერ არ თიშავს და ის პირად ტაბებშიც ხდება."),
          ("წინასწარი დაკავშირება", "გაშვებისას და ახალი ტაბის გვერდზე (წუთში არაუმეტეს ერთხელ), ბმულზე მაუსის მიტანისას და მისამართის ზოლში აკრეფისას.", "თავად საიტები: თქვენი ~6 ყველაზე ხშირად მონახულებული საიტი, ბმულის საიტი, საძიებო სისტემა", "მხოლოდ კავშირი იხსნება (DNS და დაშიფრული კავშირის დამყარება). იმავე საიტის ბმულზე მაუსის მიტანისას გვერდი შეიძლება ქეშშიც ჩაიტვირთოს. სხვა საიტების გვერდები წინასწარ არასოდეს იტვირთება.", "პარამეტრები → Preconnect. ხშირად მონახულებულ საიტებთან კავშირი პირადი ტაბებიდან და პროფილებიდან არასოდეს იხსნება.")],
  rows_b=[("სინქრონიზაცია", "მხოლოდ ანგარიშში შესული ყოფნისას: შესვლისას, ყოველ 2 წუთში, ფანჯარაში დაბრუნებისას და ცვლილებების შემდეგ.", "<code>back.lightbrowser.net</code>", "შესვლისას: ელფოსტა და ანგარიშის პაროლი, HTTPS-ით. შემდეგ: სესიის ტოკენები, მონაცემების ტიპის სახელები, ჰეშირებული იდენტიფიკატორები და დაშიფრული ჩანაწერები. სინქრონიზაციის ფრაზა და გასაღებები არასოდეს.", "გამოდით ანგარიშიდან lb://account-ზე."),
          ("გაფართოებები ახალ კომპიუტერზე", "ანგარიშში შესული ყოფნისას, თუ ანგარიშში არის Web Store-ის გაფართოება, რომელიც ამ კომპიუტერზე ჯერ არ დგას.", "<code>clients2.google.com</code> (Chrome Web Store)", "გაფართოების იდენტიფიკატორი და ძრავის ვერსია, ზუსტად ისე, როგორც Chrome აგზავნის.", "წაშალეთ გაფართოება ან გამოდით ანგარიშიდან."),
          ("იმპორტის დამხმარე", "როცა პირველად დააჭერთ „ბრაუზერების მოძებნას“.", "<code>github.com</code>, ვერსიის ფაილები", "არაფერი. ჩამოიტვირთება <code>lbimport.exe</code> და მისი საკონტროლო ჯამი; თუ SHA-256 არ ემთხვევა, ფაილი უარიყოფა.", "ხდება მხოლოდ იმპორტისას."),
          ("Tor", "როცა „IP-ის დამალვაში“ პირველად აირჩევთ Tor-ს.", "<code>aus1.torproject.org</code>, <code>dist.torproject.org</code>, შემდეგ Tor-ის ქსელი", "ჩამოიტვირთება Tor Expert Bundle (დაახლოებით 20 მეგაბაიტი). ამის შემდეგ თქვენი ტაბების ტრაფიკი Tor-ით მიდის.", "აირჩიეთ პირდაპირი კავშირი."),
          ("უფასო პროქსები", "როცა უფასო პროქსების ნაკრებს აირჩევთ.", "<code>api.proxyscrape.com</code>, <code>raw.githubusercontent.com</code>, შემდეგ თითოეული პროქსი", "ჩამოიტვირთება საჯარო სიები, ყოველი პროქსი კი მოწმდება <code>www.cloudflare.com</code>-თან დაკავშირებით.", "აირჩიეთ სხვა მარშრუტი."),
          ("AdGuard", "როცა AdGuard-ს ჩართავთ.", "<code>github.com</code> (AdGuard-ის ვერსია)", "ჩამოიტვირთება AdGuard-ის გაფართოება. დაყენების შემდეგ მას, ნებისმიერი გაფართოების მსგავსად, საკუთარი მოთხოვნების გაგზავნა შეუძლია.", "ნაგულისხმევად გამორთულია."),
          ("გაფართოების დამატება", "როცა Chrome Web Store-იდან გაფართოებას აყენებთ.", "<code>clients2.google.com</code>", "გაფართოების იდენტიფიკატორი.", "მხოლოდ თქვენი მოქმედებისას."),
          ("Discover გვერდი", "როცა lb://discover-ზე ეძებთ.", "<code>back.lightbrowser.net</code>", "თქვენ მიერ შეყვანილი სიტყვა ან კატეგორია.", "მხოლოდ თქვენი მოქმედებისას."),
          ("ჩემი IP-ის შემოწმება", "როცა დაცვის პანელზე ამ ღილაკს დააჭერთ.", "<code>api.ipify.org</code>", "მოთხოვნა, რომელიც აბრუნებს IP მისამართს, რომელსაც საიტები ხედავენ.", "მხოლოდ თქვენი მოქმედებისას.")],
  net_notes=["<b>ყველა სერვერი ხედავს თქვენს IP მისამართს</b>, ჩვენიც. საიტების საერთო სია <code>back.lightbrowser.net</code>-ზე ინახავს დომენს, სათაურს, კატეგორიას, თეგებს და ვიზიტების რაოდენობას, ყოველგვარი მომხმარებლისა თუ მოწყობილობის მითითების გარეშე.",
             "<b>Windows-ზე ძრავი Microsoft-ისაა.</b> WebView2 Windows-ის ნაწილია და მას Microsoft ანახლებს და არა ჩვენ. ჩვენ მასში ვთიშავთ SmartScreen-ის მიერ მისამართების შემოწმებას, Translate-სა და Optimization Hints-ს. ეს იმასაც ნიშნავს, რომ საშიშ საიტებზე SmartScreen-ის გაფრთხილებები არ გამოჩნდება. დანარჩენს, რასაც ეს ძრავი აკეთებს, Microsoft განსაზღვრავს."],

  web_k="ეს საიტი", web_h="ეს საიტი თვალს არ გადევნებთ.",
  web=["საიტი GitHub Pages-ზეა განთავსებული. ნებისმიერი ჰოსტინგის მსგავსად, GitHub ყოველი ვიზიტის IP მისამართს ხედავს.", "არც cookie-ები, არც ანალიტიკა, არც ტრეკერები, არც რეკლამა. შრიფტები და სურათები ამავე საიტიდან იტვირთება.",
       "თქვენი ბრაუზერის ლოკალურ მეხსიერებაში ორი რამ ინახება: ნათელი ან მუქი თემის არჩევანი და უახლესი ვერსიის მონაცემები 15 წუთით.", "გვერდები, რომლებზეც მიმდინარე ვერსია ჩანს, უახლეს ვერსიას GitHub-ს პირდაპირ თქვენი ბრაუზერიდან ეკითხებიან."],
  links_h="დაწვრილებით",
  links=[("legal/privacy/", "კონფიდენციალურობის სრული პოლიტიკა"), ("security/", "უსაფრთხოება: განახლებები, სინქრონიზაციის დაშიფვრა, AI-ის კავშირი")],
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
    extra = f'''      <nav class="toc" aria-label="{s["toc_label"]}">{toc}</nav>
      <div class="summary-box pv-sum"><h2>{s["sum_h"]}</h2><ul>{summary}</ul></div>'''
    ladder = "\n".join(f'        <li style="--i:{n}"><span class="lv-n">{n + 1}</span><b>{lv[0]}</b></li>' for n, lv in enumerate(s["levels"]))
    tor = "\n".join(f'        <div class="qa"><h3>{q}</h3><p>{a}</p></div>' for q, a in s["tor"])
    per = "\n".join(f'        <div class="card"><h3>{h}</h3><p>{p}</p></div>' for h, p in s["per"])
    dbf = "".join(f'<li>{ICON["check"]}<span>{x}</span></li>' for x in s["db_facts"])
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
