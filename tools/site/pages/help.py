# /help/: Help & FAQ: grouped questions, keyboard shortcuts, bug reports, contact.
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
  ("What leaves my PC?", "Encrypted sync data while you are signed in, which includes your latest 3,000 history entries. The domains of sites you visit, for shared address-bar suggestions, unless you turn that off in Settings. The server counts those domains per day and per country and does not keep your IP address. The browser sends no telemetry or usage statistics. {priv}"),
  ("What do the privacy levels do?", "Every tab can run at one of seven levels: Normal blocks trackers, Private saves nothing, Shadow seals each site off, Mask makes you look like everyone else, Ghost gives each tab a new identity, Disposable is gone when you close it, and Ghost Internet combines all of it. Pick one on <code>lb://privacy</code> or with the shield button."),
  ("Is my browsing history synced?", "Yes, while you are signed in on Windows: the latest 3,000 pages (address, title and time), encrypted on your PC before they are sent. Private levels are not recorded at all. To stop syncing, sign out."),
  ("What is lb://insights?", "A page that shows how you use the browser: time per site, media time, visits, searches and ads blocked per day. Open it with <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>U</kbd>. The figures stay in a file on this PC and are never synced or sent. <b>Settings → Keep usage insights on this PC</b> turns them off and deletes them. Windows only."),
  ("Where do the community statistics come from?", "From shared site suggestions. Each report adds one to a site's count for that day and for the sender's country. The server looks up the country from the IP address when the report arrives and keeps only the two-letter code. Sites with fewer than 5 reports and countries with fewer than 10 are not shown."),
 ]),
 ("sync", "Sync and passwords", [
  ("How does sync work?", "Sign in under <b>⋮ → Account &amp; Sync</b>. Sync is then always on: bookmarks, passwords, autofill, settings (with your profile picture), Web Store extensions and, on Windows, your latest 3,000 history entries sync about every two minutes. Everything is encrypted on your device with AES-256-GCM, using a passphrase only you know. The server only ever stores ciphertext."),
  ("How do I stop syncing or delete my account?", f"Sign out on <code>lb://account</code> to stop syncing on that PC. Your data stays on the server until the account is deleted. For now, deletion is done by email: write to <a href=\"mailto:{MAIL}\">{MAIL}</a> from the account's address and we delete the account and everything stored with it."),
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
  ("What is missing on Linux?", "Encrypted sync and the password manager work, on the same account as Windows. Importing from other browsers, the bookmarks bar, tab groups, AI agents, usage insights, history sync and self-installing updates are Windows only for now."),
  ("How do I update on Linux?", "The browser shows a notice when a new version is out. Download the new .deb and install it with <code>sudo apt install ./lightbrowser_*_amd64.deb</code>."),
  ("Where are my settings on Linux?", "Settings, session and sync data are in <code>~/.config/lightbrowser</code>. Cache and the compiled ad filter are in <code>~/.cache/lightbrowser</code>."),
 ]),
 ("trouble", "Troubleshooting", [
  ("Windows says “Windows protected your PC”.", "That is Microsoft Defender SmartScreen. Light Browser releases are not code-signed yet, so a freshly downloaded installer can trigger it. Click <b>More info</b>, check that the app is <code>LightBrowser-Setup.exe</code>, then <b>Run anyway</b>. To be sure the file is ours, verify its checksum first. {verify}"),
  ("It says the WebView2 Runtime is not installed.", "Light Browser draws pages with Microsoft Edge WebView2. The installer adds it automatically, but the portable .exe cannot. Click <b>Yes</b> in the message to open Microsoft’s download page, install the Evergreen Runtime, then start Light Browser again. Or use the installer instead."),
  ("One site is broken.", "Work through these in order: turn the ad blocker off for the site with the <b>AD</b> button and reload; open the page in a Normal tab rather than a private level; clear that site’s data. If it still fails, report the address on GitHub."),
  ("Websites keep signing me out.", "Update to 1.30.1 or newer under <b>⋮ → About</b>. Earlier Windows versions lost some logins on every restart and after a few minutes minimized. Sign in once more after updating, and keep <b>Restore tabs on startup</b> on in Settings. Some sites, such as banks, end the login themselves after a while; no browser can change that."),
  ("YouTube says “Something went wrong”.", "Some school and work Google accounts are not allowed to use YouTube, and YouTube then shows this page for every address. From 1.30.0 on Windows, Light Browser opens YouTube without that account instead. Gmail and Drive stay signed in. Press <b>Sign in</b> on YouTube to choose another account."),
  ("PayPal, or another site, opens as a blank white page.", "Update to 1.31.1 or newer under <b>⋮ → About</b>. Earlier Windows versions blocked part of the security check that PayPal and some other sites run before the page opens. If a site still stays blank, turn the ad blocker off for that site from the <b>AD</b> menu and reload."),
  ("A bank or another site stopped working after its cookie banner was rejected.", "Update to 1.33.0 or newer under <b>⋮ → About</b>. Press <b>Undo</b> on the “Cookie banner rejected” note, or open the <b>AD</b> menu and choose <b>Site not working? Undo the rejection</b>. Light Browser stops answering banners on that site, makes it forget the earlier no and reloads it, so you can accept the banner yourself. You stay signed in. The site is listed under <code>lb://cookies</code>, where you can remove it again."),
  ("A page shows tiny in the top-left corner of the tab.", "Update to 1.33.0 or newer under <b>⋮ → About</b>. In earlier versions, a screenshot an AI agent took of its tab could leave the page drawn at a fraction of its size. Switching to the tab now puts it back to full size."),
  ("How do I reset all settings?", f"There is no reset button yet. Close Light Browser, then rename or delete <code>settings.json</code> in <code>{PROFILE}</code> (on Linux: <code>~/.config/lightbrowser/settings.json</code>). The next start opens the welcome page with default settings. To start completely fresh, rename the whole <code>Profile</code> folder instead. That also removes bookmarks, passwords and history on this PC, so sign in to sync afterwards to get them back."),
  ("Where does Light Browser keep my data?", f"On Windows, in <code>{PROFILE}</code>: cache, cookies, settings, history, saved passwords (encrypted) and update state. Paste the path into the File Explorer address bar to open it. On Linux, in <code>~/.config/lightbrowser</code> and <code>~/.cache/lightbrowser</code>."),
  ("Are there log files?", "The Windows version does not write a log file. For a bug report, the most useful details are the version from <b>⋮ → About</b>, the page address and any errors in the DevTools console (<kbd>F12</kbd>). On Linux, start <code>lightbrowser</code> from a terminal and copy what it prints."),
  ("How do I uninstall it?", f"Open Windows <b>Settings → Apps → Installed apps</b>, find Light Browser and choose <b>Uninstall</b>. Your profile stays behind; delete <code>%LOCALAPPDATA%\\LightBrowser</code> to remove it too. On Linux: <code>sudo apt remove lightbrowser</code>."),
 ]),
],
"ka": [
 ("start", "პირველი ნაბიჯები", [
  ("რა არის Light Browser?", "პატარა ბრაუზერი Windows 10-ის, Windows 11-ისა და Linux-ისთვის. გვერდებს იმ ვებ-ძრავით ხატავს, რომელიც თქვენს სისტემაში უკვე არის (Windows-ზე Microsoft Edge WebView2, Linux-ზე WebKitGTK), და ამატებს რეკლამის ბლოკერს, ტაბების დაძინებას, დაცვის დონეებს, დაშიფრულ სინქრონიზაციას და სესიებს AI აგენტებისთვის."),
  ("ეს Chromium-ია?", "Windows-ზე გვერდებს Microsoft-ის WebView2 ხატავს. ეს Chromium-ია და Windows 10-სა და 11-ში უკვე არის. დანარჩენი ყველაფერი, ტაბებიდან რეკლამის ბლოკერამდე, ჩვენი გაკეთებულია. Linux-ზე WebKitGTK გამოიყენება."),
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
  ("რა იგზავნება ჩემი კომპიუტერიდან?", "სანამ ანგარიშში შესული ხართ, დაშიფრული სინქრონიზაციის მონაცემები, მათ შორის ისტორიის ბოლო 3 000 ჩანაწერი. მისამართის ზოლის საერთო შეთავაზებებისთვის კი იმ საიტების დომენები, რომლებსაც სტუმრობთ, თუ ამას პარამეტრებში არ გამორთავთ. სერვერი ამ დომენებს დღეებისა და ქვეყნების მიხედვით ითვლის და თქვენს IP მისამართს არ ინახავს. ბრაუზერი ტელემეტრიას და გამოყენების სტატისტიკას არ აგზავნის. {priv}"),
  ("რას აკეთებს დაცვის დონეები?", "ყოველი ტაბი შვიდიდან ერთ-ერთ დონეზე შეიძლება მუშაობდეს: Normal ტრეკერებს ბლოკავს, Private არაფერს ინახავს, Shadow ყოველ საიტს ცალკე გარემოში ხსნის, Mask-ით სხვებისგან ვერ გაგარჩევენ, Ghost ყოველ ტაბს ახალ იდენტობას აძლევს, Disposable ტაბი დახურვისას უკვალოდ ქრება, Ghost Internet კი ყველაფერს ერთად აერთიანებს. დონე აირჩიეთ <code>lb://privacy</code>-ზე ან ფარის ღილაკით."),
  ("ჩემი ისტორია სინქრონდება?", "დიახ, თუ Windows-ზე ანგარიშში შესული ხართ: ბოლო 3 000 გვერდი (მისამართი, სათაური და დრო), რომლებიც გაგზავნამდე თქვენსავე კომპიუტერზე იშიფრება. პირად დონეებზე ისტორია საერთოდ არ იწერება. სინქრონიზაციის შესაწყვეტად ანგარიშიდან გამოდით."),
  ("რა არის lb://insights?", "გვერდი, რომელიც გაჩვენებთ, როგორ იყენებთ ბრაუზერს: თითო საიტზე გატარებულ დროს, მედიის დროს, ვიზიტებს, ძიებებს და დღეში დაბლოკილ რეკლამას. იხსნება კლავიშებით <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>U</kbd>. მონაცემები ამ კომპიუტერზე, ფაილში ინახება და არასოდეს სინქრონდება ან იგზავნება. <b>პარამეტრები → Keep usage insights on this PC</b> მათ თიშავს და შლის. მხოლოდ Windows-ზე."),
  ("საიდან მოდის საზოგადოების სტატისტიკა?", "საიტების საერთო შეთავაზებებიდან. ყოველი შეტყობინება საიტის მთვლელს ერთით ზრდის იმ დღისა და გამგზავნის ქვეყნისთვის. ქვეყანას სერვერი შეტყობინების მიღებისას IP მისამართით ადგენს და მხოლოდ ორასოიან კოდს ინახავს. საიტები 5 შეტყობინებაზე ნაკლებით და ქვეყნები 10-ზე ნაკლებით არ ჩანს."),
 ]),
 ("sync", "სინქრონიზაცია და პაროლები", [
  ("როგორ მუშაობს სინქრონიზაცია?", "შედით ანგარიშში: <b>⋮ → Account &amp; Sync</b>. ამის შემდეგ სინქრონიზაცია ყოველთვის ჩართულია: სანიშნეები, პაროლები, ავტოშევსება, პარამეტრები (პროფილის სურათით), Web Store-ის გაფართოებები და, Windows-ზე, ისტორიის ბოლო 3 000 ჩანაწერი დაახლოებით ყოველ ორ წუთში სინქრონდება. ყველაფერი თქვენსავე მოწყობილობაზე იშიფრება AES-256-GCM-ით, ფრაზით, რომელიც მხოლოდ თქვენ იცით. სერვერზე მხოლოდ დაშიფრული მონაცემები ინახება."),
  ("როგორ შევწყვიტო სინქრონიზაცია ან წავშალო ანგარიში?", f"სინქრონიზაციის შესაწყვეტად ამ კომპიუტერზე გამოდით ანგარიშიდან <code>lb://account</code>-ზე. მონაცემები სერვერზე ანგარიშის წაშლამდე რჩება. ჯერჯერობით ანგარიში ელფოსტით იშლება: მოგვწერეთ <a href=\"mailto:{MAIL}\">{MAIL}</a> ანგარიშის მისამართიდან და ანგარიშს მასთან შენახულ ყველაფერთან ერთად წავშლით."),
  ("სინქრონიზაციის ფრაზა დამავიწყდა.", "მის აღდგენას ან შეცვლას ვერ შევძლებთ, რადგან ფრაზა თქვენს მოწყობილობას არასოდეს ტოვებს. სწორედ ამიტომ ვერავინ, მათ შორის ვერც ჩვენ, ვერ წაიკითხავს თქვენს სინქრონიზებულ მონაცემებს. ის, რაც უკვე თქვენს კომპიუტერებზეა, ადგილზე რჩება."),
  ("სად ინახება ჩემი პაროლები?", "Windows-ზე პროფილის საქაღალდეში, Windows DPAPI-ით დაშიფრული. Linux-ზე გასაღებით დალუქული, რომელიც თქვენს keyring-შია (GNOME Keyring ან KWallet). პაროლების მენეჯერი იხსნება კლავიშებით <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>."),
  ("სინქრონიზაცია Windows-სა და Linux-ს შორის მუშაობს?", "დიახ. ორივე ერთსა და იმავე ანგარიშს და ერთსა და იმავე დაშიფვრას იყენებს, ასე რომ, სანიშნეები, პაროლები და ავტოშევსება ერთიდან მეორეზე გადადის."),
 ]),
 ("ai", "AI აგენტები", [
  ("რა არის აგენტის სესია?", "<code>lb://ai</code>-ზე აგენტისთვის, მაგალითად Claude-ისთვის, სესიას ხსნით. მას საკუთარი ლოკალური პორტი, გასაღები და ტაბები აქვს, იმ ტაბს კი, რომელშიც თქვენ ხართ, არასოდეს დაიკავებს. რამდენიმე აგენტს ერთდროულად შეუძლია მუშაობა. AI ფუნქციები ჯერჯერობით მხოლოდ Windows-ზეა. {ai}"),
  ("Claude Code-თან მუშაობს?", "დიახ, ისევე როგორც Claude Desktop-თან და ნებისმიერ სხვა MCP კლიენტთან. Light Browser-ში MCP სერვერი ჩაშენებულია: <code>lb://ai</code>-ზე MCP ღილაკი მზა <code>claude mcp add</code> ბრძანებას აკოპირებს, შემდეგ კი Claude ამ სესიის ტაბებში მუშაობს."),
  ("შემიძლია აგენტის შეზღუდვა?", "დიახ, თითოეულ სესიაზე ცალკე. დაუშვით მხოლოდ გარკვეული საიტები, ჩართეთ მხოლოდ წაკითხვის რეჟიმი, ან მოითხოვეთ, რომ ყველაფერზე, რაც გადახდას, გაგზავნას ან წაშლას ჰგავს, ჯერ თქვენ გკითხოთ."),
  ("შეუძლია საიტს აგენტის კავშირს მიწვდეს?", "არა. ყოველი სესია მხოლოდ 127.0.0.1-ზე უსმენს, საკუთარ გასაღებს ითხოვს და უარყოფს ყველა მოთხოვნას Origin სათაურით, რომელსაც ბრაუზერი ვებგვერდებიდან ყოველთვის აგზავნის. {sec}"),
 ]),
 ("linux", "Linux", [
  ("რომელი დისტრიბუტივებია მხარდაჭერილი?", "64-ბიტიანი (amd64) სისტემები GTK 4.10+-ით, libadwaita 1.4+-ით და WebKitGTK 6.0-ით, მაგალითად, Ubuntu 24.04 და უფრო ახალი, Debian 13 და უფრო ახალი. .deb ამ ბიბლიოთეკებს თავად დააყენებს, არქივის შემთხვევაში კი ისინი სისტემაში უკვე უნდა იყოს. {dl}"),
  ("რა აკლია Linux-ის ვერსიას?", "დაშიფრული სინქრონიზაცია და პაროლების მენეჯერი მუშაობს, იმავე ანგარიშით, რაც Windows-ზე. სხვა ბრაუზერებიდან იმპორტი, სანიშნეების ზოლი, ტაბების ჯგუფები, AI აგენტები, გამოყენების სტატისტიკა, ისტორიის სინქრონიზაცია და განახლებების ავტომატური დაყენება ჯერჯერობით მხოლოდ Windows-ზეა."),
  ("როგორ განვაახლო Linux-ზე?", "ახალი ვერსიის გამოსვლისას ბრაუზერი შეგატყობინებთ. ჩამოტვირთეთ ახალი .deb და დააყენეთ ბრძანებით <code>sudo apt install ./lightbrowser_*_amd64.deb</code>."),
  ("სად ინახება პარამეტრები Linux-ზე?", "პარამეტრები, სესია და სინქრონიზაციის მონაცემები ინახება <code>~/.config/lightbrowser</code>-ში, ქეში და რეკლამის კომპილირებული ფილტრი კი <code>~/.cache/lightbrowser</code>-ში."),
 ]),
 ("trouble", "პრობლემების მოგვარება", [
  ("Windows წერს „Windows protected your PC“.", "ეს Microsoft Defender SmartScreen-ია. Light Browser-ის ვერსიებს ჯერ ციფრული ხელმოწერა არ აქვს, ამიტომ ახლად ჩამოტვირთულ ინსტალერზე ეს ფანჯარა შეიძლება გამოჩნდეს. დააჭირეთ <b>More info</b>-ს, დარწმუნდით, რომ ფაილი <code>LightBrowser-Setup.exe</code>-ია, და აირჩიეთ <b>Run anyway</b>. თუ გსურთ დარწმუნდეთ, რომ ფაილი ჩვენია, ჯერ საკონტროლო ჯამი შეამოწმეთ. {verify}"),
  ("წერს, რომ WebView2 Runtime არ არის დაყენებული.", "Light Browser გვერდებს Microsoft Edge WebView2-ით ხატავს. ინსტალერი მას ავტომატურად აყენებს, პორტატული .exe კი ამას ვერ აკეთებს. შეტყობინებაში დააჭირეთ <b>Yes</b>-ს, გაიხსნება Microsoft-ის გვერდი; დააყენეთ Evergreen Runtime და Light Browser თავიდან გაუშვით. ან უბრალოდ ინსტალერი გამოიყენეთ."),
  ("ერთი საიტი არ მუშაობს.", "სცადეთ ამ თანმიმდევრობით: <b>AD</b> ღილაკით გამორთეთ ბლოკერი ამ საიტისთვის და განაახლეთ გვერდი; გახსენით გვერდი ჩვეულებრივ (Normal) ტაბში და არა პირად დონეზე; წაშალეთ ამ საიტის მონაცემები. თუ მაინც არ მუშაობს, გამოგვიგზავნეთ მისამართი GitHub-ზე."),
  ("საიტები ანგარიშიდან მაგდებს.", "განაახლეთ ბრაუზერი 1.30.1 ან უფრო ახალ ვერსიამდე: <b>⋮ → About</b>. Windows-ის ძველი ვერსიები ზოგიერთ სესიას კარგავდა ყოველი გადატვირთვისას და რამდენიმე წუთით ჩაკეცვის შემდეგ. განახლების შემდეგ საიტზე ერთხელ კიდევ შედით და პარამეტრებში ჩართული დატოვეთ <b>Restore tabs on startup</b>. ზოგი საიტი, მაგალითად ბანკი, სესიას თავად ასრულებს გარკვეული დროის შემდეგ; ამას ვერც ერთი ბრაუზერი შეცვლის."),
  ("YouTube წერს, რომ რაღაც შეცდომა მოხდა.", "სკოლისა და სამსახურის ზოგიერთ Google ანგარიშს YouTube-ით სარგებლობა არ შეუძლია და YouTube მაშინ ყველა მისამართზე ამ გვერდს აჩვენებს. Windows-ზე 1.30.0 ვერსიიდან Light Browser YouTube-ს ამ ანგარიშის გარეშე ხსნის. Gmail-სა და Drive-ში შესული რჩებით. სხვა ანგარიშის ასარჩევად YouTube-ზე დააჭირეთ შესვლის ღილაკს."),
  ("PayPal ან სხვა საიტი ცარიელ თეთრ გვერდად იხსნება.", "განაახლეთ ბრაუზერი 1.31.1 ან უფრო ახალ ვერსიამდე: <b>⋮ → About</b>. Windows-ის ძველი ვერსიები ბლოკავდა უსაფრთხოების შემოწმების ნაწილს, რომელსაც PayPal და ზოგი სხვა საიტი გვერდის გახსნამდე უშვებს. თუ საიტი მაინც ცარიელია, <b>AD</b> მენიუდან ამ საიტზე რეკლამის ბლოკერი გამორთეთ და გვერდი განაახლეთ."),
  ("ბანკის ან სხვა საიტმა cookie ბანერზე უარის შემდეგ მუშაობა შეწყვიტა.", "განაახლეთ ბრაუზერი 1.33.0 ან უფრო ახალ ვერსიამდე: <b>⋮ → About</b>. დააჭირეთ <b>Undo</b>-ს შეტყობინებაზე „Cookie banner rejected“, ან გახსენით <b>AD</b> მენიუ და აირჩიეთ <b>Site not working? Undo the rejection</b>. Light Browser ამ საიტზე ბანერებს აღარ უპასუხებს, საიტს წინა უარს დაავიწყებს და გვერდს თავიდან ჩატვირთავს, ასე რომ ბანერს თავად დაეთანხმებით. ანგარიშიდან არ გამოხვალთ. საიტი ჩანს <code>lb://cookies</code>-ში, საიდანაც შეგიძლიათ ისევ წაშალოთ."),
  ("გვერდი ტაბის ზედა მარცხენა კუთხეში პატარად ჩანს.", "განაახლეთ ბრაუზერი 1.33.0 ან უფრო ახალ ვერსიამდე: <b>⋮ → About</b>. ძველ ვერსიებში AI აგენტის მიერ გადაღებულ სკრინშოტს შეეძლო გვერდი დაპატარავებული დაეტოვებინა. ახლა ტაბზე გადასვლისას გვერდი სრულ ზომას უბრუნდება."),
  ("როგორ დავაბრუნო ყველა პარამეტრი საწყის მდგომარეობაში?", f"ამისთვის ცალკე ღილაკი ჯერ არ არის. დახურეთ Light Browser, შემდეგ გადაარქვით სახელი ან წაშალეთ <code>settings.json</code> საქაღალდეში <code>{PROFILE}</code> (Linux-ზე: <code>~/.config/lightbrowser/settings.json</code>). შემდეგი გაშვებისას მისასალმებელი გვერდი ნაგულისხმევი პარამეტრებით გაიხსნება. სრულიად სუფთა დასაწყისისთვის მთელ <code>Profile</code> საქაღალდეს გადაარქვით სახელი. ამით ამ კომპიუტერიდან სანიშნეები, პაროლები და ისტორიაც გაქრება, ამიტომ შემდეგ ანგარიშში შედით და სინქრონიზაცია მათ დაგიბრუნებთ."),
  ("სად ინახავს Light Browser ჩემს მონაცემებს?", f"Windows-ზე <code>{PROFILE}</code>-ში: ქეში, cookie-ები, პარამეტრები, ისტორია, შენახული პაროლები (დაშიფრული) და განახლების მდგომარეობა. გასახსნელად ეს მისამართი ჩასვით File Explorer-ის მისამართის ზოლში. Linux-ზე <code>~/.config/lightbrowser</code>-სა და <code>~/.cache/lightbrowser</code>-ში."),
  ("არსებობს ლოგ-ფაილები?", "Windows-ის ვერსია ლოგ-ფაილს არ წერს. ხარვეზის შეტყობინებისთვის ყველაზე სასარგებლოა ვერსია (<b>⋮ → About</b>), გვერდის მისამართი და შეცდომები DevTools-ის კონსოლში (<kbd>F12</kbd>). Linux-ზე გაუშვით <code>lightbrowser</code> ტერმინალიდან და დააკოპირეთ, რასაც დაბეჭდავს."),
  ("როგორ წავშალო?", f"გახსენით Windows-ის <b>Settings → Apps → Installed apps</b>, იპოვეთ Light Browser და აირჩიეთ <b>Uninstall</b>. პროფილი ადგილზე რჩება; მის მოსაშორებლად წაშალეთ <code>%LOCALAPPDATA%\\LightBrowser</code>. Linux-ზე: <code>sudo apt remove lightbrowser</code>."),
 ]),
],
"ru": [
 ("start", "Начало работы", [
  ("Что такое Light Browser?", "Небольшой браузер для Windows 10, Windows 11 и Linux. Он показывает страницы через веб-движок, который уже есть в системе (Microsoft Edge WebView2 в Windows, WebKitGTK в Linux), и добавляет блокировщик рекламы, усыпление вкладок, уровни приватности, зашифрованную синхронизацию и сессии для ИИ-агентов."),
  ("Это Chromium?", "В Windows страницы отрисовывает WebView2 от Microsoft. Это Chromium, и он уже входит в Windows 10 и 11. Всё остальное, от вкладок до блокировщика рекламы, сделали мы. В Linux используется WebKitGTK."),
  ("Он правда бесплатный?", "Да. Платной версии нет, и собственной рекламы браузер не показывает."),
  ("Как перейти с Chrome или Edge?", "При первом запуске приветственная страница предложит импорт. Позже откройте <b>⋮ → Account &amp; Sync</b>, нажмите <b>Detect browsers</b>, выберите профили и данные, затем <b>Import</b>. Закладки, история и сохранённые пароли переносятся из Chrome, Edge, Brave, Opera, Vivaldi и Firefox. Пароли Chrome и Edge под защитой app-bound encryption, а также пароли Firefox не переносятся. Импорт пока работает только в Windows."),
  ("Как сделать его браузером по умолчанию?", "Нажмите кнопку на приветственной странице или откройте в Windows <b>Settings → Apps → Default apps</b> и выберите Light Browser."),
 ]),
 ("ads", "Блокировщик рекламы", [
  ("Сайт выглядит сломанным или не загружается. Что попробовать?", "Нажмите кнопку <b>AD</b> на панели инструментов, отключите блокировщик для этого сайта и перезагрузите страницу. Выбор запомнится только для этого сайта. Если страница всё равно не работает, загляните в раздел <a href=\"#trouble\">Решение проблем</a> и пришлите нам адрес."),
  ("Почему я всё ещё вижу рекламу?", "Списки фильтров обновляются сами: каждые 6 часов в Windows и раз в день в Linux. Чтобы обновить их сразу, выберите <b>⋮ → Update ad filters now</b>. Если реклама осталась, пришлите адрес страницы на GitHub."),
  ("Блокирует ли он рекламу на YouTube?", "Да. Рекламные вставки удаляются из данных плеера до того, как он их загрузит, поэтому пропускать нечего. Когда YouTube что-то меняет, обновление фильтров обычно решает проблему за несколько часов, без новой версии браузера."),
  ("Можно использовать свой блокировщик или расширения?", "Да. В Windows расширения Chrome ставятся из Chrome Web Store, а расширение AdGuard уже входит в комплект и включается по желанию."),
 ]),
 ("privacy", "Приватность", [
  ("Что уходит с моего компьютера?", "Зашифрованные данные синхронизации, пока вы в учётной записи, включая последние 3 000 записей истории. Домены посещённых сайтов для общих подсказок в адресной строке, если вы не отключили это в настройках. Сервер считает эти домены по дням и по странам и не хранит ваш IP-адрес. Телеметрию и статистику использования браузер не отправляет. {priv}"),
  ("Что делают уровни приватности?", "Каждая вкладка может работать на одном из семи уровней: Normal блокирует трекеры, Private ничего не сохраняет, Shadow изолирует каждый сайт, Mask делает вас похожим на всех остальных, Ghost даёт каждой вкладке новую личность, Disposable исчезает при закрытии, а Ghost Internet объединяет всё сразу. Уровень выбирается на <code>lb://privacy</code> или кнопкой со щитом."),
  ("Синхронизируется ли история?", "Да, если вы вошли в учётную запись в Windows: последние 3 000 страниц (адрес, заголовок и время), зашифрованные на вашем компьютере перед отправкой. На приватных уровнях история вообще не записывается. Чтобы остановить синхронизацию, выйдите из учётной записи."),
  ("Что такое lb://insights?", "Страница, которая показывает, как вы пользуетесь браузером: время на каждом сайте, время медиа, посещения, поисковые запросы и заблокированную рекламу по дням. Открывается сочетанием <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>U</kbd>. Данные хранятся в файле на этом компьютере и никогда не синхронизируются и не отправляются. <b>Настройки → Keep usage insights on this PC</b> выключает их и удаляет. Только в Windows."),
  ("Откуда берётся статистика сообщества?", "Из общих подсказок сайтов. Каждый отчёт прибавляет единицу к счётчику сайта за этот день и к счётчику страны отправителя. Страну сервер определяет по IP-адресу в момент получения отчёта и сохраняет только двухбуквенный код. Сайты, у которых меньше 5 отчётов, и страны, у которых меньше 10, не показываются."),
 ]),
 ("sync", "Синхронизация и пароли", [
  ("Как работает синхронизация?", "Войдите в <b>⋮ → Account &amp; Sync</b>. После этого синхронизация включена всегда: закладки, пароли, автозаполнение, настройки (с фото профиля), расширения из Web Store и, в Windows, последние 3 000 записей истории синхронизируются примерно каждые две минуты. Всё шифруется на вашем устройстве с помощью AES-256-GCM парольной фразой, которую знаете только вы. На сервере хранится только шифротекст."),
  ("Как остановить синхронизацию или удалить аккаунт?", f"Чтобы остановить синхронизацию на этом компьютере, выйдите из учётной записи на <code>lb://account</code>. Данные остаются на сервере, пока аккаунт не удалён. Пока удаление делается по почте: напишите на <a href=\"mailto:{MAIL}\">{MAIL}</a> с адреса аккаунта, и мы удалим аккаунт и всё, что в нём хранится."),
  ("Я забыл парольную фразу синхронизации.", "Мы не можем её восстановить или сбросить, потому что она никогда не покидает ваше устройство. Именно поэтому никто, включая нас, не может прочитать ваши синхронизированные данные. То, что уже есть на ваших компьютерах, остаётся на месте."),
  ("Где хранятся мои пароли?", "В Windows в папке профиля, зашифрованные с помощью Windows DPAPI. В Linux они защищены ключом из вашего хранилища ключей (GNOME Keyring или KWallet). Менеджер паролей открывается сочетанием <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>."),
  ("Работает ли синхронизация между Windows и Linux?", "Да. Обе версии используют одну учётную запись и одно шифрование, поэтому закладки, пароли и автозаполнение переходят между ними."),
 ]),
 ("ai", "ИИ-агенты", [
  ("Что такое сессия агента?", "На <code>lb://ai</code> вы запускаете сессию для агента, например Claude. У неё свой локальный порт, ключ и вкладки, и она никогда не занимает вкладку, в которой работаете вы. Несколько агентов могут работать одновременно. ИИ-функции пока есть только в Windows. {ai}"),
  ("Работает ли он с Claude Code?", "Да, а также с Claude Desktop и любым другим MCP-клиентом. В Light Browser встроен MCP-сервер. Кнопка MCP на <code>lb://ai</code> копирует готовую команду <code>claude mcp add</code>, и Claude работает во вкладках этой сессии."),
  ("Можно ли ограничить агента?", "Да, для каждой сессии отдельно. Разрешите только определённые сайты, включите режим только для чтения или попросите агента спрашивать вас перед всем, что похоже на оплату, отправку или удаление."),
  ("Может ли сайт добраться до подключения агента?", "Нет. Каждая сессия слушает только 127.0.0.1, требует собственный ключ и отклоняет любой запрос с заголовком Origin, который браузеры всегда отправляют со страниц. {sec}"),
 ]),
 ("linux", "Linux", [
  ("Какие дистрибутивы поддерживаются?", "64-битные (amd64) системы с GTK 4.10+, libadwaita 1.4+ и WebKitGTK 6.0, например Ubuntu 24.04 и новее, Debian 13 и новее. Пакет .deb ставит эти библиотеки сам, для архива они должны уже быть в системе. {dl}"),
  ("Чего нет в версии для Linux?", "Зашифрованная синхронизация и менеджер паролей работают с той же учётной записью, что и в Windows. Импорт из других браузеров, панель закладок, группы вкладок, ИИ-агенты, статистика использования, синхронизация истории и автоматическая установка обновлений пока есть только в Windows."),
  ("Как обновиться в Linux?", "Когда выходит новая версия, браузер показывает уведомление. Скачайте новый .deb и установите его командой <code>sudo apt install ./lightbrowser_*_amd64.deb</code>."),
  ("Где настройки в Linux?", "Настройки, сессия и данные синхронизации лежат в <code>~/.config/lightbrowser</code>, кеш и скомпилированный фильтр рекламы в <code>~/.cache/lightbrowser</code>."),
 ]),
 ("trouble", "Решение проблем", [
  ("Windows пишет «Windows protected your PC».", "Это Microsoft Defender SmartScreen. Выпуски Light Browser пока не подписаны цифровой подписью, поэтому только что скачанный установщик может вызвать это окно. Нажмите <b>More info</b>, убедитесь, что файл называется <code>LightBrowser-Setup.exe</code>, и выберите <b>Run anyway</b>. Чтобы убедиться, что файл наш, сначала сверьте контрольную сумму. {verify}"),
  ("Пишет, что WebView2 Runtime не установлен.", "Light Browser показывает страницы через Microsoft Edge WebView2. Установщик добавляет его автоматически, а портативный .exe этого не умеет. Нажмите <b>Yes</b> в сообщении, чтобы открыть страницу загрузки Microsoft, установите Evergreen Runtime и снова запустите Light Browser. Или воспользуйтесь установщиком."),
  ("Не работает один сайт.", "Попробуйте по порядку: отключите блокировщик для сайта кнопкой <b>AD</b> и перезагрузите страницу; откройте страницу в обычной вкладке (Normal), а не на приватном уровне; очистите данные этого сайта. Если не помогло, пришлите адрес на GitHub."),
  ("Сайты просят войти заново.", "Обновитесь до версии 1.30.1 или новее: <b>⋮ → About</b>. Прежние версии для Windows теряли часть входов при каждом перезапуске и после нескольких минут в свёрнутом виде. После обновления войдите ещё раз и оставьте в настройках включённым <b>Restore tabs on startup</b>. Некоторые сайты, например банки, сами завершают сеанс через какое-то время; ни один браузер этого не изменит."),
  ("YouTube пишет, что произошла ошибка.", "Некоторым учебным и рабочим аккаунтам Google доступ к YouTube закрыт, и тогда YouTube показывает эту страницу по любому адресу. Начиная с версии 1.30.0 для Windows Light Browser открывает YouTube без этого аккаунта. В Gmail и Drive вы остаётесь в своём аккаунте. Чтобы выбрать другой аккаунт, нажмите на YouTube кнопку входа."),
  ("PayPal или другой сайт открывается пустой белой страницей.", "Обновитесь до версии 1.31.1 или новее: <b>⋮ → About</b>. Прежние версии для Windows блокировали часть проверки безопасности, которую PayPal и некоторые другие сайты запускают до открытия страницы. Если сайт всё равно пустой, отключите для него блокировщик рекламы в меню <b>AD</b> и обновите страницу."),
  ("Банк или другой сайт перестал работать после отказа от cookie-баннера.", "Обновитесь до версии 1.33.0 или новее: <b>⋮ → About</b>. Нажмите <b>Undo</b> в уведомлении «Cookie banner rejected» или откройте меню <b>AD</b> и выберите <b>Site not working? Undo the rejection</b>. Light Browser перестанет отвечать на баннеры этого сайта, сайт забудет прежний отказ и перезагрузится, и вы сможете принять баннер сами. Вход в аккаунт сохраняется. Сайт появится в <code>lb://cookies</code>, где его можно снова убрать."),
  ("Страница видна крошечной в левом верхнем углу вкладки.", "Обновитесь до версии 1.33.0 или новее: <b>⋮ → About</b>. В прежних версиях снимок экрана, который делал ИИ-агент, мог оставить страницу уменьшенной. Теперь при переходе на вкладку страница возвращается к полному размеру."),
  ("Как сбросить все настройки?", f"Кнопки сброса пока нет. Закройте Light Browser, затем переименуйте или удалите <code>settings.json</code> в <code>{PROFILE}</code> (в Linux: <code>~/.config/lightbrowser/settings.json</code>). При следующем запуске откроется приветственная страница с настройками по умолчанию. Чтобы начать с чистого листа, переименуйте всю папку <code>Profile</code>. При этом с этого компьютера пропадут и закладки, пароли и история, поэтому потом войдите в синхронизацию, чтобы вернуть их."),
  ("Где Light Browser хранит мои данные?", f"В Windows в <code>{PROFILE}</code>: кеш, cookie, настройки, история, сохранённые пароли (в зашифрованном виде) и состояние обновлений. Чтобы открыть папку, вставьте путь в адресную строку Проводника. В Linux в <code>~/.config/lightbrowser</code> и <code>~/.cache/lightbrowser</code>."),
  ("Есть ли файлы журнала?", "Версия для Windows не пишет журнал. Для отчёта об ошибке полезнее всего версия из <b>⋮ → About</b>, адрес страницы и ошибки в консоли DevTools (<kbd>F12</kbd>). В Linux запустите <code>lightbrowser</code> из терминала и скопируйте то, что он выводит."),
  ("Как удалить браузер?", f"Откройте в Windows <b>Settings → Apps → Installed apps</b>, найдите Light Browser и выберите <b>Uninstall</b>. Профиль останется; чтобы удалить и его, удалите папку <code>%LOCALAPPDATA%\\LightBrowser</code>. В Linux: <code>sudo apt remove lightbrowser</code>."),
 ]),
],
}

LINKS = {
"en": dict(dl='<a href="{h}download/#requirements">System requirements</a>.', sec='<a href="{h}security/">How it is protected</a>.',
           priv='<a href="{h}privacy/">More on privacy</a>.', ai='<a href="{h}ai/">More on AI agents</a>.', verify='<a href="{h}download/#verify">How to verify</a>.'),
"ka": dict(dl='<a href="{h}download/#requirements">სისტემური მოთხოვნები</a>.', sec='<a href="{h}security/">როგორ არის დაცული</a>.',
           priv='<a href="{h}privacy/">დაწვრილებით კონფიდენციალურობაზე</a>.', ai='<a href="{h}ai/">დაწვრილებით AI აგენტებზე</a>.', verify='<a href="{h}download/#verify">როგორ შევამოწმო</a>.'),
"ru": dict(dl='<a href="{h}download/#requirements">Системные требования</a>.', sec='<a href="{h}security/">Как это защищено</a>.',
           priv='<a href="{h}privacy/">Подробнее о приватности</a>.', ai='<a href="{h}ai/">Подробнее об ИИ-агентах</a>.', verify='<a href="{h}download/#verify">Как проверить</a>.'),
}

K = lambda *keys: " + ".join(f"<kbd>{k}</kbd>" for k in keys)
SHORTCUTS = [
  ((K("Ctrl", "T"), K("Ctrl", "W")), ("New tab / close tab", "ახალი ტაბი / ტაბის დახურვა", "Новая вкладка / закрыть вкладку")),
  ((K("Ctrl", "Shift", "T"),), ("Reopen the last closed tab", "ბოლოს დახურული ტაბის აღდგენა", "Вернуть последнюю закрытую вкладку")),
  ((K("Ctrl", "Tab"), K("Ctrl", "1") + "…" + K("9")), ("Switch tabs", "ტაბებს შორის გადართვა", "Переключение вкладок")),
  ((K("Ctrl", "L"), K("Alt", "D"), K("F6")), ("Go to the address bar", "მისამართის ზოლზე გადასვლა", "Перейти в адресную строку")),
  ((K("Alt", "←"), K("Alt", "→")), ("Back / forward", "უკან / წინ", "Назад / вперёд")),
  ((K("F5"), K("Ctrl", "R"), K("Esc")), ("Reload / stop", "განახლება / შეჩერება", "Обновить / остановить")),
  ((K("Ctrl", "F"), K("F3"), K("Shift", "F3")), ("Find in page, next / previous match", "გვერდზე ძებნა, შემდეგი / წინა დამთხვევა", "Поиск на странице, следующее / предыдущее совпадение")),
  ((K("Ctrl", "D"),), ("Bookmark this page", "გვერდის სანიშნეებში დამატება", "Добавить страницу в закладки")),
  ((K("Ctrl", "H"),), ("History", "ისტორია", "История")),
  ((K("Ctrl", "J"),), ("Downloads", "ჩამოტვირთვები", "Загрузки")),
  ((K("Ctrl", "Shift", "P"),), ("Password manager", "პაროლების მენეჯერი", "Менеджер паролей")),
  ((K("Ctrl", "Shift", "M"),), ("Resource monitor", "რესურსების მონიტორი", "Монитор ресурсов")),
  ((K("Ctrl", ","),), ("Settings", "პარამეტრები", "Настройки")),
  ((K("Ctrl", "+"), K("Ctrl", "−"), K("Ctrl", "0")), ("Zoom in / out / reset", "გადიდება / დაპატარავება / საწყისი ზომა", "Увеличить / уменьшить / исходный масштаб")),
  ((K("Ctrl", "P"),), ("Print", "ბეჭდვა", "Печать")),
  ((K("F11"),), ("Full screen", "სრული ეკრანი", "Полноэкранный режим")),
  ((K("F12"),), ("Developer tools", "დეველოპერის ხელსაწყოები", "Инструменты разработчика")),
  ((K("Ctrl", "Shift", "Del"),), ("Clear the cache", "ქეშის გასუფთავება", "Очистить кеш")),
]

C = {
"en": dict(
  title="Help & FAQ: ad blocker, sync, shortcuts | Light Browser",
  desc="Light Browser help: setup, the ad blocker, privacy, sync and passwords, AI agents, Linux, troubleshooting, keyboard shortcuts and how to report a bug.",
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
  title="დახმარება და ხშირი კითხვები | Light Browser",
  desc="Light Browser-ის დახმარება: დაყენება, რეკლამის ბლოკერი, კონფიდენციალურობა, სინქრონიზაცია, AI აგენტები, Linux, მალსახმობები და ხარვეზის შეტყობინება.",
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
            "სკრინშოტი ან შეცდომები DevTools-ის კონსოლიდან (<kbd>F12</kbd>), პერსონალური მონაცემების გარეშე"],
  bug_sec='უსაფრთხოების პრობლემა იპოვეთ? საჯარო issue-ს ნუ გახსნით. შეგვატყობინეთ კონფიდენციალურად, როგორც <a href="{h}security/">უსაფრთხოების</a> გვერდზეა აღწერილი.',
  ct_k="კონტაქტი", ct_h="დაგვიკავშირდით",
  ct_p="Light Browser-ს ქმნის 404 Friends, პატარა სტუდია თბილისში. ყოველი წერილი პირდაპირ იმ ადამიანებთან მოდის, ვინც ბრაუზერს აკეთებს. გიპასუხებთ ქართულად ან ინგლისურად.",
  contacts=[("მხარდაჭერა", "კითხვები ბრაუზერის გამოყენებაზე. ჯერ ზემოთ მოცემულ პასუხებს გადახედეთ.", f"mailto:{MAIL}?subject=Light%20Browser%20support", MAIL),
            ("უსაფრთხოება", "მოწყვლადობები, კონფიდენციალურად. სასურველია GitHub-ის დახურული შეტყობინება.", ADV, "კონფიდენციალური შეტყობინება"),
            ("მედია", "ინტერვიუები, მიმოხილვები და ლოგოები. მედიის გვერდზე სკრინშოტები და ფაქტებია.", f"mailto:{MAIL}?subject=Light%20Browser%20press", MAIL),
            ("სხვა საკითხები", "თანამშრომლობა, შენიშვნები ან უბრალოდ მისალმება.", f"mailto:{MAIL}?subject=Light%20Browser", MAIL)],
  press_kit="მედიისთვის",
),
"ru": dict(
  title="Помощь и FAQ по Light Browser | Ответы и горячие клавиши",
  desc="Ответы о Light Browser: установка, блокировщик рекламы, приватность, синхронизация и пароли, ИИ-агенты, Linux, решение проблем и горячие клавиши.",
  kicker="Помощь", h1="Помощь и FAQ",
  lead="Короткие ответы на частые вопросы, горячие клавиши и контакты на случай, если что-то работает не так.",
  toc_extra=[("shortcuts", "Горячие клавиши"), ("bug", "Сообщить об ошибке"), ("contact", "Контакты")],
  faq_k="Вопросы", faq_h="Частые вопросы",
  sc_k="Клавиатура", sc_h="Горячие клавиши", sc_cols=("Клавиши", "Действие"),
  sc_cap="Это сочетания для Windows. Версия для Linux поддерживает большинство из них.",
  bug_k="Ошибки", bug_h="Сообщить об ошибке",
  bug_p="Ошибки и пожелания принимаем в трекере задач на GitHub. Нужна бесплатная учётная запись GitHub. Одна проблема в одном issue помогает нам исправить её быстрее.",
  bug_btn="Открыть issue на GitHub", bug_mail="Нет учётной записи GitHub? Напишите нам на почту.",
  bug_list_h="Пожалуйста, укажите",
  bug_list=["Версию Light Browser из <b>⋮ → About</b>",
            "Версию Windows или ваш дистрибутив Linux и его версию",
            "Что вы установили: установщик, портативный .exe, .deb или архив",
            "Адрес страницы, если проблема возникает на определённом сайте",
            "Шаги, чтобы повторить проблему, что вы ожидали и что произошло на самом деле",
            "Повторяется ли проблема, если отключить блокировщик рекламы для этого сайта",
            "Скриншот или ошибки из консоли DevTools (<kbd>F12</kbd>) без ваших личных данных"],
  bug_sec='Нашли проблему безопасности? Не открывайте публичный issue. Сообщите о ней конфиденциально, как описано на странице <a href="{h}security/">Безопасность</a>.',
  ct_k="Контакты", ct_h="Связаться с нами",
  ct_p="Light Browser делает 404 Friends, небольшая студия из Тбилиси. Каждое письмо читают те, кто пишет браузер. Отвечаем на английском или грузинском.",
  contacts=[("Поддержка", "Вопросы об использовании браузера. Сначала загляните в ответы выше.", f"mailto:{MAIL}?subject=Light%20Browser%20support", MAIL),
            ("Безопасность", "Уязвимости, конфиденциально. Лучше всего через закрытый отчёт на GitHub.", ADV, "Сообщить конфиденциально"),
            ("Пресса", "Интервью, обзоры и логотипы. В материалах для прессы есть скриншоты и факты.", f"mailto:{MAIL}?subject=Light%20Browser%20press", MAIL),
            ("Всё остальное", "Партнёрство, отзывы или просто привет.", f"mailto:{MAIL}?subject=Light%20Browser", MAIL)],
  press_kit="Для прессы",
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
    toc = f'      <nav class="toc" aria-label="{ {"en": "On this page", "ka": "ამ გვერდზე", "ru": "На этой странице"}[lang] }">{toc}</nav>'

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

    rows = "\n".join(f'            <tr><td class="hp-keys">{" <span class=\"hp-or\">/</span> ".join(keys)}</td><td>{d[("en", "ka", "ru").index(lang)]}</td></tr>'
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
