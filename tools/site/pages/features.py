# /features/: the complete feature tour (EN + KA + RU).
# Facts come from the browser repo (README.md, src/*), checked against 1.19.0 (insights.cpp, account_ui.cpp, syncclient.*). Timings checked in code:
# freeze 3 s after leaving a tab (kSuspendAfterMs), unload 10 min, deep sleep 3 min minimized.
from core import ICON, href, label, page_head, cta_band

SLUG = "features/"

LIFE = {"en": [("Active", "now"), ("Frozen", "3 s"), ("Unloaded", "10 min"), ("Engine off", "3 min minimized")],
        "ka": [("აქტიური", "ახლა"), ("გაყინული", "3 წმ"), ("გადმოტვირთული", "10 წთ"), ("ძრავი გათიშულია", "ჩაკეცვიდან 3 წთ")],
        "ru": [("Активна", "сейчас"), ("Заморожена", "3 с"), ("Выгружена", "10 мин"), ("Движок выключен", "3 мин свёрнуто")]}
LISTS = ["lightbrowser.net", "EasyList", "EasyPrivacy", "Fanboy Social", "NoCoin", "StevenBlack hosts", "AdAway", "Peter Lowe's list"]
LEVELS = ["Normal", "Private", "Shadow", "Mask", "Ghost", "Disposable", "Ghost Internet"]
BROWSERS = ["Chrome", "Edge", "Brave", "Opera", "Opera GX", "Vivaldi", "Yandex", "Firefox"]

C = {
"en": dict(
  title="Features: ad blocker, tab sleeping, sync | Light Browser",
  desc="Every feature of Light Browser for Windows and Linux: tab sleeping, built-in ad blocker, seven privacy levels, password manager, encrypted sync, AI agents.",
  kicker="Features", h1="Everything in the 8 MB.",
  lead="A full tour of what Light Browser does today on Windows and Linux. Everything on this page is built in, with no add-ons to install.",
  toc_label="On this page",
  toc=[("speed", "Speed & memory"), ("blocking", "Ad blocking"), ("privacy", "Privacy"), ("everyday", "Everyday browsing"),
       ("sync", "Sync & import"), ("ai", "AI agents"), ("dev", "For developers"), ("reliability", "Reliability"), ("linux", "Linux")],
  shot_alt="Light Browser 1.18.0 on Windows in dark mode. GitHub Trending is open in front, next to two AI agent tabs marked with purple and blue bars.",
  shot_cap="Light Browser 1.18.0 on Windows 11, dark theme.",

  speed_k="Speed & memory", speed_h="Tabs you are not using stop costing you.",
  speed_p="Light Browser draws pages with the engine your system already has: WebView2 on Windows, WebKitGTK on Linux. Its own code makes that engine do less: a tab you leave steps down in stages and comes back on click.",
  speed_facts=["Opens in 0.17 s on a fresh profile", "Music keeps playing in a background tab", "Every timing can be changed in Settings"],
  speed=[("RAM Battle", "A real test, not an estimate. One button opens your pages in Light Browser and in the Chrome, Edge, Brave and Opera on your PC, measures the memory of each and shows the result. When we lose, it says so."),
         ("Freeze on leave", "A background tab that is not playing audio or video is frozen about 3 seconds after you switch away: no timers, no scripts, almost no CPU. One click and it runs again."),
         ("Unload after 10 minutes", "An idle background tab is unloaded and its memory returned to Windows. Tabs with unsaved input, playing media or recent use are skipped. Unloaded tabs show ❄ and reload on click."),
         ("Deep sleep", "After about 3 minutes minimized, the whole engine shuts down and only the small window shell stays. Restore the window and the tab reloads. Skipped while a tab plays audio, is in a call or holds unsaved input."),
         ("Calls never freeze", "Google Meet, Zoom, Teams, Webex, Jitsi, Discord and other meeting sites are never frozen, unloaded or put to deep sleep, even minimized for hours in a silent call. Any other site using your microphone, camera or screen share stays awake too."),
         ("Your memory limit", "Set a RAM limit in the resource monitor. Above it, the browser freezes background tabs, then unloads them oldest first, then trims the current page. The first-run wizard suggests 40% of your RAM."),
         ("Lazy session restore", "Last session's tabs come back as sleeping placeholders. Only the tab you open starts a page process."),
         ("Lazy background tabs", "Pages that load in the background hold back images, frames and autoplay until you look at them. Playback you started yourself is not touched."),
         ("No white flash", "Before a page paints, the tab shows a dark background instead of flashing white. Once it loads, pages without a background of their own get a soft white, not a glaring one."),
         ("Soft white pages", "Bright white sites are dimmed by about 4 %, evenly, so long reading is easier on the eyes. Dark sites, printing and full-screen video stay as they are. On by default, one switch in Settings."),
         ("Engine switches", "Settings lists the engine options in plain words: GPU rasterization, parallel downloads, QUIC off, autoplay blocking, no tracking pings, Privacy Sandbox ad APIs off. The recommended ones are on from the start."),
         ("Resource monitor", "Ctrl+Shift+M shows live CPU, RAM, GPU and GPU memory for every tab, extension and engine process. A tab over 250 MB gets a red dot in the tab strip; click it to free the tab.")],

  ads_k="Ad & tracker blocking", ads_h="Ads are stopped before they load.",
  ads_p="Every request goes through the built-in blocker. It uses Brave's open-source adblock-rust engine and the full EasyList, so it reads the same filter syntax as the big blocking extensions.",
  ads_lists="Filter lists, refreshed every 6 hours",
  ads=[("Cookie banners, rejected", "Consent pop-ups are answered for you, always with no. It knows the major consent platforms, never clicks Accept, and leaves a banner alone if there is no way to refuse. Site not working after a no? Press <b>Undo</b> on the note, or pick it in the <b>AD</b> menu: the site forgets the answer, reloads, and you choose yourself. Your login stays."),
         ("YouTube without ads", "Ad slots are removed from the player's data before it starts, so there is nothing to skip. Anything stitched into the stream is muted and fast-forwarded, and the “ad blockers are not allowed” dialog is removed."),
       ("Spotify and Twitch", "The Spotify web player and Twitch are muted while an ad plays."),
       ("Pop-ups and redirects", "Windows a page tries to open without your click are dropped. Pop-ups can be allowed per site."),
       ("Hidden ad boxes", "EasyList's element-hiding rules remove empty ad frames and banners. Each rule is checked first, so a broken rule cannot break the page."),
       ("Tracker tree", "The eye button counts the third parties on the page. Click it to see who loads whom: red is blocked, green is an allowed service, grey is any other third party."),
       ("Off for one site", "The AD button shows the live blocked count. From there, turn blocking off for one site, switch element hiding, or update the filters now."),
       ("Lists that stay current", "Eight lists, including EasyList, EasyPrivacy and our own rules for video sites. Unchanged lists are not downloaded again."),
       ("AdGuard, if you want it", "Settings can add the AdGuard extension as a second engine. It is off by default: it uses about 200 MB, and the built-in blocker already covers EasyList.")],

  priv_k="Privacy", priv_h="Choose how private each tab is.",
  priv_p="Seven levels, from blocking trackers to an identity that disappears with the tab. Each level adds to the ones before it, and every tab shows its level as a colored badge. Tor, proxies, personas and a privacy dashboard are built in.",
  priv_more="How privacy works, level by level",

  day_k="Everyday browsing", day_h="The small things you use every day.",
  day=[("Time Machine", "Scrub back through your day like a video. Pick any moment, see a picture of the page and every tab you had, and bring them all back. Off until you turn it on; encrypted on your PC, kept for 7 days, never for private tabs. Ctrl+Shift+Y."),
         ("Tidy tabs in one click", "Dozens of open tabs become named groups by site and topic, with one-click Undo. It finds duplicates too, and can move tabs you have not touched for days to a searchable archive. Nothing leaves your PC."),
         ("Translate to Georgian", "Pages and video captions in Georgian, whole sentences at a time, with links kept. Free, about 5,000 characters a day. The text goes to the MyMemory service, so the browser asks you first."),
         ("Open documents", "PDF, Word, Excel, PowerPoint and CSV files open in a tab: press Ctrl+O, drop a file on the window or pick Light Browser under Open with. Nothing is uploaded; the file never leaves your PC."),
         ("Sign PDFs", "Draw, type or upload your signature, place it on any page, move and resize it, add the date or a line of text, and save a signed copy. Your last signature is remembered."),
         ("Edit Word and Excel", "Change text, headings and lists in a .docx, or cells, formulas, rows and sheets in an .xlsx or .csv, then save a new file. Every save goes through Save as, so the original stays untouched."),
         ("An address bar that finishes", "Type “you”, press Enter, and you are on YouTube. Suggestions come from your bookmarks and history, and from a shared pool of sites other users visit."),
       ("Find a page by its words", "Type a few words in any order and the address bar finds the page: “404 facebook” brings up the 404 Friends page on Facebook. It looks through your history and bookmarks, by site name, title and address. Type an address instead, and you get matching addresses."),
       ("Open it or search for it", "Type or paste an address and choose: go to the site, or search the web for that address. Ctrl+Backspace deletes one word at a time. On Windows."),
       ("Search engines and keywords", "Google, Bing, DuckDuckGo, Brave, Yandex, Ecosia or any URL with %s. 24 keywords are built in: “yt lofi”, “w rust”, “gh light browser”, “!maps tbilisi”."),
       ("Tabs your way", "Pin, group in six colors, duplicate, unload or close the rest. From 10 tabs on (you choose the number), the strip turns into a vertical list."),
       ("Drag tabs out", "Drag a tab out of the strip, or right-click and choose Move to new window. Its privacy level or persona goes with it."),
       ("Find in page", "Ctrl+F with a live match count. F3 and Shift+F3 step through the matches."),
       ("Downloads", "Speed, progress, pause, resume and cancel, open or show in folder. Pick a folder or be asked every time. Ctrl+J."),
       ("Dark mode for every site", "Sites with their own dark theme switch to it. The rest are darkened as they are drawn, with images and video left alone. Turn it on in Settings or the ⋮ menu."),
       ("Chrome Web Store extensions", "Install from the Chrome Web Store, a .zip or a .crx. The Extensions page shows each one's live CPU and memory in green, amber or red."),
       ("Extensions in private tabs", "Your extensions also run in Private and Shadow tabs, in throwaway profiles that are deleted when the last tab closes. Mask, Ghost and Disposable tabs stay extension-free."),
       ("Password manager", "Saves, fills and generates passwords. Search, reveal, copy and delete; a delete reaches your other devices too. Ctrl+Shift+P."),
       ("Autofill on modern forms", "Fills multi-step and script-built sign-in forms such as Gmail. Click a field to pick from every login saved for the site, each marked verified or failed by its last sign-in. Search all logins and autofill at the top of that list finds any other saved entry; the website sees only the one you pick."),
       ("Save-password bar", "After a sign-in that looks successful, a bar offers Save, Never for this site or Not now. Nothing is stored until you choose, and private tabs never ask."),
       ("Bookmarks and history", "Ctrl+D bookmarks a page and the bookmarks bar is one switch away. History is grouped by day and searchable. When you are signed in on Windows, the latest 3,000 entries sync, encrypted."),
       ("Usage insights", "lb://insights (Ctrl+Shift+U) shows time per site, media time, visits, searches and ads blocked per day. The figures stay on this PC, and switching them off in Settings deletes them."),
       ("Account button", "The toolbar shows your profile picture or initials with a sync dot. Click it for a small panel with your sync status. The picture syncs, encrypted, to your other PCs."),
       ("Community trends", "See which sites Light Browser users share most through shared site suggestions, by category and country, on the Trends page and in lb://insights. A site appears only after 5 reports, a country after 10."),
       ("Site permissions", "Camera, microphone, location, notifications and the rest are asked once per site and remembered. Review or revoke them in Settings."),
       ("Zoom and shortcuts", "A zoom pill appears in the address bar whenever a page is not at 100%. The usual Chrome shortcuts work, including Ctrl+Shift+T to reopen a closed tab.")],

  sync_k="Sync & import", sync_h="Move in within a minute.",
  sync_p="Bring bookmarks, history and saved passwords from your old browser. Sync then keeps your PCs up to date, Windows and Linux alike, encrypted with a passphrase only you know.",
  sync_facts=["Bookmarks, passwords, autofill, settings and Web Store extensions sync, plus your latest 3,000 history entries on Windows", "Sync runs whenever you are signed in. To stop it, sign out", "A new PC is set up completely at the first sign-in", "Device settings such as the download folder stay local", "Forget the passphrase and the data cannot be recovered, because only you hold the key"],
  sync_imp="Import from", sync_enc="Encryption",
  sync_encv="AES-256-GCM with a key made from your passphrase on your PC. The server only stores ciphertext.",
  sync_note="Firefox passwords are skipped, and so are Chrome or Edge logins protected by App-Bound Encryption. The importer does not try to get around that encryption.",

  ai_k="AI agents", ai_h="Agents get their own tabs.",
  ai_p="Give Claude or another agent its own session, with its own port, key and background tabs. Several agents can work at once while you keep browsing, and none of them takes over the tab you are on. Claude Code and Claude Desktop connect through the built-in MCP server. Open an agent's tab to watch it work: the page stays still while the agent clicks, types and takes screenshots.",
  ai_alt="Two AI agent tabs, marked purple and blue, next to the user's own tab in Light Browser.",
  ai_more="AI agents in detail", ai_win="Windows",

  dev_k="For developers", dev_h="The tools you already know.",
  dev=[("DevTools", "F12, right-click → Inspect or the ⋮ menu opens the full Chromium DevTools. On Linux it is the WebKit inspector."),
       ("Responsive view", "Preview a page as iPhone SE, iPhone 15 Pro, Pixel 8, Galaxy S23, iPad Mini, iPad Air, a laptop, a desktop, or any size you type, with the right pixel ratio."),
       ("Engine flags", "Next to the built-in switches, Settings takes extra Chromium flags of your own. They apply on the next engine start."),
       ("Separate instances", "The <code>instance</code> command-line switch, followed by a name, starts an independent copy with its own profile, handy for testing. The <code>private</code>, <code>ghost</code> and <code>mode</code> switches open a tab in a privacy level.")],

  rel_k="Reliability", rel_h="Recovers from crashes and updates itself.",
  rel=[("Crash recovery", "A crashed page shows why it stopped and a Reload button, with the address kept. A hung page is marked ⌛. If the engine itself dies, it is rebuilt and your tab reloads."),
       ("Stays signed in", "Sites keep you signed in through freezing, deep sleep, updates and restarts. That includes sites whose login normally ends with the browser: on Windows those are kept encrypted on your PC and put back before the first page loads. Needs “Restore tabs on startup”, which is on by default. Never for private tabs."),
       ("Heavy apps keep working", "Chromium's low-end-device mode is left off on purpose: it halves the JavaScript memory limit and makes apps like Figma and Google Docs crash."),
       ("Updates itself, verified", "Checks GitHub 15 seconds after launch and then hourly. A new version is installed only if its SHA-256 checksum matches, while you are away or when you close the browser."),
       ("DNS that keeps working", "Names resolve over HTTPS through Cloudflare, so pages load even when your system DNS is broken or blocked."),
       ("No admin rights", "The installer works per user, so neither a fresh install nor an update shows a UAC prompt.")],
  rel_more="How updates are verified",

  lin_k="Linux", lin_h="A small native app for Linux.",
  lin_p="On Linux, Light Browser is a GTK 4 and libadwaita app on WebKitGTK, the engine your distribution already ships. It shares the ad blocker, the internal pages and your sync account with the Windows version. Runs on Ubuntu 24.04+ and Debian 12+, amd64.",
  lin_yes_h="Works on Linux today",
  lin_yes=["Tabs with pinning, unloading and an audio indicator", "Address bar suggestions, keywords and search engines", "Ad blocker with element hiding, and the YouTube, Spotify and Twitch handling",
           "Lazy session restore, lazy background tabs and a memory limit", "End-to-end encrypted sync on the same account as Windows", "Password manager, autofill and the save-password bar",
           "Downloads, find in page, site permissions, zoom and themes", "DevTools (WebKit inspector) and update notices"],
  lin_no_h="Windows only for now",
  lin_no=["Time Machine, tab tidying, RAM Battle, Georgian translation and cookie banner rejection", "Document viewer (PDF, Word, Excel, PowerPoint)", "Privacy levels, Tor and proxies", "Chrome Web Store extensions and AdGuard", "AI agents and the MCP server", "Importing from other browsers",
          "Bookmarks bar, tab groups and vertical tabs", "Pausing and resuming downloads", "Usage insights and history sync", "Installing updates by itself: Linux shows a notice and you install the new package"],
  dl_linux="Download for Linux",
),
"ka": dict(
  title="შესაძლებლობები: რეკლამის ბლოკერი, სინქრონიზაცია | Light Browser",
  desc="Light Browser-ის შესაძლებლობები: ტაბების დაძინება, რეკლამის ბლოკერი, დაცვის შვიდი დონე, პაროლების მენეჯერი, დაშიფრული სინქრონიზაცია და AI აგენტები.",
  kicker="შესაძლებლობები", h1="ყველაფერი, რაც 8 მეგაბაიტში ჩაეტია.",
  lead="რა შეუძლია Light Browser-ს დღეს Windows-სა და Linux-ზე. ამ გვერდზე ჩამოთვლილი ყველაფერი ჩაშენებულია და დამატებით არაფრის დაყენებას არ საჭიროებს.",
  toc_label="ამ გვერდზე",
  toc=[("speed", "სიჩქარე და მეხსიერება"), ("blocking", "რეკლამის ბლოკერი"), ("privacy", "კონფიდენციალურობა"), ("everyday", "ყოველდღიური გამოყენება"),
       ("sync", "სინქრონიზაცია და იმპორტი"), ("ai", "AI აგენტები"), ("dev", "დეველოპერებისთვის"), ("reliability", "საიმედოობა"), ("linux", "Linux")],
  shot_alt="Light Browser 1.18.0 Windows-ზე, მუქ თემაში. წინ GitHub Trending-ის გვერდია, გვერდით კი ორი AI აგენტის ტაბი, მეწამული და ლურჯი ზოლით მონიშნული.",
  shot_cap="Light Browser 1.18.0 Windows 11-ზე, მუქ თემაში.",

  speed_k="სიჩქარე და მეხსიერება", speed_h="ტაბი, რომელსაც არ იყენებთ, რესურსს აღარ ხარჯავს.",
  speed_p="Light Browser გვერდებს იმ ძრავით ხატავს, რომელიც თქვენს სისტემაში უკვე არის: Windows-ზე WebView2-ით, Linux-ზე WebKitGTK-ით. თავად ბრაუზერი კი იმაზე ზრუნავს, რომ ეს რესურსი ტყუილად არ დაიხარჯოს. ტაბი, რომელსაც ტოვებთ, ეტაპობრივად „იძინებს“ და ერთი დაწკაპებით ბრუნდება.",
  speed_facts=["ახალ პროფილზეც 0.17 წამში იხსნება", "ფონურ ტაბში მუსიკა არ წყდება", "ყველა ვადის შეცვლა პარამეტრებში შეგიძლიათ"],
  speed=[("RAM-ის ბრძოლა", "ნამდვილი ტესტი და არა შეფასება. ერთი ღილაკი თქვენს გვერდებს ხსნის Light Browser-ში და თქვენს კომპიუტერში დაყენებულ Chrome-ში, Edge-ში, Brave-სა და Opera-ში, ზომავს თითოეულის მეხსიერებას და აჩვენებს შედეგს. თუ ვაგებთ, ამასაც პირდაპირ წერს."),
         ("გაყინვა ტაბის დატოვებისას", "ფონური ტაბი, რომელშიც აუდიო ან ვიდეო არ უკრავს, დატოვებიდან დაახლოებით 3 წამში იყინება: არც ტაიმერები, არც სკრიპტები, პროცესორის დატვირთვა თითქმის ნულია. ერთი დაწკაპება და ისევ მუშაობს."),
         ("გადმოტვირთვა 10 წუთში", "უმოქმედო ფონური ტაბი მთლიანად იხურება და მეხსიერებას ათავისუფლებს. ტაბს, რომელშიც შეუნახავი ტექსტია, მედია უკრავს ან ახლახან გამოიყენეთ, ეს არ ეხება. გადმოტვირთულ ტაბს ❄ აქვს და დაწკაპებისას თავიდან იტვირთება."),
         ("ღრმა ძილი", "ფანჯრის ჩაკეცვიდან დაახლოებით 3 წუთში მთელი ძრავი ითიშება და მხოლოდ პატარა გარსი რჩება. ფანჯარას გაშლით და ტაბი თავიდან იტვირთება. თუ რომელიმე ტაბში აუდიო უკრავს, ზარი მიმდინარეობს ან შეუნახავი ტექსტია, ბრაუზერი არ იძინებს."),
         ("ზარები არ იყინება", "Google Meet, Zoom, Teams, Webex, Jitsi, Discord და სხვა შეხვედრების საიტები არასდროს იყინება, არ იხურება და ღრმა ძილში არ გადადის, თუნდაც ჩუმ ზარში საათობით ჩაკეცილი იყოს. ნებისმიერი სხვა საიტიც, რომელიც მიკროფონს, კამერას ან ეკრანის გაზიარებას იყენებს, აქტიური რჩება."),
         ("მეხსიერების ლიმიტი", "რესურსების მონიტორში ოპერატიული მეხსიერების ლიმიტს თავად ადგენთ. მისი გადაჭარბებისას ბრაუზერი ჯერ ფონურ ტაბებს ყინავს, მერე ყველაზე ძველებს ხურავს, ბოლოს კი მიმდინარე გვერდს ამსუბუქებს. პირველი გაშვებისას გთავაზობთ თქვენი მეხსიერების 40%-ს."),
         ("სესიის ზარმაცი აღდგენა", "წინა სესიის ტაბები მძინარე სახით ბრუნდება. პროცესს მხოლოდ ის ტაბი უშვებს, რომელსაც გახსნით."),
         ("ზარმაცი ფონური ტაბები", "ფონურად ჩატვირთული გვერდი სურათებს, ჩაშენებულ ფანჯრებს და ავტომატურ დაკვრას მანამ არ ტვირთავს, სანამ მას არ შეხედავთ. იმას, რაც თავად ჩართეთ, ეს არ ეხება."),
         ("თეთრი გაელვების გარეშე", "სანამ გვერდი დაიხატება, ტაბი თეთრი გაელვების ნაცვლად მუქ ფონს აჩვენებს. ჩატვირთვის შემდეგ საკუთარი ფონის არმქონე გვერდები რბილ, არაკაშკაშა თეთრ ფონს იღებენ."),
         ("რბილი თეთრი გვერდები", "კაშკაშა თეთრი საიტები თანაბრად, დაახლოებით 4 %-ით ჩამქრალია, რომ დიდხანს კითხვა თვალს არ ღლიდეს. მუქი საიტები, ბეჭდვა და სრულეკრანიანი ვიდეო უცვლელი რჩება. ჩართულია ნაგულისხმევად, ერთი გადამრთველით პარამეტრებში."),
         ("ძრავის პარამეტრები", "პარამეტრებში ძრავის ოფციები გასაგებ ენაზეა აღწერილი: GPU რასტერიზაცია, პარალელური ჩამოტვირთვა, QUIC-ის გამორთვა, ავტომატური დაკვრის დაბლოკვა, სათვალთვალო „პინგების“ გათიშვა, Privacy Sandbox-ის სარეკლამო API-ების გამორთვა. რეკომენდებული ოფციები თავიდანვე ჩართულია."),
         ("რესურსების მონიტორი", "Ctrl+Shift+M აჩვენებს პროცესორის, მეხსიერების, GPU-სა და ვიდეომეხსიერების ხარჯს ყველა ტაბზე, გაფართოებასა და ძრავის პროცესზე. 250 მეგაბაიტზე მეტის მომხმარებელ ტაბს წითელი წერტილი უჩნდება; დააწკაპეთ და მეხსიერება გათავისუფლდება.")],

  ads_k="რეკლამისა და ტრეკერების ბლოკერი", ads_h="რეკლამა ჩატვირთვამდე იბლოკება.",
  ads_p="ყველა მოთხოვნა ჩაშენებულ ბლოკერზე გადის. ის იყენებს Brave-ის ღია კოდის ძრავს adblock-rust და EasyList-ის სრულ სიას, ამიტომ ფილტრებს ისევე კითხულობს, როგორც ცნობილი ბლოკერი გაფართოებები.",
  ads_lists="ფილტრების სიები, ახლდება ყოველ 6 საათში",
  ads=[("უარი cookie ბანერებს", "თანხმობის ფანჯრებს ბრაუზერი თქვენ მაგივრად პასუხობს და პასუხი ყოველთვის უარია. იცნობს მთავარ პლატფორმებს, „ვეთანხმები“-ს არასდროს აჭერს, ხოლო თუ უარის თქმა შეუძლებელია, ბანერს ხელს არ ახლებს. საიტი უარის შემდეგ არ მუშაობს? დააჭირეთ <b>Undo</b>-ს შეტყობინებაზე ან აირჩიეთ <b>AD</b> მენიუში: საიტი პასუხს დაივიწყებს, თავიდან ჩაიტვირთება და არჩევანს თავად გააკეთებთ. ანგარიშიდან არ გამოხვალთ."),
         ("YouTube რეკლამის გარეშე", "სარეკლამო ჩანართები პლეერის მონაცემებიდან დაკვრამდე იშლება, ამიტომ გამოსატოვებელი არაფერია. თუ რეკლამა ნაკადშივეა ჩაკერებული, ხმა ითიშება და სწრაფად გადაიხვევა, ფანჯარა „რეკლამის ბლოკერი აკრძალულია“ კი ქრება."),
       ("Spotify და Twitch", "Spotify-ის ვებ-პლეერსა და Twitch-ზე რეკლამის დროს ხმა ითიშება."),
       ("პოპაპები და გადამისამართებები", "ფანჯრები, რომლებსაც გვერდი თქვენი დაწკაპების გარეშე ხსნის, იბლოკება. საჭიროების შემთხვევაში კონკრეტულ საიტზე პოპაპებს დაუშვებთ."),
       ("დამალული სარეკლამო ბლოკები", "EasyList-ის წესები ცარიელ სარეკლამო ჩარჩოებსა და ბანერებს მალავს. ყოველი წესი წინასწარ მოწმდება, ამიტომ გაუმართავი წესი გვერდს ვერ გააფუჭებს."),
       ("ტრეკერების ხე", "თვალის ღილაკი აჩვენებს, რამდენი მესამე მხარეა გვერდზე. დააწკაპეთ და ნახავთ, ვინ ვის ტვირთავს: წითელი დაბლოკილია, მწვანე დაშვებული სერვისია, ნაცრისფერი კი სხვა მესამე მხარე."),
       ("გამორთვა ერთ საიტზე", "AD ღილაკზე დაბლოკილების რაოდენობა ჩანს. იქიდანვე შეგიძლიათ ბლოკერი ერთ საიტზე გამორთოთ, ელემენტების დამალვა მართოთ ან ფილტრები ახლავე განაახლოთ."),
       ("ყოველთვის განახლებული სიები", "რვა სია, მათ შორის EasyList, EasyPrivacy და ჩვენი საკუთარი წესები ვიდეო საიტებისთვის. უცვლელ სიას ბრაუზერი ხელახლა არ ჩამოტვირთავს."),
       ("AdGuard, თუ გსურთ", "პარამეტრებიდან შეგიძლიათ AdGuard-ის გაფართოება მეორე ძრავად დაამატოთ. ნაგულისხმევად გამორთულია: დაახლოებით 200 მეგაბაიტს მოიხმარს, ჩაშენებული ბლოკერი კი EasyList-ს ისედაც სრულად ფარავს.")],

  priv_k="კონფიდენციალურობა", priv_h="თითო ტაბს თავისი დაცვის დონე აქვს.",
  priv_p="შვიდი დონე: ტრეკერების დაბლოკვიდან ერთჯერად იდენტობამდე, რომელიც ტაბთან ერთად ქრება. ყოველი დონე წინას ემატება, თითო ტაბზე კი მისი დონე ფერადი ნიშნით ჩანს. Tor, პროქსი, ცალკე პროფილები და დაცვის პანელი ჩაშენებულია.",
  priv_more="როგორ მუშაობს დაცვა, დონეების მიხედვით",

  day_k="ყოველდღიური გამოყენება", day_h="წვრილმანები, რომლებიც ყოველდღე გამოგადგებათ.",
  day=[("დროის მანქანა", "გადაახვიეთ თქვენი დღე უკან, როგორც ვიდეო. აირჩიეთ ნებისმიერი მომენტი, ნახეთ გვერდის სურათი და მაშინ გახსნილი ტაბები და დააბრუნეთ ყველა. გამორთულია, სანამ თავად არ ჩართავთ; ინახება დაშიფრულად თქვენს კომპიუტერზე 7 დღე, პირადი ტაბები კი არასდროს. Ctrl+Shift+Y."),
         ("ტაბების დალაგება ერთი დაწკაპებით", "ათობით ღია ტაბი საიტისა და თემის მიხედვით სახელიან ჯგუფებად ლაგდება, გაუქმებაც ერთი დაწკაპებაა. პოულობს დუბლიკატებს და შეუძლია დღეების განმავლობაში გამოუყენებელი ტაბები საძიებო არქივში გადაიტანოს. კომპიუტერიდან არაფერი გადის."),
         ("თარგმნა ქართულად", "გვერდები და ვიდეოს სუბტიტრები ქართულად: ითარგმნება მთელი წინადადებები, ბმულები კი რჩება. უფასოა, დღეში დაახლოებით 5 000 სიმბოლო. ტექსტი MyMemory-ს სერვისს ეგზავნება, ამიტომ ბრაუზერი ჯერ თანხმობას გკითხავთ."),
         ("დოკუმენტების გახსნა", "PDF, Word, Excel, PowerPoint და CSV ფაილები ტაბში იხსნება: დააჭირეთ Ctrl+O-ს, ჩააგდეთ ფაილი ფანჯარაში ან აირჩიეთ Light Browser „გახსნა პროგრამით“ მენიუში. არაფერი იტვირთება ინტერნეტში; ფაილი თქვენს კომპიუტერზე რჩება."),
         ("PDF-ის ხელმოწერა", "დახატეთ, აკრიფეთ ან ატვირთეთ ხელმოწერა, დასვით ნებისმიერ გვერდზე, გადაადგილეთ და გაადიდეთ, დაამატეთ თარიღი ან ტექსტი და შეინახეთ ხელმოწერილი ასლი. ბოლო ხელმოწერა ინახება."),
         ("Word-ისა და Excel-ის რედაქტირება", "შეცვალეთ ტექსტი, სათაურები და სიები .docx-ში, ან უჯრები, ფორმულები, სტრიქონები და ფურცლები .xlsx-სა და .csv-ში, შემდეგ შეინახეთ ახალ ფაილად. შენახვა ყოველთვის „შენახვა როგორც“-ით ხდება, ამიტომ ორიგინალი უცვლელი რჩება."),
         ("მისამართი თავად სრულდება", "აკრიფეთ „you“, დააჭირეთ Enter და უკვე YouTube-ზე ხართ. შეთავაზებები თქვენი სანიშნეებიდან და ისტორიიდან მოდის, ასევე საიტების საერთო სიიდან, რომლებსაც სხვა მომხმარებლები სტუმრობენ."),
       ("იპოვეთ გვერდი სიტყვებით", "ჩაწერეთ რამდენიმე სიტყვა ნებისმიერი თანმიმდევრობით და მისამართის ზოლი გვერდს იპოვის: „404 facebook“ 404 Friends-ის Facebook გვერდს გაჩვენებთ. ძებნა მოიცავს ისტორიასა და სანიშნეებს: საიტის სახელს, სათაურსა და მისამართს. თუ მისამართს აკრეფთ, შესაბამის მისამართებს მიიღებთ."),
       ("გახსენით ან მოძებნეთ", "ჩაწერეთ ან ჩასვით მისამართი და აირჩიეთ: საიტზე გადასვლა თუ ამ მისამართის ინტერნეტში მოძებნა. Ctrl+Backspace თითო სიტყვას შლის. მუშაობს Windows-ზე."),
       ("საძიებო სისტემები და მალსახმობები", "Google, Bing, DuckDuckGo, Brave, Yandex, Ecosia ან ნებისმიერი მისამართი %s-ით. ჩაშენებულია 24 მალსახმობი: „yt lofi“, „w rust“, „gh light browser“, „!maps tbilisi“."),
       ("ტაბები, როგორც გინდათ", "ჩაამაგრეთ, დააჯგუფეთ ექვს ფერში, გააორმაგეთ, გადმოტვირთეთ ან დანარჩენები დახურეთ. 10 ტაბიდან (რიცხვს თავად ირჩევთ) ზოლი ვერტიკალურ სიად გადაიქცევა."),
       ("ტაბის გამოტანა", "გამოათრიეთ ტაბი ზოლიდან ან მარჯვენა ღილაკით აირჩიეთ „ახალ ფანჯარაში გადატანა“. დაცვის დონე და პროფილი თან მიჰყვება."),
       ("ძებნა გვერდზე", "Ctrl+F და დამთხვევების რაოდენობა მაშინვე ჩანს. F3 და Shift+F3 დამთხვევებს შორის გადაგიყვანთ."),
       ("ჩამოტვირთვები", "სიჩქარე, პროგრესი, პაუზა, გაგრძელება და გაუქმება, ფაილის ან საქაღალდის გახსნა. აირჩიეთ საქაღალდე ან ყოველ ჯერზე გკითხავთ. Ctrl+J."),
       ("მუქი თემა ყველა საიტზე", "საიტი, რომელსაც საკუთარი მუქი თემა აქვს, მასზე გადადის. დანარჩენები ხატვისას მუქდება, სურათები და ვიდეო კი უცვლელი რჩება. ჩართეთ პარამეტრებში ან ⋮ მენიუში."),
       ("Chrome Web Store-ის გაფართოებები", "დააყენეთ Chrome Web Store-იდან, .zip ან .crx ფაილიდან. გაფართოებების გვერდზე თითოეულის მიერ პროცესორისა და მეხსიერების ხარჯი მწვანე, ყვითელი ან წითელი ფერით ჩანს."),
       ("გაფართოებები პირად ტაბებში", "თქვენი გაფართოებები Private და Shadow ტაბებშიც მუშაობს, დროებით პროფილებში, რომლებიც ბოლო ტაბის დახურვისას იშლება. Mask, Ghost და Disposable ტაბებში გაფართოებები არ ეშვება."),
       ("პაროლების მენეჯერი", "ინახავს, ავსებს და ძლიერ პაროლებს ქმნის. ძებნა, ჩვენება, კოპირება და წაშლა; წაშლილი პაროლი სხვა მოწყობილობებიდანაც ქრება. Ctrl+Shift+P."),
       ("ავტომატური შევსება თანამედროვე ფორმებზე", "ავსებს მრავალსაფეხურიან და სკრიპტით აგებულ ფორმებსაც, მაგალითად Gmail-ისას. ველზე დაწკაპებით საიტისთვის შენახული ყველა ანგარიში გამოჩნდება, თითოეულზე მითითებულია, ბოლო შესვლა წარმატებული იყო თუ არა. სიის თავში „Search all logins and autofill“ ნებისმიერ სხვა შენახულ ჩანაწერს პოულობს; საიტი მხოლოდ იმას ხედავს, რასაც აირჩევთ."),
       ("პაროლის შენახვის ზოლი", "წარმატებული შესვლის შემდეგ ზოლი გთავაზობთ: შენახვა, „ამ საიტზე არასოდეს“ ან „ახლა არა“. სანამ არ აირჩევთ, არაფერი ინახება, პირად ტაბებში კი ბრაუზერი საერთოდ არ გკითხავთ."),
       ("სანიშნეები და ისტორია", "Ctrl+D გვერდს სანიშნეებში ამატებს, სანიშნეების ზოლი კი ერთი გადამრთველით ჩაირთვება. ისტორია დღეების მიხედვით ლაგდება და მასში ძებნა შეიძლება. როცა Windows-ზე ანგარიშში შესული ხართ, ბოლო 3 000 ჩანაწერი დაშიფრული სახით სინქრონდება."),
       ("გამოყენების სტატისტიკა", "lb://insights (Ctrl+Shift+U) აჩვენებს თითო საიტზე გატარებულ დროს, მედიის დროს, ვიზიტებს, ძიებებს და დღეში დაბლოკილ რეკლამას. მონაცემები ამ კომპიუტერზე რჩება, პარამეტრებში გამორთვისას კი იშლება."),
       ("ანგარიშის ღილაკი", "ხელსაწყოთა ზოლში ჩანს თქვენი პროფილის სურათი ან ინიციალები და სინქრონიზაციის წერტილი. დააწკაპეთ და პატარა პანელში სინქრონიზაციის მდგომარეობას ნახავთ. სურათი თქვენს სხვა კომპიუტერებზე დაშიფრული სახით სინქრონდება."),
       ("საზოგადოების ტენდენციები", "ნახეთ, რომელი საიტები გროვდება ყველაზე ხშირად საიტების საერთო შეთავაზებებში, კატეგორიებისა და ქვეყნების მიხედვით, ტენდენციების გვერდზე და lb://insights-ში. საიტი მხოლოდ 5 შეტყობინების შემდეგ ჩანს, ქვეყანა კი 10-ის შემდეგ."),
       ("საიტის ნებართვები", "კამერას, მიკროფონს, მდებარეობას, შეტყობინებებს და სხვა ნებართვებს ბრაუზერი თითო საიტზე ერთხელ გკითხავთ და დაიმახსოვრებს. ნახვა და გაუქმება პარამეტრებშია."),
       ("მასშტაბი და მალსახმობები", "როცა გვერდის მასშტაბი 100% არ არის, მისამართის ზოლში პატარა მაჩვენებელი ჩნდება. Chrome-ის ცნობილი მალსახმობები აქაც მუშაობს, მათ შორის Ctrl+Shift+T დახურული ტაბის დასაბრუნებლად.")],

  sync_k="სინქრონიზაცია და იმპორტი", sync_h="გადმოსვლას ერთი წუთი სჭირდება.",
  sync_p="გადმოიტანეთ სანიშნეები, ისტორია და პაროლები ძველი ბრაუზერიდან. შემდეგ სინქრონიზაცია ყველა თქვენს კომპიუტერს, Windows-საც და Linux-საც, განახლებულს ინახავს. მონაცემები იშიფრება ფრაზით, რომელიც მხოლოდ თქვენ იცით.",
  sync_facts=["სინქრონდება სანიშნეები, პაროლები, ავტომატური შევსება, პარამეტრები და Web Store-ის გაფართოებები, Windows-ზე კი ისტორიის ბოლო 3 000 ჩანაწერიც", "სინქრონიზაცია მუშაობს, სანამ ანგარიშში შესული ხართ. შესაწყვეტად ანგარიშიდან გამოდით", "ახალი კომპიუტერი პირველივე შესვლისას სრულად იმართება", "მოწყობილობის პარამეტრები, მაგალითად ჩამოტვირთვების საქაღალდე, ადგილზე რჩება", "თუ ფრაზა დაგავიწყდათ, მონაცემების აღდგენა შეუძლებელია, რადგან გასაღები მხოლოდ თქვენთანაა"],
  sync_imp="იმპორტი", sync_enc="დაშიფვრა",
  sync_encv="AES-256-GCM, გასაღებით, რომელიც თქვენი ფრაზიდან თქვენსავე კომპიუტერზე იქმნება. სერვერზე მხოლოდ დაშიფრული მონაცემები ინახება.",
  sync_note="Firefox-ის პაროლები და Chrome-ისა თუ Edge-ის ანგარიშები, რომლებიც App-Bound Encryption-ით არის დაცული, გამოტოვებულია. იმპორტი ამ დაშიფვრის გვერდის ავლას არ ცდილობს.",

  ai_k="AI აგენტები", ai_h="აგენტებს საკუთარი ტაბები აქვთ.",
  ai_p="მიეცით Claude-ს ან სხვა აგენტს საკუთარი სესია, ცალკე პორტით, გასაღებით და ფონური ტაბებით. რამდენიმე აგენტს ერთდროულად შეუძლია მუშაობა, თქვენ კი ჩვეულებრივ აგრძელებთ საქმეს და იმ ტაბს, რომელშიც ხართ, არცერთი არ დაიკავებს. Claude Code და Claude Desktop ჩაშენებული MCP სერვერით უკავშირდება. აგენტის ტაბი შეგიძლიათ გახსნათ და უყუროთ მუშაობას: გვერდი არ ირყევა, როცა აგენტი აწკაპებს, წერს ან ეკრანის სურათს იღებს.",
  ai_alt="ორი AI აგენტის ტაბი, მეწამული და ლურჯი ზოლით, მომხმარებლის ტაბის გვერდით, Light Browser-ში.",
  ai_more="AI აგენტები დაწვრილებით", ai_win="Windows",

  dev_k="დეველოპერებისთვის", dev_h="ხელსაწყოები, რომლებსაც უკვე იცნობთ.",
  dev=[("DevTools", "F12, მარჯვენა ღილაკი → Inspect ან ⋮ მენიუ Chromium-ის სრულ DevTools-ს ხსნის. Linux-ზე ეს WebKit-ის ინსპექტორია."),
       ("ეკრანის ზომის რეჟიმი", "ნახეთ გვერდი ისე, როგორც iPhone SE-ზე, iPhone 15 Pro-ზე, Pixel 8-ზე, Galaxy S23-ზე, iPad Mini-სა და iPad Air-ზე, ლეპტოპსა თუ დიდ მონიტორზე გამოჩნდება, ან ჩაწერეთ ნებისმიერი ზომა, სწორი პიქსელის სიმკვრივით."),
       ("ძრავის დროშები", "ჩაშენებული პარამეტრების გარდა, შეგიძლიათ Chromium-ის საკუთარი დროშებიც ჩაწეროთ. ისინი ძრავის მომდევნო გაშვებისას ამოქმედდება."),
       ("ცალკე ასლები", "ბრძანების ხაზის გადამრთველი <code>instance</code> და სახელი უშვებს დამოუკიდებელ ასლს საკუთარი პროფილით, რაც ტესტირებისთვის მოსახერხებელია. გადამრთველები <code>private</code>, <code>ghost</code> და <code>mode</code> ტაბს სასურველ დაცვის დონეზე ხსნის.")],

  rel_k="საიმედოობა", rel_h="ავარიის შემდეგ აღდგება და თავად ახლდება.",
  rel=[("ავარიის შემდეგ აღდგენა", "თუ გვერდი გაითიშა, ტაბში ჩანს მიზეზი და ღილაკი „თავიდან ჩატვირთვა“, მისამართი კი არ იკარგება. გაჭედილ გვერდს ⌛ ნიშანი აქვს. თუ თავად ძრავი გაითიშა, ბრაუზერი მას თავიდან აწყობს და ტაბს ხელახლა ტვირთავს."),
       ("ანგარიშიდან არ გაგაგდებთ", "საიტებზე შესული რჩებით გაყინვის, ღრმა ძილის, განახლებისა და გადატვირთვის შემდეგაც. ეს ეხება ისეთ საიტებსაც, სადაც სესია ჩვეულებრივ ბრაუზერის დახურვისას სრულდება: Windows-ზე ბრაუზერი მას დაშიფრულად ინახავს თქვენს კომპიუტერში და პირველი გვერდის ჩატვირთვამდე აღადგენს. საჭიროა პარამეტრი „Restore tabs on startup“, რომელიც თავიდანვე ჩართულია. პირად ტაბებზე ეს არ ვრცელდება."),
       ("მძიმე აპებიც მუშაობს", "Chromium-ის სუსტი მოწყობილობების რეჟიმი შეგნებულად გამორთულია: ის JavaScript-ის მეხსიერების ლიმიტს ორჯერ ამცირებს და Figma-ს ან Google Docs-ს ავარიულად თიშავს."),
       ("შემოწმებული განახლებები", "ბრაუზერი GitHub-ს გაშვებიდან 15 წამში ამოწმებს, შემდეგ კი ყოველ საათში. ახალი ვერსია მხოლოდ მაშინ დგება, თუ მისი SHA-256 საკონტროლო ჯამი ემთხვევა, და იმ დროს, როცა კომპიუტერთან არ ხართ ან ბრაუზერს ხურავთ."),
       ("DNS, რომელიც არ ფუჭდება", "დომენური სახელები HTTPS-ით, Cloudflare-ის გავლით იხსნება, ამიტომ გვერდები მაშინაც იტვირთება, როცა სისტემის DNS გაფუჭებული ან დაბლოკილია."),
       ("ადმინისტრატორის უფლებების გარეშე", "ინსტალერი მიმდინარე მომხმარებლისთვის აყენებს ბრაუზერს, ამიტომ არც დაყენებისას და არც განახლებისას UAC-ის ფანჯარა არ ჩნდება.")],
  rel_more="როგორ მოწმდება განახლებები",

  lin_k="Linux", lin_h="პატარა, ნატიური აპი Linux-ისთვის.",
  lin_p="Linux-ზე Light Browser არის GTK 4-ისა და libadwaita-ს აპი WebKitGTK-ზე, ძრავზე, რომელიც თქვენს დისტრიბუტივში უკვე არის. Windows-ის ვერსიასთან საერთო აქვს რეკლამის ბლოკერი, შიდა გვერდები და სინქრონიზაციის ანგარიში. მუშაობს Ubuntu 24.04+ და Debian 12+ სისტემებზე, amd64.",
  lin_yes_h="Linux-ზე უკვე მუშაობს",
  lin_yes=["ტაბები: ჩამაგრება, გადმოტვირთვა, აუდიოს მაჩვენებელი", "მისამართის ზოლის შეთავაზებები, მალსახმობები და საძიებო სისტემები", "რეკლამის ბლოკერი ელემენტების დამალვით, YouTube-ის, Spotify-ისა და Twitch-ის რეკლამის დამუშავება",
           "სესიის ზარმაცი აღდგენა, ზარმაცი ფონური ტაბები და მეხსიერების ლიმიტი", "დაშიფრული სინქრონიზაცია იმავე ანგარიშით, რაც Windows-ზე", "პაროლების მენეჯერი, ავტომატური შევსება და პაროლის შენახვის ზოლი",
           "ჩამოტვირთვები, ძებნა გვერდზე, საიტის ნებართვები, მასშტაბი და თემები", "DevTools (WebKit-ის ინსპექტორი) და შეტყობინება ახალი ვერსიის შესახებ"],
  lin_no_h="ჯერჯერობით მხოლოდ Windows-ზე",
  lin_no=["დროის მანქანა, ტაბების დალაგება, RAM-ის ბრძოლა, ქართულად თარგმნა და უარი cookie ბანერებზე", "დოკუმენტების მნახველი (PDF, Word, Excel, PowerPoint)", "დაცვის დონეები, Tor და პროქსი", "Chrome Web Store-ის გაფართოებები და AdGuard", "AI აგენტები და MCP სერვერი", "იმპორტი სხვა ბრაუზერებიდან",
          "სანიშნეების ზოლი, ტაბების ჯგუფები და ვერტიკალური ტაბები", "ჩამოტვირთვის შეჩერება და გაგრძელება", "გამოყენების სტატისტიკა და ისტორიის სინქრონიზაცია", "თვითგანახლება: Linux-ზე ბრაუზერი ახალ ვერსიაზე გატყობინებთ, პაკეტს კი თავად აყენებთ"],
  dl_linux="ჩამოტვირთვა Linux-ისთვის",
),
"ru": dict(
  title="Возможности браузера: блокировщик рекламы | Light Browser",
  desc="Все возможности Light Browser для Windows и Linux: усыпление вкладок, блокировщик рекламы, 7 уровней приватности, пароли, синхронизация, ИИ-агенты.",
  kicker="Возможности", h1="Всё, что уместилось в 8 МБ.",
  lead="Что Light Browser умеет сегодня в Windows и Linux. Всё на этой странице встроено, ставить дополнения не нужно.",
  toc_label="На этой странице",
  toc=[("speed", "Скорость и память"), ("blocking", "Блокировка рекламы"), ("privacy", "Приватность"), ("everyday", "Каждый день"),
       ("sync", "Синхронизация и импорт"), ("ai", "ИИ-агенты"), ("dev", "Разработчикам"), ("reliability", "Надёжность"), ("linux", "Linux")],
  shot_alt="Light Browser 1.18.0 в Windows, тёмная тема. Впереди открыт GitHub Trending, рядом две вкладки ИИ-агентов, отмеченные фиолетовой и синей полосой.",
  shot_cap="Light Browser 1.18.0 в Windows 11, тёмная тема.",

  speed_k="Скорость и память", speed_h="Неактивные вкладки перестают тратить ресурсы.",
  speed_p="Light Browser рисует страницы движком, который уже есть в системе: WebView2 в Windows, WebKitGTK в Linux. Собственный код браузера заставляет этот движок работать меньше: вкладка, с которой вы ушли, засыпает поэтапно и просыпается по клику.",
  speed_facts=["Открывается за 0,17 с на новом профиле", "Музыка в фоновой вкладке не прерывается", "Все интервалы меняются в настройках"],
  speed=[("Битва за память", "Настоящий тест, а не оценка. Одна кнопка открывает ваши страницы в Light Browser и в установленных на ПК Chrome, Edge, Brave и Opera, измеряет память каждого и показывает результат. Если мы проигрываем, так и пишет."),
         ("Заморозка при уходе", "Фоновая вкладка, в которой не играет звук или видео, замораживается примерно через 3 секунды после переключения: ни таймеров, ни скриптов, почти ноль нагрузки на процессор. Один клик, и она снова работает."),
         ("Выгрузка через 10 минут", "Неактивная фоновая вкладка выгружается, и её память возвращается Windows. Вкладки с несохранённым вводом, играющим медиа или недавно открытые не трогаются. Выгруженные вкладки отмечены ❄ и перезагружаются по клику."),
         ("Глубокий сон", "Примерно через 3 минуты в свёрнутом виде весь движок выключается, остаётся только маленькая оболочка окна. Разверните окно, и вкладка перезагрузится. Не срабатывает, пока во вкладке играет звук, идёт звонок или есть несохранённый ввод."),
         ("Звонки не замирают", "Google Meet, Zoom, Teams, Webex, Jitsi, Discord и другие сайты для встреч никогда не замораживаются, не выгружаются и не уходят в глубокий сон, даже если окно свёрнуто часами в тихом звонке. Любой другой сайт, использующий микрофон, камеру или демонстрацию экрана, тоже не засыпает."),
         ("Ваш лимит памяти", "Задайте лимит RAM в мониторе ресурсов. При превышении браузер сначала замораживает фоновые вкладки, потом выгружает самые старые, потом облегчает текущую страницу. Мастер первого запуска предлагает 40% вашей памяти."),
         ("Ленивое восстановление сессии", "Вкладки прошлой сессии возвращаются спящими. Процесс страницы запускает только та вкладка, которую вы открыли."),
         ("Ленивые фоновые вкладки", "Страница, загружающаяся в фоне, придерживает картинки, фреймы и автовоспроизведение, пока вы на неё не посмотрите. То, что вы включили сами, не трогается."),
         ("Без белой вспышки", "Пока страница не отрисована, вкладка показывает тёмный фон вместо белой вспышки. После загрузки страницы без собственного фона получают мягкий, не слепящий белый."),
         ("Мягкий белый", "Ярко-белые сайты равномерно приглушены примерно на 4 %, чтобы долгое чтение меньше утомляло глаза. Тёмные сайты, печать и полноэкранное видео не меняются. Включено по умолчанию, один переключатель в настройках."),
         ("Переключатели движка", "В настройках параметры движка описаны простыми словами: GPU-растеризация, параллельные загрузки, отключение QUIC, блокировка автовоспроизведения, отключение трекинговых пингов и рекламных API Privacy Sandbox. Рекомендуемые включены сразу."),
         ("Монитор ресурсов", "Ctrl+Shift+M показывает CPU, RAM, GPU и видеопамять для каждой вкладки, расширения и процесса движка в реальном времени. Вкладка тяжелее 250 МБ получает красную точку на панели вкладок; нажмите на неё, чтобы освободить память.")],

  ads_k="Блокировка рекламы и трекеров", ads_h="Реклама блокируется до загрузки.",
  ads_p="Каждый запрос проходит через встроенный блокировщик. Он работает на открытом движке adblock-rust от Brave с полным EasyList и понимает тот же синтаксис фильтров, что и крупные расширения-блокировщики.",
  ads_lists="Списки фильтров, обновляются каждые 6 часов",
  ads=[("Отказ от cookie-баннеров", "Браузер сам отвечает на окна согласия, и ответ всегда «нет». Он знает основные платформы, никогда не нажимает «Принять», а если отказаться нельзя, не трогает баннер. Сайт не работает после отказа? Нажмите <b>Undo</b> в уведомлении или выберите это в меню <b>AD</b>: сайт забудет ответ, перезагрузится, и вы решите сами. Вход в аккаунт сохраняется."),
         ("YouTube без рекламы", "Рекламные блоки удаляются из данных плеера до старта, так что пропускать нечего. Реклама, вшитая в поток, приглушается и проматывается, а окно «блокировщики рекламы запрещены» убирается."),
       ("Spotify и Twitch", "Веб-плеер Spotify и Twitch приглушаются, пока идёт реклама."),
       ("Всплывающие окна и редиректы", "Окна, которые страница пытается открыть без вашего клика, отбрасываются. Для отдельных сайтов всплывающие окна можно разрешить."),
       ("Скрытые рекламные блоки", "Правила скрытия элементов из EasyList убирают пустые рекламные рамки и баннеры. Каждое правило сначала проверяется, поэтому сломанное правило не сломает страницу."),
       ("Дерево трекеров", "Кнопка с глазом считает сторонние сервисы на странице. Нажмите, чтобы увидеть, кто кого загружает: красный заблокирован, зелёный разрешённый сервис, серый любая другая третья сторона."),
       ("Отключить для сайта", "Кнопка AD показывает число заблокированного в реальном времени. Оттуда можно отключить блокировку для одного сайта, переключить скрытие элементов или обновить фильтры сразу."),
       ("Списки всегда свежие", "Восемь списков, включая EasyList, EasyPrivacy и наши правила для видеосайтов. Неизменившиеся списки повторно не скачиваются."),
       ("AdGuard, если нужен", "В настройках можно добавить расширение AdGuard вторым движком. По умолчанию оно выключено: занимает около 200 МБ, а встроенный блокировщик и так покрывает EasyList.")],

  priv_k="Приватность", priv_h="Выбирайте уровень приватности для каждой вкладки.",
  priv_p="Семь уровней, от блокировки трекеров до личности, которая исчезает вместе с вкладкой. Каждый уровень включает предыдущие, а уровень вкладки виден по цветному значку. Tor, прокси, персоны и панель приватности встроены.",
  priv_more="Как устроена приватность, уровень за уровнем",

  day_k="Каждый день", day_h="Мелочи, которыми вы пользуетесь каждый день.",
  day=[("Машина времени", "Перематывайте свой день назад, как видео. Выберите любой момент, посмотрите снимок страницы и все открытые тогда вкладки и верните их. Выключена, пока вы её не включите; хранится на вашем компьютере в зашифрованном виде 7 дней, приватные вкладки не записываются. Ctrl+Shift+Y."),
         ("Порядок во вкладках одним кликом", "Десятки открытых вкладок складываются в группы с названиями по сайтам и темам, отмена тоже в один клик. Находит дубликаты и может убирать вкладки, которые вы не трогали несколько дней, в архив с поиском. Ничего не покидает ваш компьютер."),
         ("Перевод на грузинский", "Страницы и субтитры видео на грузинском: переводятся целые предложения, ссылки сохраняются. Бесплатно, около 5 000 символов в день. Текст отправляется сервису MyMemory, поэтому браузер сначала спросит вас."),
         ("Открытие документов", "PDF, Word, Excel, PowerPoint и CSV открываются во вкладке: нажмите Ctrl+O, перетащите файл в окно или выберите Light Browser в «Открыть с помощью». Ничего не загружается в сеть; файл остаётся на вашем компьютере."),
         ("Подпись PDF", "Нарисуйте, напечатайте или загрузите подпись, поставьте её на любую страницу, перемещайте и меняйте размер, добавьте дату или строку текста и сохраните подписанную копию. Последняя подпись запоминается."),
         ("Правка Word и Excel", "Меняйте текст, заголовки и списки в .docx или ячейки, формулы, строки и листы в .xlsx и .csv, затем сохраните новый файл. Сохранение всегда идёт через «Сохранить как», поэтому оригинал не меняется."),
         ("Адресная строка, которая дописывает", "Наберите «you», нажмите Enter, и вы на YouTube. Подсказки берутся из закладок и истории, а также из общего списка сайтов, которые посещают другие пользователи."),
       ("Поиск страницы по словам", "Введите несколько слов в любом порядке, и адресная строка найдёт страницу: «404 facebook» покажет страницу 404 Friends в Facebook. Поиск идёт по истории и закладкам: по названию сайта, заголовку и адресу. Если ввести адрес, появятся подходящие адреса."),
       ("Открыть или найти", "Введите или вставьте адрес и выберите: перейти на сайт или поискать этот адрес в интернете. Ctrl+Backspace удаляет по одному слову. Работает в Windows."),
       ("Поисковики и ключевые слова", "Google, Bing, DuckDuckGo, Brave, Яндекс, Ecosia или любой адрес с %s. Встроено 24 ключевых слова: «yt lofi», «w rust», «gh light browser», «!maps tbilisi»."),
       ("Вкладки как вам удобно", "Закрепляйте, группируйте в шести цветах, дублируйте, выгружайте или закрывайте остальные. С 10 вкладок (число выбираете вы) панель превращается в вертикальный список."),
       ("Перетаскивание вкладок", "Вытащите вкладку из панели или выберите «Переместить в новое окно» в контекстном меню. Уровень приватности или персона переходят вместе с ней."),
       ("Поиск на странице", "Ctrl+F со счётчиком совпадений. F3 и Shift+F3 переходят между совпадениями."),
       ("Загрузки", "Скорость, прогресс, пауза, продолжение и отмена, открыть файл или папку. Выберите папку или пусть браузер спрашивает каждый раз. Ctrl+J."),
       ("Тёмная тема для всех сайтов", "Сайты со своей тёмной темой переключаются на неё. Остальные затемняются при отрисовке, картинки и видео не меняются. Включается в настройках или в меню ⋮."),
       ("Расширения Chrome Web Store", "Устанавливайте из Chrome Web Store, из .zip или .crx. На странице расширений видно потребление CPU и памяти каждого: зелёным, жёлтым или красным."),
       ("Расширения в приватных вкладках", "Ваши расширения работают и во вкладках Private и Shadow, во временных профилях, которые удаляются при закрытии последней вкладки. Вкладки Mask, Ghost и Disposable остаются без расширений."),
       ("Менеджер паролей", "Сохраняет, подставляет и генерирует пароли. Поиск, показ, копирование и удаление; удалённый пароль исчезает и на других устройствах. Ctrl+Shift+P."),
       ("Автозаполнение современных форм", "Заполняет многошаговые и собранные скриптами формы входа, например в Gmail. Нажмите на поле, чтобы выбрать любой сохранённый для сайта логин; у каждого отмечено, удался ли последний вход. Строка «Search all logins and autofill» вверху списка находит любую другую сохранённую запись; сайт видит только ту, что вы выберете."),
       ("Панель сохранения пароля", "После входа, который выглядит успешным, панель предлагает «Сохранить», «Никогда для этого сайта» или «Не сейчас». Пока вы не выберете, ничего не сохраняется, а в приватных вкладках браузер не спрашивает."),
       ("Закладки и история", "Ctrl+D добавляет страницу в закладки, панель закладок включается одним переключателем. История сгруппирована по дням, в ней есть поиск. Пока вы в аккаунте в Windows, последние 3 000 записей синхронизируются в зашифрованном виде."),
       ("Статистика использования", "lb://insights (Ctrl+Shift+U) показывает время на каждом сайте, время медиа, посещения, поисковые запросы и заблокированную рекламу по дням. Данные остаются на этом компьютере, а при отключении в настройках удаляются."),
       ("Кнопка аккаунта", "На панели инструментов видно фото профиля или инициалы с точкой синхронизации. По клику открывается небольшая панель с состоянием синхронизации. Фото синхронизируется на другие ваши компьютеры в зашифрованном виде."),
       ("Тренды сообщества", "Смотрите, какие сайты чаще всего попадают в общие подсказки сайтов, по категориям и странам, на странице трендов и в lb://insights. Сайт появляется только после 5 отчётов, страна после 10."),
       ("Разрешения сайтов", "Камера, микрофон, геолокация, уведомления и прочее запрашиваются один раз для сайта и запоминаются. Просмотреть или отозвать их можно в настройках."),
       ("Масштаб и сочетания клавиш", "Когда масштаб страницы не 100%, в адресной строке появляется индикатор. Привычные сочетания Chrome работают, включая Ctrl+Shift+T для возврата закрытой вкладки.")],

  sync_k="Синхронизация и импорт", sync_h="Переезд занимает минуту.",
  sync_p="Перенесите закладки, историю и сохранённые пароли из старого браузера. Дальше синхронизация держит все ваши компьютеры в актуальном состоянии, и с Windows, и с Linux. Данные шифруются фразой, которую знаете только вы.",
  sync_facts=["Синхронизируются закладки, пароли, автозаполнение, настройки и расширения Web Store, а в Windows ещё и последние 3 000 записей истории", "Синхронизация работает, пока вы в аккаунте. Чтобы остановить её, выйдите из аккаунта", "Новый компьютер полностью настраивается при первом входе", "Настройки устройства, например папка загрузок, остаются локальными", "Если забыть фразу, данные восстановить нельзя, потому что ключ есть только у вас"],
  sync_imp="Импорт из", sync_enc="Шифрование",
  sync_encv="AES-256-GCM с ключом, который создаётся из вашей фразы на вашем компьютере. Сервер хранит только шифротекст.",
  sync_note="Пароли Firefox пропускаются, как и логины Chrome или Edge, защищённые App-Bound Encryption. Импорт не пытается обойти это шифрование.",

  ai_k="ИИ-агенты", ai_h="У агентов свои вкладки.",
  ai_p="Дайте Claude или другому агенту отдельную сессию со своим портом, ключом и фоновыми вкладками. Несколько агентов могут работать одновременно, пока вы продолжаете пользоваться браузером, и ни один не займёт вашу текущую вкладку. Claude Code и Claude Desktop подключаются через встроенный MCP-сервер. Откройте вкладку агента, чтобы смотреть, как он работает: страница не дёргается, пока агент кликает, печатает и делает скриншоты.",
  ai_alt="Две вкладки ИИ-агентов, отмеченные фиолетовым и синим, рядом с вкладкой пользователя в Light Browser.",
  ai_more="Подробнее об ИИ-агентах", ai_win="Windows",

  dev_k="Разработчикам", dev_h="Знакомые инструменты.",
  dev=[("DevTools", "F12, правый клик → «Просмотреть код» или меню ⋮ открывают полноценные Chromium DevTools. В Linux это инспектор WebKit."),
       ("Адаптивный просмотр", "Смотрите страницу как на iPhone SE, iPhone 15 Pro, Pixel 8, Galaxy S23, iPad Mini, iPad Air, ноутбуке, мониторе или в любом заданном размере, с правильной плотностью пикселей."),
       ("Флаги движка", "Помимо встроенных переключателей, в настройках можно указать свои флаги Chromium. Они применяются при следующем запуске движка."),
       ("Отдельные экземпляры", "Ключ командной строки <code>instance</code> с именем запускает независимую копию со своим профилем, это удобно для тестов. Ключи <code>private</code>, <code>ghost</code> и <code>mode</code> открывают вкладку на нужном уровне приватности.")],

  rel_k="Надёжность", rel_h="Восстанавливается после сбоев и обновляется сам.",
  rel=[("Восстановление после сбоя", "Упавшая страница показывает причину и кнопку «Перезагрузить», адрес сохраняется. Зависшая страница отмечается ⌛. Если падает сам движок, браузер пересоздаёт его и перезагружает вкладку."),
       ("Вход не слетает", "Сайты помнят ваш вход после заморозки, глубокого сна, обновлений и перезапуска. Даже те, где вход обычно заканчивается вместе с закрытием браузера: в Windows он хранится на вашем ПК в зашифрованном виде и возвращается до загрузки первой страницы. Нужна настройка «Restore tabs on startup», она включена по умолчанию. На приватные вкладки это не распространяется."),
       ("Тяжёлые приложения работают", "Режим Chromium для слабых устройств намеренно выключен: он вдвое урезает лимит памяти JavaScript, и такие приложения, как Figma и Google Docs, падают."),
       ("Проверенные автообновления", "Браузер проверяет GitHub через 15 секунд после запуска, затем каждый час. Новая версия ставится, только если совпадает контрольная сумма SHA-256, и только пока вас нет за компьютером или при закрытии браузера."),
       ("DNS, который не ломается", "Имена разрешаются по HTTPS через Cloudflare, поэтому страницы открываются, даже если системный DNS сломан или заблокирован."),
       ("Без прав администратора", "Установщик ставит браузер для текущего пользователя, поэтому ни установка, ни обновление не вызывают окно UAC.")],
  rel_more="Как проверяются обновления",

  lin_k="Linux", lin_h="Маленькое нативное приложение для Linux.",
  lin_p="В Linux Light Browser это приложение на GTK 4 и libadwaita с движком WebKitGTK, который уже есть в вашем дистрибутиве. С версией для Windows у него общие блокировщик рекламы, внутренние страницы и аккаунт синхронизации. Работает в Ubuntu 24.04+ и Debian 12+, amd64.",
  lin_yes_h="Уже работает в Linux",
  lin_yes=["Вкладки с закреплением, выгрузкой и индикатором звука", "Подсказки адресной строки, ключевые слова и поисковики", "Блокировщик рекламы со скрытием элементов и обработкой YouTube, Spotify и Twitch",
           "Ленивое восстановление сессии, ленивые фоновые вкладки и лимит памяти", "Сквозная шифрованная синхронизация с тем же аккаунтом, что и в Windows", "Менеджер паролей, автозаполнение и панель сохранения пароля",
           "Загрузки, поиск на странице, разрешения сайтов, масштаб и темы", "DevTools (инспектор WebKit) и уведомления об обновлениях"],
  lin_no_h="Пока только в Windows",
  lin_no=["Машина времени, порядок во вкладках, битва за память, перевод на грузинский и отказ от cookie-баннеров", "Просмотр документов (PDF, Word, Excel, PowerPoint)", "Уровни приватности, Tor и прокси", "Расширения Chrome Web Store и AdGuard", "ИИ-агенты и MCP-сервер", "Импорт из других браузеров",
          "Панель закладок, группы вкладок и вертикальные вкладки", "Пауза и продолжение загрузок", "Статистика использования и синхронизация истории", "Самостоятельная установка обновлений: Linux показывает уведомление, а новый пакет вы ставите сами"],
  dl_linux="Скачать для Linux",
),
}

NO = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 12h12"/></svg>'

def cards(items, cls="cards"):
    body = "\n".join(f'        <div class="card"><h3>{h}</h3><p>{p}</p></div>' for h, p in items)
    return f'      <div class="{cls}">\n{body}\n      </div>'

def facts(lst):
    return "".join(f'<li>{ICON["check"]}<span>{x}</span></li>' for x in lst)

def sec_h(k, h, p=None):
    intro = f'<p class="intro">{p}</p>' if p else ""
    return f'      <header class="sec-h"><p class="kicker">{k}</p><h2>{h}</h2>{intro}</header>'

def page(lang):
    s = C[lang]
    toc = "".join(f'<a href="#{i}">{t}</a>' for i, t in s["toc"])
    extra = f'      <nav class="toc" aria-label="{s["toc_label"]}">{toc}</nav>'
    life = "".join(f'<li><i></i><b>{a}</b><span>{b}</span></li>' for a, b in LIFE[lang])
    lists = "".join(f"<li>{x}</li>" for x in LISTS)
    levels = "".join(f'<li style="--i:{n}"><span>{n + 1}</span>{x}</li>' for n, x in enumerate(LEVELS))
    browsers = "".join(f"<li>{x}</li>" for x in BROWSERS)
    yes = "".join(f'<li>{ICON["check"]}<span>{x}</span></li>' for x in s["lin_yes"])
    no = "".join(f'<li>{NO}<span>{x}</span></li>' for x in s["lin_no"])
    arrow = ICON["arrow"]
    own = "".join(f'<a class="more-link" href="{href(x, lang)}">{label(x, lang)} {arrow}</a>' for x in ("time-machine/", "ram-battle/", "documents/", "georgian/"))

    main = f'''{page_head(s["kicker"], s["h1"], s["lead"], extra)}
    <figure class="shotfig feat-shot">
      <div class="frame">
        <picture>
          <source type="image/webp" srcset="/img/hero.webp">
          <img src="/img/hero.jpg" width="1584" height="992" alt="{s["shot_alt"]}" decoding="async">
        </picture>
      </div>
      <figcaption>{s["shot_cap"]}</figcaption>
    </figure>

    <section id="speed" class="block feat-sec">
      <div class="feat-intro">
        <div>
          <p class="kicker">{s["speed_k"]}</p>
          <h2>{s["speed_h"]}</h2>
          <p class="intro">{s["speed_p"]}</p>
          <ul class="facts">{facts(s["speed_facts"])}</ul>
        </div>
        <figure class="panel reveal" aria-hidden="true">
          <ol class="life">{life}</ol>
          <div class="mem"><span style="--w:100%"></span><span style="--w:46%"></span><span style="--w:8%"></span><span style="--w:2%"></span></div>
        </figure>
      </div>
{cards(s["speed"])}
    </section>

    <section id="blocking" class="block feat-sec">
{sec_h(s["ads_k"], s["ads_h"], s["ads_p"])}
      <p class="pl">{s["ads_lists"]}</p>
      <ul class="chips">{lists}</ul>
{cards(s["ads"], "cards two-up")}
    </section>

    <section id="privacy" class="block feat-sec">
{sec_h(s["priv_k"], s["priv_h"], s["priv_p"])}
      <ol class="lvl-strip">{levels}</ol>
      <a class="more-link" href="{href("privacy/", lang)}">{s["priv_more"]} {arrow}</a>
    </section>

    <section id="everyday" class="block feat-sec">
{sec_h(s["day_k"], s["day_h"])}
{cards(s["day"])}
      <p class="feat-more feat-own">{own}</p>
    </section>

    <section id="sync" class="block feat-sec">
      <div class="feat-intro">
        <div>
          <p class="kicker">{s["sync_k"]}</p>
          <h2>{s["sync_h"]}</h2>
          <p class="intro">{s["sync_p"]}</p>
          <ul class="facts">{facts(s["sync_facts"])}</ul>
        </div>
        <figure class="panel reveal">
          <p class="pl">{s["sync_imp"]}</p>
          <ul class="chips">{browsers}</ul>
          <p class="pl">{s["sync_enc"]}</p>
          <p class="enc"><i class="lock"></i>{s["sync_encv"]}</p>
          <p class="feat-note">{s["sync_note"]}</p>
        </figure>
      </div>
    </section>

    <section id="ai" class="block feat-sec">
      <div class="feat-intro">
        <div>
          <p class="kicker">{s["ai_k"]} <span class="badge">{s["ai_win"]}</span></p>
          <h2>{s["ai_h"]}</h2>
          <p class="intro">{s["ai_p"]}</p>
          <a class="more-link" href="{href("ai/", lang)}">{s["ai_more"]} {arrow}</a>
        </div>
        <figure class="shotfig reveal">
          <div class="frame"><img src="/img/agents-poster.webp" width="1280" height="800" alt="{s["ai_alt"]}" loading="lazy" decoding="async"></div>
        </figure>
      </div>
    </section>

    <section id="dev" class="block feat-sec">
{sec_h(s["dev_k"], s["dev_h"])}
{cards(s["dev"], "cards two-up")}
    </section>

    <section id="reliability" class="block feat-sec">
{sec_h(s["rel_k"], s["rel_h"])}
{cards(s["rel"])}
      <a class="more-link feat-more" href="{href("security/", lang)}">{s["rel_more"]} {arrow}</a>
    </section>

    <section id="linux" class="block feat-sec">
{sec_h(s["lin_k"], s["lin_h"], s["lin_p"])}
      <div class="lin-split">
        <div class="lin-col"><h3>{s["lin_yes_h"]}</h3><ul class="facts">{yes}</ul></div>
        <div class="lin-col lin-no"><h3>{s["lin_no_h"]}</h3><ul class="facts">{no}</ul></div>
      </div>
      <a class="more-link feat-more" href="{href("download/", lang)}">{s["dl_linux"]} {arrow}</a>
    </section>

{cta_band(lang)}'''
    return dict(title=s["title"], desc=s["desc"], main=main, cls="sub")
