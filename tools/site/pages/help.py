# /help/ — Help & FAQ: grouped questions, keyboard shortcuts, bug reports, contact.
import re
from core import ICON, GH, ISSUES, MAIL, href, page_head, cta_band

SLUG = "help/"
ADV = "https://github.com/ddatunashvili/light_browser/security/advisories/new"
PROFILE = r"%LOCALAPPDATA%\LightBrowser\Profile"

# FAQ groups: (anchor, title, [(question, answer html)]). Answers may contain {dl}, {sec}, {priv}, {perf}, {ai} links.
FAQ = {
"en": [
 ("start", "Getting started", [
  ("What is Light Browser?", "A small browser for Windows 10, Windows 11 and Linux. It draws pages with the web engine your system already has (Microsoft Edge WebView2 on Windows, WebKitGTK on Linux) and adds an ad blocker, tab sleeping, privacy levels, encrypted sync and sessions for AI agents."),
  ("Is it Chromium?", "On Windows, pages are drawn by Microsoft’s WebView2, which is Chromium and already part of Windows 10 and 11. Everything around it, from the tabs to the ad blocker, is ours. On Linux it uses WebKitGTK."),
  ("Is it really free?", "Yes. There is no paid tier, and the browser shows no ads of its own."),
  ("How do I move over from Chrome or Edge?", "The welcome page offers an import on first start. Later, open <b>⋮ → Account &amp; Sync</b>, click <b>Detect browsers</b>, choose the profiles and data, then <b>Import</b>. Bookmarks, history and saved passwords come over from Chrome, Edge, Brave, Opera, Vivaldi and Firefox. Chrome and Edge passwords protected by app-bound encryption, and Firefox passwords, are skipped. Import is Windows only for now."),
  ("How do I make it my default browser?", "Use the button on the welcome page, or open Windows <b>Settings → Apps → Default apps</b> and choose Light Browser."),
 ]),
 ("ads", "Ad blocker", [
  ("A site looks broken or will not load. What should I try?", "Click the <b>AD</b> button in the toolbar, turn the blocker off for that site and reload. The choice is remembered for that site only. If the page still breaks, see <a href=\"#trouble\">Troubleshooting</a> and tell us the address."),
  ("Why do I still see an ad?", "Filter lists update by themselves every 6 hours on Windows and once a day on Linux. To fetch them right now, choose <b>⋮ → Update ad filters now</b>. If the ad stays, report the page address on GitHub."),
  ("Does it block YouTube ads?", "Yes. Ad slots are removed from the player’s data before it loads them, so there is nothing to skip. When YouTube changes something, a filter update usually fixes it within hours, without a new browser version."),
  ("Can I use my own blocker or extensions?", "Yes. Chrome extensions install from the Chrome Web Store on Windows, and an optional AdGuard extension is included."),
 ]),
 ("privacy", "Privacy", [
  ("What leaves my PC?", "Encrypted sync data if you sign in, and the domains of sites you visit for shared address-bar suggestions unless you turn that off in Settings. Never full addresses or your history. The browser sends no telemetry or usage statistics. {priv}"),
  ("What do the privacy levels do?", "Every tab can run at one of seven levels: Normal blocks trackers, Private saves nothing, Shadow seals each site off, Mask makes you look like everyone else, Ghost gives each tab a new identity, Disposable is gone when you close it, and Ghost Internet combines all of it. Pick one on <code>lb://privacy</code> or with the shield button."),
  ("Is my browsing history synced?", "No. History stays in a file on this PC and is never synced or shared. Private levels are not recorded at all."),
 ]),
 ("sync", "Sync and passwords", [
  ("How does sync work?", "Sign in under <b>⋮ → Account &amp; Sync</b>. Bookmarks, passwords, autofill, settings and Web Store extensions then sync about every two minutes. Everything is encrypted on your device with AES-256-GCM, using a passphrase only you know. The server only ever stores ciphertext."),
  ("I forgot my sync passphrase.", "We cannot recover or reset it, because it never leaves your device. That is what keeps your synced data unreadable to anyone else, including us. Data already on your PCs stays where it is."),
  ("Where are my passwords stored?", "On Windows, in your profile folder, encrypted with Windows DPAPI. On Linux, sealed with a key kept in your keyring (GNOME Keyring or KWallet). Open the password manager with <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>."),
  ("Does sync work between Windows and Linux?", "Yes. Both use the same account and the same encryption, so bookmarks, passwords and autofill move between them."),
 ]),
 ("ai", "AI agents", [
  ("What is an agent session?", "On <code>lb://ai</code> you start a session for an agent such as Claude. It gets its own local port, key and tabs, and it never takes over the tab you are using. Several agents can work at once. AI features are Windows only for now. {ai}"),
  ("Does it work with Claude Code?", "Yes, and with Claude Desktop or any other MCP client. Light Browser includes an MCP server. The MCP button on <code>lb://ai</code> copies a ready <code>claude mcp add</code> command, and Claude then works in that session’s tabs."),
  ("Can I limit what an agent does?", "Yes, per session. Allow only certain sites, make the session read-only, or have it ask you first before anything that looks like paying, sending or deleting."),
  ("Can a website reach the agent connection?", "No. Each session listens on 127.0.0.1 only, needs its own key, and refuses any request that carries an Origin header, which browsers always send from web pages. {sec}"),
 ]),
 ("linux", "Linux", [
  ("Which distributions are supported?", "64-bit (amd64) systems with GTK 4.10+, libadwaita 1.4+ and WebKitGTK 6.0, such as Ubuntu 24.04 or newer and Debian 13 or newer. The .deb installs these libraries for you; the tarball expects them to be there. {dl}"),
  ("What is missing on Linux?", "Encrypted sync and the password manager work, on the same account as Windows. Importing from other browsers, the bookmarks bar, tab groups, AI agents and self-installing updates are Windows only for now."),
  ("How do I update on Linux?", "The browser shows a notice when a new version is out. Download the new .deb and install it with <code>sudo apt install ./lightbrowser_*_amd64.deb</code>."),
  ("Where are my settings on Linux?", "Settings, session and sync data are in <code>~/.config/lightbrowser</code>. Cache and the compiled ad filter are in <code>~/.cache/lightbrowser</code>."),
 ]),
 ("trouble", "Troubleshooting", [
  ("Windows says “Windows protected your PC”.", "That is Microsoft Defender SmartScreen. Light Browser releases are not code-signed yet, so a freshly downloaded installer can trigger it. Click <b>More info</b>, check that the app is <code>LightBrowser-Setup.exe</code>, then <b>Run anyway</b>. To be sure the file is ours, verify its checksum first. {verify}"),
  ("It says the WebView2 Runtime is not installed.", "Light Browser draws pages with Microsoft Edge WebView2. The installer adds it automatically, but the portable .exe cannot. Click <b>Yes</b> in the message to open Microsoft’s download page, install the Evergreen Runtime, then start Light Browser again. Or use the installer instead."),
  ("One site is broken.", "Work through these in order: turn the ad blocker off for the site with the <b>AD</b> button and reload; open the page in a Normal tab rather than a private level; clear that site’s data. If it still fails, report the address on GitHub."),
  ("How do I reset all settings?", f"There is no reset button yet. Close Light Browser, then rename or delete <code>settings.json</code> in <code>{PROFILE}</code> (on Linux: <code>~/.config/lightbrowser/settings.json</code>). The next start opens the welcome page with default settings. To start completely fresh, rename the whole <code>Profile</code> folder instead. That also removes bookmarks, passwords and history on this PC, so sign in to sync afterwards to get them back."),
  ("Where does Light Browser keep my data?", f"On Windows, in <code>{PROFILE}</code>: cache, cookies, settings, history, saved passwords (encrypted) and update state. Paste the path into the File Explorer address bar to open it. On Linux, in <code>~/.config/lightbrowser</code> and <code>~/.cache/lightbrowser</code>."),
  ("Are there log files?", "The Windows version does not write a log file. For a bug report, the most useful details are the version from <b>⋮ → About</b>, the page address and any errors in the DevTools console (<kbd>F12</kbd>). On Linux, start <code>lightbrowser</code> from a terminal and copy what it prints."),
  ("How do I uninstall it?", f"Open Windows <b>Settings → Apps → Installed apps</b>, find Light Browser and choose <b>Uninstall</b>. Your profile stays behind; delete <code>%LOCALAPPDATA%\\LightBrowser</code> to remove it too. On Linux: <code>sudo apt remove lightbrowser</code>."),
 ]),
],
"ka": [
 ("start", "პირველი ნაბიჯები", [
  ("რა არის Light Browser?", "პატარა ბრაუზერი Windows 10-ის, Windows 11-ისა და Linux-ისთვის. გვერდებს იმ ვებ-ძრავით ხატავს, რომელიც თქვენს სისტემაში უკვე არის (Windows-ზე Microsoft Edge WebView2, Linux-ზე WebKitGTK), და ამატებს რეკლამის ბლოკერს, ტაბების დაძინებას, დაცვის დონეებს, დაშიფრულ სინქრონიზაციას და სესიებს AI აგენტებისთვის."),
  ("ეს Chromium-ია?", "Windows-ზე გვერდებს Microsoft-ის WebView2 ხატავს — ეს Chromium-ია და Windows 10-სა და 11-ში უკვე არის. დანარჩენი ყველაფერი, ტაბებიდან რეკლამის ბლოკერამდე, ჩვენი გაკეთებულია. Linux-ზე WebKitGTK გამოიყენება."),
  ("მართლა უფასოა?", "დიახ. ფასიანი ვერსია არ არსებობს და ბრაუზერი საკუთარ რეკლამას არ აჩვენებს."),
  ("როგორ გადმოვიტანო მონაცემები Chrome-იდან ან Edge-იდან?", "პირველი გაშვებისას მისასალმებელი გვერდი იმპორტს თავად შემოგთავაზებთ. მოგვიანებით გახსენით <b>⋮ → Account &amp; Sync</b>, დააჭირეთ <b>Detect browsers</b>-ს, აირჩიეთ პროფილები და მონაცემები, შემდეგ კი <b>Import</b>. სანიშნეები, ისტორია და შენახული პაროლები გადმოდის Chrome-იდან, Edge-იდან, Brave-იდან, Opera-დან, Vivaldi-დან და Firefox-იდან. Chrome-ისა და Edge-ის პაროლები, რომლებიც app-bound დაშიფვრითაა დაცული, და Firefox-ის პაროლები არ გადმოდის. იმპორტი ჯერჯერობით მხოლოდ Windows-ზე მუშაობს."),
  ("როგორ გავხადო მთავარ ბრაუზერად?", "გამოიყენეთ ღილაკი მისასალმებელ გვერდზე, ან გახსენით Windows-ის <b>Settings → Apps → Default apps</b> და აირჩიეთ Light Browser."),
 ]),
 ("ads", "რეკლამის ბლოკერი", [
  ("საიტი არასწორად ჩანს ან არ იტვირთება. რა ვცადო?", "დააჭირეთ ხელსაწყოთა ზოლში <b>AD</b> ღილაკს, გამორთეთ ბლოკერი ამ საიტისთვის და გვერდი განაახლეთ. ეს არჩევანი მხოლოდ ამ საიტზე დაიმახსოვრება. თუ გვერდი ისევ არ მუშაობს, ნახეთ <a href=\"#trouble\">პრობლემების მოგვარება</a> და გამოგვიგზავნეთ მისამართი."),
  ("რეკლამა მაინც ჩანს. რატომ?", "ფილტრების სიები თავისით ახლდება: Windows-ზე ყოველ 6 საათში, Linux-ზე დღეში ერთხელ. ახლავე განსაახლებლად აირჩიეთ <b>⋮ → Update ad filters now</b>. თუ რეკლამა არ ქრება, გამოგვიგზავნეთ გვერდის მისამართი GitHub-ზე."),
  ("YouTube-ის რეკლამას ბლოკავს?", "დიახ. რეკლამის ადგილები პლეერის მონაცემებიდან მანამდე იშლება, სანამ პლეერი მათ ჩატვირთავს, ამიტომ გამოსატოვებელი არაფერია. თუ YouTube რამეს შეცვლის, ფილტრის განახლება ჩვეულებრივ რამდენიმე საათში აგვარებს საქმეს, ბრაუზერის ახალი ვერსიის გარეშე."),
  ("შემიძლია საკუთარი ბლოკერის ან გაფართოებების გამოყენება?", "დიახ. Windows-ზე Chrome-ის გაფართოებები Chrome Web Store-იდან დგება, AdGuard-ის გაფართოება კი ბრაუზერს თან ახლავს და სურვილისამებრ ირთვება."),
 ]),
 ("privacy", "კონფიდენციალურობა", [
  ("რა იგზავნება ჩემი კომპიუტერიდან?", "თუ ანგარიშში შეხვალთ, დაშიფრული სინქრონიზაციის მონაცემები. მისამართის ზოლის საერთო შეთავაზებებისთვის კი — იმ საიტების დომენები, რომლებსაც სტუმრობთ, თუ ამას პარამეტრებში არ გამორთავთ. სრული მისამართები და ისტორია არასოდეს. ბრაუზერი ტელემეტრიას და გამოყენების სტატისტიკას არ აგზავნის. {priv}"),
  ("რას აკეთებს დაცვის დონეები?", "ყოველი ტაბი შვიდიდან ერთ-ერთ დონეზე შეიძლება მუშაობდეს: Normal ტრეკერებს ბლოკავს, Private არაფერს ინახავს, Shadow ყოველ საიტს ცალკე გარემოში ხსნის, Mask-ით სხვებისგან ვერ გაგარჩევენ, Ghost ყოველ ტაბს ახალ იდენტობას აძლევს, Disposable ტაბი დახურვისას უკვალოდ ქრება, Ghost Internet კი ყველაფერს ერთად აერთიანებს. დონე აირჩიეთ <code>lb://privacy</code>-ზე ან ფარის ღილაკით."),
  ("ჩემი ისტორია სინქრონდება?", "არა. ისტორია ამ კომპიუტერზე, ფაილში ინახება და არც სინქრონდება, არც სადმე იგზავნება. პირად დონეებზე ისტორია საერთოდ არ იწერება."),
 ]),
 ("sync", "სინქრონიზაცია და პაროლები", [
  ("როგორ მუშაობს სინქრონიზაცია?", "შედით ანგარიშში: <b>⋮ → Account &amp; Sync</b>. ამის შემდეგ სანიშნეები, პაროლები, ავტოშევსება, პარამეტრები და Web Store-ის გაფართოებები დაახლოებით ყოველ ორ წუთში სინქრონდება. ყველაფერი თქვენსავე მოწყობილობაზე იშიფრება AES-256-GCM-ით, ფრაზით, რომელიც მხოლოდ თქვენ იცით. სერვერზე მხოლოდ დაშიფრული მონაცემები ინახება."),
  ("სინქრონიზაციის ფრაზა დამავიწყდა.", "მის აღდგენას ან შეცვლას ვერ შევძლებთ, რადგან ფრაზა თქვენს მოწყობილობას არასოდეს ტოვებს. სწორედ ამიტომ ვერავინ, მათ შორის ვერც ჩვენ, ვერ წაიკითხავს თქვენს სინქრონიზებულ მონაცემებს. ის, რაც უკვე თქვენს კომპიუტერებზეა, ადგილზე რჩება."),
  ("სად ინახება ჩემი პაროლები?", "Windows-ზე — პროფილის საქაღალდეში, Windows DPAPI-ით დაშიფრული. Linux-ზე — გასაღებით დალუქული, რომელიც თქვენს keyring-შია (GNOME Keyring ან KWallet). პაროლების მენეჯერი იხსნება კლავიშებით <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>."),
  ("სინქრონიზაცია Windows-სა და Linux-ს შორის მუშაობს?", "დიახ. ორივე ერთსა და იმავე ანგარიშს და ერთსა და იმავე დაშიფვრას იყენებს, ასე რომ, სანიშნეები, პაროლები და ავტოშევსება ერთიდან მეორეზე გადადის."),
 ]),
 ("ai", "AI აგენტები", [
  ("რა არის აგენტის სესია?", "<code>lb://ai</code>-ზე აგენტისთვის, მაგალითად Claude-ისთვის, სესიას ხსნით. მას საკუთარი ლოკალური პორტი, გასაღები და ტაბები აქვს, იმ ტაბს კი, რომელშიც თქვენ ხართ, არასოდეს დაიკავებს. რამდენიმე აგენტს ერთდროულად შეუძლია მუშაობა. AI ფუნქციები ჯერჯერობით მხოლოდ Windows-ზეა. {ai}"),
  ("Claude Code-თან მუშაობს?", "დიახ, ისევე როგორც Claude Desktop-თან და ნებისმიერ სხვა MCP კლიენტთან. Light Browser-ში MCP სერვერი ჩაშენებულია: <code>lb://ai</code>-ზე MCP ღილაკი მზა <code>claude mcp add</code> ბრძანებას აკოპირებს, შემდეგ კი Claude ამ სესიის ტაბებში მუშაობს."),
  ("შემიძლია აგენტის შეზღუდვა?", "დიახ, თითოეულ სესიაზე ცალკე. დაუშვით მხოლოდ გარკვეული საიტები, ჩართეთ მხოლოდ წაკითხვის რეჟიმი, ან მოითხოვეთ, რომ ყველაფერზე, რაც გადახდას, გაგზავნას ან წაშლას ჰგავს, ჯერ თქვენ გკითხოთ."),
  ("შეუძლია საიტს აგენტის კავშირს მიწვდეს?", "არა. ყოველი სესია მხოლოდ 127.0.0.1-ზე უსმენს, საკუთარ გასაღებს ითხოვს და უარყოფს ყველა მოთხოვნას Origin სათაურით, რომელსაც ბრაუზერი ვებგვერდებიდან ყოველთვის აგზავნის. {sec}"),
 ]),
 ("linux", "Linux", [
  ("რომელი დისტრიბუტივებია მხარდაჭერილი?", "64-ბიტიანი (amd64) სისტემები GTK 4.10+-ით, libadwaita 1.4+-ით და WebKitGTK 6.0-ით — მაგალითად, Ubuntu 24.04 და უფრო ახალი, Debian 13 და უფრო ახალი. .deb ამ ბიბლიოთეკებს თავად დააყენებს, არქივის შემთხვევაში კი ისინი სისტემაში უკვე უნდა იყოს. {dl}"),
  ("რა აკლია Linux-ის ვერსიას?", "დაშიფრული სინქრონიზაცია და პაროლების მენეჯერი მუშაობს, იმავე ანგარიშით, რაც Windows-ზე. სხვა ბრაუზერებიდან იმპორტი, სანიშნეების ზოლი, ტაბების ჯგუფები, AI აგენტები და განახლებების ავტომატური დაყენება ჯერჯერობით მხოლოდ Windows-ზეა."),
  ("როგორ განვაახლო Linux-ზე?", "ახალი ვერსიის გამოსვლისას ბრაუზერი შეგატყობინებთ. ჩამოტვირთეთ ახალი .deb და დააყენეთ ბრძანებით <code>sudo apt install ./lightbrowser_*_amd64.deb</code>."),
  ("სად ინახება პარამეტრები Linux-ზე?", "პარამეტრები, სესია და სინქრონიზაციის მონაცემები — <code>~/.config/lightbrowser</code>-ში. ქეში და რეკლამის კომპილირებული ფილტრი — <code>~/.cache/lightbrowser</code>-ში."),
 ]),
 ("trouble", "პრობლემების მოგვარება", [
  ("Windows წერს „Windows protected your PC“.", "ეს Microsoft Defender SmartScreen-ია. Light Browser-ის ვერსიებს ჯერ ციფრული ხელმოწერა არ აქვს, ამიტომ ახლად ჩამოტვირთულ ინსტალერზე ეს ფანჯარა შეიძლება გამოჩნდეს. დააჭირეთ <b>More info</b>-ს, დარწმუნდით, რომ ფაილი <code>LightBrowser-Setup.exe</code>-ია, და აირჩიეთ <b>Run anyway</b>. თუ გსურთ დარწმუნდეთ, რომ ფაილი ჩვენია, ჯერ საკონტროლო ჯამი შეამოწმეთ. {verify}"),
  ("წერს, რომ WebView2 Runtime არ არის დაყენებული.", "Light Browser გვერდებს Microsoft Edge WebView2-ით ხატავს. ინსტალერი მას ავტომატურად აყენებს, პორტატული .exe კი — ვერა. შეტყობინებაში დააჭირეთ <b>Yes</b>-ს, გაიხსნება Microsoft-ის გვერდი; დააყენეთ Evergreen Runtime და Light Browser თავიდან გაუშვით. ან უბრალოდ ინსტალერი გამოიყენეთ."),
  ("ერთი საიტი არ მუშაობს.", "სცადეთ ამ თანმიმდევრობით: <b>AD</b> ღილაკით გამორთეთ ბლოკერი ამ საიტისთვის და განაახლეთ გვერდი; გახსენით გვერდი ჩვეულებრივ (Normal) ტაბში და არა პირად დონეზე; წაშალეთ ამ საიტის მონაცემები. თუ მაინც არ მუშაობს, გამოგვიგზავნეთ მისამართი GitHub-ზე."),
  ("როგორ დავაბრუნო ყველა პარამეტრი საწყის მდგომარეობაში?", f"ამისთვის ცალკე ღილაკი ჯერ არ არის. დახურეთ Light Browser, შემდეგ გადაარქვით სახელი ან წაშალეთ <code>settings.json</code> საქაღალდეში <code>{PROFILE}</code> (Linux-ზე: <code>~/.config/lightbrowser/settings.json</code>). შემდეგი გაშვებისას მისასალმებელი გვერდი ნაგულისხმევი პარამეტრებით გაიხსნება. სრულიად სუფთა დასაწყისისთვის მთელ <code>Profile</code> საქაღალდეს გადაარქვით სახელი. ამით ამ კომპიუტერიდან სანიშნეები, პაროლები და ისტორიაც გაქრება, ამიტომ შემდეგ ანგარიშში შედით და სინქრონიზაცია მათ დაგიბრუნებთ."),
  ("სად ინახავს Light Browser ჩემს მონაცემებს?", f"Windows-ზე — <code>{PROFILE}</code>-ში: ქეში, cookie-ები, პარამეტრები, ისტორია, შენახული პაროლები (დაშიფრული) და განახლების მდგომარეობა. გასახსნელად ეს მისამართი ჩასვით File Explorer-ის მისამართის ზოლში. Linux-ზე — <code>~/.config/lightbrowser</code>-სა და <code>~/.cache/lightbrowser</code>-ში."),
  ("არსებობს ლოგ-ფაილები?", "Windows-ის ვერსია ლოგ-ფაილს არ წერს. ხარვეზის შეტყობინებისთვის ყველაზე სასარგებლოა ვერსია (<b>⋮ → About</b>), გვერდის მისამართი და შეცდომები DevTools-ის კონსოლში (<kbd>F12</kbd>). Linux-ზე გაუშვით <code>lightbrowser</code> ტერმინალიდან და დააკოპირეთ, რასაც დაბეჭდავს."),
  ("როგორ წავშალო?", f"გახსენით Windows-ის <b>Settings → Apps → Installed apps</b>, იპოვეთ Light Browser და აირჩიეთ <b>Uninstall</b>. პროფილი ადგილზე რჩება; მის მოსაშორებლად წაშალეთ <code>%LOCALAPPDATA%\\LightBrowser</code>. Linux-ზე: <code>sudo apt remove lightbrowser</code>."),
 ]),
],
}

LINKS = {
"en": dict(dl='<a href="{h}download/#requirements">System requirements</a>.', sec='<a href="{h}security/">How it is protected</a>.',
           priv='<a href="{h}privacy/">More on privacy</a>.', ai='<a href="{h}ai/">More on AI agents</a>.', verify='<a href="{h}download/#verify">How to verify</a>.'),
"ka": dict(dl='<a href="{h}download/#requirements">სისტემური მოთხოვნები</a>.', sec='<a href="{h}security/">როგორ არის დაცული</a>.',
           priv='<a href="{h}privacy/">დაწვრილებით კონფიდენციალურობაზე</a>.', ai='<a href="{h}ai/">დაწვრილებით AI აგენტებზე</a>.', verify='<a href="{h}download/#verify">როგორ შევამოწმო</a>.'),
}

K = lambda *keys: " + ".join(f"<kbd>{k}</kbd>" for k in keys)
SHORTCUTS = [
  ((K("Ctrl", "T"), K("Ctrl", "W")), ("New tab / close tab", "ახალი ტაბი / ტაბის დახურვა")),
  ((K("Ctrl", "Shift", "T"),), ("Reopen the last closed tab", "ბოლოს დახურული ტაბის აღდგენა")),
  ((K("Ctrl", "Tab"), K("Ctrl", "1") + "…" + K("9")), ("Switch tabs", "ტაბებს შორის გადართვა")),
  ((K("Ctrl", "L"), K("Alt", "D"), K("F6")), ("Go to the address bar", "მისამართის ზოლზე გადასვლა")),
  ((K("Alt", "←"), K("Alt", "→")), ("Back / forward", "უკან / წინ")),
  ((K("F5"), K("Ctrl", "R"), K("Esc")), ("Reload / stop", "განახლება / შეჩერება")),
  ((K("Ctrl", "F"), K("F3"), K("Shift", "F3")), ("Find in page, next / previous match", "გვერდზე ძებნა, შემდეგი / წინა დამთხვევა")),
  ((K("Ctrl", "D"),), ("Bookmark this page", "გვერდის სანიშნეებში დამატება")),
  ((K("Ctrl", "H"),), ("History", "ისტორია")),
  ((K("Ctrl", "J"),), ("Downloads", "ჩამოტვირთვები")),
  ((K("Ctrl", "Shift", "P"),), ("Password manager", "პაროლების მენეჯერი")),
  ((K("Ctrl", "Shift", "M"),), ("Resource monitor", "რესურსების მონიტორი")),
  ((K("Ctrl", ","),), ("Settings", "პარამეტრები")),
  ((K("Ctrl", "+"), K("Ctrl", "−"), K("Ctrl", "0")), ("Zoom in / out / reset", "გადიდება / დაპატარავება / საწყისი ზომა")),
  ((K("Ctrl", "P"),), ("Print", "ბეჭდვა")),
  ((K("F11"),), ("Full screen", "სრული ეკრანი")),
  ((K("F12"),), ("Developer tools", "დეველოპერის ხელსაწყოები")),
  ((K("Ctrl", "Shift", "Del"),), ("Clear the cache", "ქეშის გასუფთავება")),
]

C = {
"en": dict(
  title="Help & FAQ — Light Browser",
  desc="Answers about Light Browser: getting started, the ad blocker, privacy, sync and passwords, AI agents, Linux and troubleshooting. Plus keyboard shortcuts, how to report a bug and how to contact us.",
  kicker="Help", h1="Help & FAQ",
  lead="Quick answers to common questions, the keyboard shortcuts, and how to reach us when something is not right.",
  toc_extra=[("shortcuts", "Shortcuts"), ("bug", "Report a bug"), ("contact", "Contact")],
  faq_k="Questions", faq_h="Frequently asked questions",
  sc_k="Keyboard", sc_h="Keyboard shortcuts", sc_cols=("Keys", "Action"),
  sc_cap="These are the Windows shortcuts. The Linux version supports most of them.",
  bug_k="Bugs", bug_h="Report a bug",
  bug_p="Bugs and feature requests go to the issue tracker on GitHub. You need a free GitHub account. One problem per issue helps us fix it faster.",
  bug_btn="Open an issue on GitHub", bug_mail="No GitHub account? Email us instead.",
  bug_list_h="Please include",
  bug_list=["Your Light Browser version, from <b>⋮ → About</b>",
            "Windows version, or your Linux distribution and version",
            "Installer, portable .exe, .deb or tarball",
            "The page address, if it happens on a particular site",
            "Steps to make it happen again, what you expected and what happened instead",
            "Whether it still happens with the ad blocker off for that site",
            "A screenshot or errors from the DevTools console (<kbd>F12</kbd>), with your personal data removed"],
  bug_sec='Found a security problem? Do not open a public issue. Report it privately as described on the <a href="{h}security/">Security</a> page.',
  ct_k="Contact", ct_h="Contact us",
  ct_p="Light Browser is made by 404 Friends, a small studio in Tbilisi. Every message reaches the people who build it. We answer in English or Georgian.",
  contacts=[("Support", "Questions about using the browser. Check the answers above first.", f"mailto:{MAIL}?subject=Light%20Browser%20support", MAIL),
            ("Security", "Vulnerabilities, reported privately. GitHub’s private report is preferred.", ADV, "Report privately"),
            ("Press", "Interviews, reviews and logos. The press kit has screenshots and facts.", f"mailto:{MAIL}?subject=Light%20Browser%20press", MAIL),
            ("Everything else", "Partnerships, feedback or just hello.", f"mailto:{MAIL}?subject=Light%20Browser", MAIL)],
  press_kit="Press kit",
),
"ka": dict(
  title="დახმარება და ხშირი კითხვები — Light Browser",
  desc="პასუხები Light Browser-ზე: პირველი ნაბიჯები, რეკლამის ბლოკერი, კონფიდენციალურობა, სინქრონიზაცია და პაროლები, AI აგენტები, Linux და პრობლემების მოგვარება. ასევე კლავიატურის მალსახმობები, ხარვეზის შეტყობინება და კონტაქტი.",
  kicker="დახმარება", h1="დახმარება და ხშირი კითხვები",
  lead="მოკლე პასუხები ხშირ კითხვებზე, კლავიატურის მალსახმობები და ის, თუ როგორ დაგვიკავშირდეთ, როცა რამე ისე არ მუშაობს.",
  toc_extra=[("shortcuts", "მალსახმობები"), ("bug", "ხარვეზის შეტყობინება"), ("contact", "კონტაქტი")],
  faq_k="კითხვები", faq_h="ხშირად დასმული კითხვები",
  sc_k="კლავიატურა", sc_h="კლავიატურის მალსახმობები", sc_cols=("კლავიშები", "მოქმედება"),
  sc_cap="ეს Windows-ის მალსახმობებია. Linux-ის ვერსიაში მათი უმეტესობა მუშაობს.",
  bug_k="ხარვეზები", bug_h="შეგვატყობინეთ ხარვეზის შესახებ",
  bug_p="ხარვეზები და ახალი ფუნქციების თხოვნები GitHub-ის issue-ებში იწერება. ამისთვის GitHub-ის უფასო ანგარიში დაგჭირდებათ. თითო issue-ში თითო პრობლემა გვეხმარება, რომ უფრო სწრაფად გამოვასწოროთ.",
  bug_btn="issue-ს გახსნა GitHub-ზე", bug_mail="GitHub-ის ანგარიში არ გაქვთ? მოგვწერეთ ელფოსტით.",
  bug_list_h="გთხოვთ, მიუთითოთ",
  bug_list=["Light Browser-ის ვერსია (<b>⋮ → About</b>)",
            "Windows-ის ვერსია, ან Linux-ის დისტრიბუტივი და მისი ვერსია",
            "რომელი ფაილი დააყენეთ: ინსტალერი, პორტატული .exe, .deb თუ არქივი",
            "გვერდის მისამართი, თუ პრობლემა კონკრეტულ საიტზე ჩნდება",
            "როგორ გავიმეოროთ პრობლემა, რას ელოდით და რა მოხდა სინამდვილეში",
            "მეორდება თუ არა, როცა ამ საიტზე რეკლამის ბლოკერი გამორთულია",
            "სკრინშოტი ან შეცდომები DevTools-ის კონსოლიდან (<kbd>F12</kbd>) — პერსონალური მონაცემების გარეშე"],
  bug_sec='უსაფრთხოების პრობლემა იპოვეთ? საჯარო issue-ს ნუ გახსნით — შეგვატყობინეთ კონფიდენციალურად, როგორც <a href="{h}security/">უსაფრთხოების</a> გვერდზეა აღწერილი.',
  ct_k="კონტაქტი", ct_h="დაგვიკავშირდით",
  ct_p="Light Browser-ს ქმნის 404 Friends — პატარა სტუდია თბილისში. ყოველი წერილი პირდაპირ იმ ადამიანებთან მოდის, ვინც ბრაუზერს აკეთებს. გიპასუხებთ ქართულად ან ინგლისურად.",
  contacts=[("მხარდაჭერა", "კითხვები ბრაუზერის გამოყენებაზე. ჯერ ზემოთ მოცემულ პასუხებს გადახედეთ.", f"mailto:{MAIL}?subject=Light%20Browser%20support", MAIL),
            ("უსაფრთხოება", "მოწყვლადობები, კონფიდენციალურად. სასურველია GitHub-ის დახურული შეტყობინება.", ADV, "კონფიდენციალური შეტყობინება"),
            ("მედია", "ინტერვიუები, მიმოხილვები და ლოგოები. მედიის გვერდზე სკრინშოტები და ფაქტებია.", f"mailto:{MAIL}?subject=Light%20Browser%20press", MAIL),
            ("სხვა საკითხები", "თანამშრომლობა, შენიშვნები ან უბრალოდ მისალმება.", f"mailto:{MAIL}?subject=Light%20Browser", MAIL)],
  press_kit="მედიისთვის",
),
}


def plain(html):
    t = re.sub(r"<[^>]+>", "", html)
    return t.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").strip()


def page(lang):
    s = C[lang]
    h = href("", lang)
    links = {k: v.format(h=h) for k, v in LINKS[lang].items()}
    groups = FAQ[lang]

    toc = "".join(f'<a href="#{a}">{t}</a>' for a, t, _ in groups) + "".join(f'<a href="#{a}">{t}</a>' for a, t in s["toc_extra"])
    toc = f'      <nav class="toc" aria-label="{"On this page" if lang == "en" else "ამ გვერდზე"}">{toc}</nav>'

    ld_q, blocks = [], []
    for anchor, title, qas in groups:
        items = []
        for q, a in qas:
            a = a.format(**links) if "{" in a else a
            ld_q.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}})
            items.append(f'          <div class="qa"><h3>{q}</h3><p>{a}</p></div>')
        blocks.append(f'''      <section class="hp-group" id="{anchor}">
        <h2>{title}</h2>
        <div class="qas">
{chr(10).join(items)}
        </div>
      </section>''')

    rows = "\n".join(f'            <tr><td class="hp-keys">{" <span class=\"hp-or\">/</span> ".join(keys)}</td><td>{d[1 if lang == "ka" else 0]}</td></tr>'
                     for keys, d in SHORTCUTS)
    bug_list = "".join(f"<li>{ICON['check']}<span>{x}</span></li>" for x in s["bug_list"])
    contacts = "\n".join(f'''        <div class="card hp-contact">
          <h3>{t}</h3><p>{p}</p>
          <a href="{u}"{' target="_blank" rel="noopener"' if u.startswith("http") else ""}>{l}</a>
        </div>''' for t, p, u, l in s["contacts"])

    main = page_head(s["kicker"], s["h1"], s["lead"], toc) + f'''
    <section class="block hp-faq" id="faq">
      <header class="sec-h"><p class="kicker">{s["faq_k"]}</p><h2>{s["faq_h"]}</h2></header>
{chr(10).join(blocks)}
    </section>

    <section class="block" id="shortcuts">
      <header class="sec-h"><p class="kicker">{s["sc_k"]}</p><h2>{s["sc_h"]}</h2></header>
      <div class="tbl-wrap">
        <table class="data hp-sc">
          <thead><tr><th scope="col">{s["sc_cols"][0]}</th><th scope="col">{s["sc_cols"][1]}</th></tr></thead>
          <tbody>
{rows}
          </tbody>
        </table>
      </div>
      <p class="tbl-cap">{s["sc_cap"]}</p>
    </section>

    <section class="block hp-bug" id="bug">
      <div class="hp-bug-text">
        <p class="kicker">{s["bug_k"]}</p>
        <h2>{s["bug_h"]}</h2>
        <p class="intro">{s["bug_p"]}</p>
        <div class="hero-cta hp-cta">
          <a class="btn primary" href="{ISSUES}/new" target="_blank" rel="noopener">{ICON["gh"]}<span>{s["bug_btn"]}</span></a>
        </div>
        <p class="hp-small"><a href="mailto:{MAIL}?subject=Light%20Browser%20bug">{s["bug_mail"]}</a></p>
        <p class="hp-small">{s["bug_sec"].format(h=h)}</p>
      </div>
      <div class="hp-bug-list">
        <h3>{s["bug_list_h"]}</h3>
        <ul class="facts">{bug_list}</ul>
      </div>
    </section>

    <section class="block" id="contact">
      <header class="sec-h"><p class="kicker">{s["ct_k"]}</p><h2>{s["ct_h"]}</h2><p class="intro">{s["ct_p"]}</p></header>
      <div class="hp-contacts">
{contacts}
      </div>
      <p class="tbl-cap"><a href="{href("press/", lang)}">{s["press_kit"]} {ICON["arrow"]}</a></p>
    </section>

{cta_band(lang)}'''
    ld = [{"@type": "FAQPage", "@id": "https://lightbrowser.net" + href(SLUG, lang) + "#faq", "inLanguage": lang, "mainEntity": ld_q}]
    return dict(title=s["title"], desc=s["desc"], main=main, cls="sub hp-page", ld=ld)
