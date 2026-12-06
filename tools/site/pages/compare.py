from core import ICON, href, page_head, cta_band

SLUG = "compare/"

# Sources (checked 30 Nov 2026). Numbered footnotes on the page.
SRC = [
 ("The Register: Google's Manifest V2 end of life", "https://www.theregister.com/2025/02/24/google_v2_eol_v3_rollout/", "2025"),
 ("Chromium blog: Building a better web for everyone (Better Ads Standards)", "https://blog.chromium.org/2019/01/building-better-world-wide-web.html", "2019"),
 ("Microsoft Learn: Microsoft Edge privacy settings (diagnostic data)", "https://learn.microsoft.com/en-us/deployedge/microsoft-edge-enterprise-privacy-settings", "2026"),
 ("Microsoft Support: Changes to shopping in Microsoft Edge", "https://support.microsoft.com/en-us/edge/changes-to-shopping-in-edge", "2025"),
 ("Opera: Free VPN (browser traffic)", "https://www.opera.com/features/vpn", "2026"),
 ("Opera: Integrated messengers", "https://www.opera.com/features/integrated-messengers", "2026"),
 ("How-To Geek: How to remove crypto features from Brave", "https://www.howtogeek.com/778067/how-to-purge-crypto-from-the-brave-browser/", "2022"),
 ("Mozilla Support: Privacy-Preserving Attribution", "https://support.mozilla.org/en-US/kb/privacy-preserving-attribution", "2024"),
 ("Mozilla blog: An update on our Terms of Use", "https://blog.mozilla.org/en/products/firefox/update-on-terms-of-use/", "2025"),
 ("Anthropic: Claude in Chrome", "https://support.claude.com/en/articles/12012173-claude-in-chrome", "2026"),
 ("Kimi: Browser extension introduction", "https://www.kimi.com/help/kimi-webbridge/kimi-webbridge-introduction", "2026"),
]
def fn(i): return f'<sup><a href="#src-{i}" class="fn">{i}</a></sup>'

Y, N, NA = "yes", "no", "·"   # NA: not built in, or not compared
BROWSERS = ["Light Browser", "Chrome", "Edge", "Opera", "Brave", "Firefox"]
YESNO = {"en": ("Yes", "No"), "ka": ("დიახ", "არა"), "ru": ("Да", "Нет")}

C = {
"en": dict(
  title="Light Browser vs Chrome, Edge, Opera, Brave and Firefox",
  desc="Light Browser compared with Chrome, Edge, Opera, Brave and Firefox: ad blocking, memory with 10 tabs, install size, telemetry, Tor and AI agents. Sourced.",
  k="Compare", h1="Light Browser next to the browsers you know.",
  lead="The same questions for every browser: does it block ads by itself, how much memory does it use, what does it send home, and can an AI agent work in it without taking over your tabs? Measured numbers come from our own tests; everything else links to a public source.",
  date="Checked 30 November 2026",
  m_h="At a glance",
  rows=[("Built-in ad blocker", [Y, "Only ads on sites that fail the Better Ads Standards" + fn(2), "Tracking prevention, no general ad blocker", Y, Y, "Tracking protection, no general ad blocker"]),
        ("Blocks YouTube ads", [Y, N, N, NA, NA, N]),
        ("Memory with 10 tabs (measured)", ["631 MB", "2,522 MB", "1,501 MB", NA, NA, NA]),
        ("Installed size (measured)", ["21 MB", "525 MB", "1,177 MB", NA, "≈970 MB", "≈360 MB"]),
        ("Sends usage data", ["No", "Optional usage statistics", "Required diagnostic data by default" + fn(3), NA, "Privacy-preserving metrics, opt-out", "Telemetry on by default, can be turned off"]),
        ("Ad measurement on by default", ["None", NA, NA, NA, NA, "Privacy-Preserving Attribution (since Firefox 128)" + fn(8)]),
        ("Tor built in", [Y, N, N, "Browser proxy “VPN”" + fn(5), "Tor private windows", N]),
        ("Privacy levels per tab", ["7 levels", "Incognito window", "InPrivate window", "Private window", "Private and Tor windows", "Private window"]),
        ("Crypto features built in", ["None", "None", "None", NA, "Rewards (BAT) and Wallet" + fn(7), "None"]),
        ("AI agents in their own isolated tabs", [Y, NA, NA, NA, NA, NA]),
        ("Several agents at once, separate keys and cookies", [Y, NA, NA, NA, NA, NA]),
        ("MCP server built in", [Y, NA, NA, NA, NA, NA])],
  m_note="“·” means the browser does not offer it built in, or we did not compare it. Measured rows: same PC, fresh profiles, 29 to 30 November 2026, method on the Performance page.",
  sec_h="Browser by browser",
  secs=[
   ("Chrome", "The most used browser, built by Google.",
    [("Full ad blockers no longer work", f"Chrome has phased out Manifest V2 extensions, so the original uBlock Origin no longer runs in Chrome. Only the more limited MV3 version is available.{fn(1)}",
      "The blocker is built into Light Browser, so Chrome's extension rules do not limit it. It uses Brave's open-source adblock-rust engine with the full EasyList syntax."),
     ("No general ad blocker", f"Chrome only filters ads on sites that fail the Better Ads Standards.{fn(2)}",
      "Ads and trackers are blocked before the request leaves your PC, on every site, and YouTube ads are removed before the player sees them."),
     ("Memory grows fast with tabs", "In our test Chrome used 2,522 MB with 10 tabs and 266.8 MB for every extra tab, across 60 processes.",
      "Light Browser used 631 MB with 10 tabs and 52.7 MB per extra tab, across 22 processes. Tabs you leave go to sleep.")]),
   ("Edge", "Microsoft's browser, built into Windows.",
    [("Diagnostic data you cannot switch off", f"Edge sends required diagnostic data to Microsoft by default; home users cannot turn it off in settings.{fn(3)}",
      "Light Browser sends no usage statistics, crash reports or device IDs. The full list of what it sends is on the Privacy page."),
     ("Shopping and Copilot features", f"Edge has built-in shopping features that are being folded into Copilot, and Copilot is promoted throughout the browser.{fn(4)}",
      "Light Browser has no shopping features, sponsored tiles or assistant upsells. AI runs only when you connect an agent yourself."),
     ("Large install", "Edge's install folder on our test PC was 1,177 MB.",
      "Light Browser installs in 21 MB, because it uses the WebView2 engine Windows already has.")]),
   ("Opera", "A Chromium browser with many built-in extras.",
    [("The free “VPN” is a browser proxy", f"Opera's free VPN protects browser traffic only; device-wide protection needs the paid VPN Pro.{fn(5)}",
      "Light Browser has real Tor built in, and one click routes every tab through the Tor network. A free proxy pool is there too, clearly labelled as untrusted."),
     ("A crowded sidebar", f"Opera's sidebar includes messengers such as WhatsApp, Telegram and Messenger, and its own AI assistant.{fn(6)}",
      "The window has tabs, an address bar and a few icons. Nothing runs that you did not open.")]),
   ("Brave", "A Chromium browser with a strong built-in blocker.",
    [("Crypto built in", f"Brave ships with Brave Rewards (BAT) and Brave Wallet. Rewards is opt-in and the wallet icon can be hidden.{fn(7)}",
      "Light Browser has no crypto, tokens or wallet. It uses the same adblock-rust engine for blocking."),
     ("Large install", "Brave's install folder on our test PC was about 970 MB.",
      "Light Browser takes 21 MB.")]),
   ("Firefox", "Mozilla's browser, on its own Gecko engine.",
    [("Ad measurement on by default", f"Firefox 128 (July 2024) turned on Privacy-Preserving Attribution, an experimental ad-measurement feature, by default. It can be turned off in settings.{fn(8)}",
      "Light Browser has no ad measurement of any kind."),
     ("The data-selling wording changed", f"In 2025 Mozilla introduced Terms of Use for Firefox and removed a FAQ line saying it never sells user data, explaining that legal definitions of “sale” are broad.{fn(9)}",
      "Light Browser does not sell data and has nothing to sell: no telemetry, no advertising partners, no search deals."),
     ("No general ad blocker", "Firefox's Enhanced Tracking Protection blocks trackers, not ads in general.",
      "Ads and trackers are both blocked by default.")]),
   ("AI browser agents", "Claude in Chrome, the Kimi browser extension and similar tools.",
    [("The agent works in your browser", f"Claude in Chrome and the Kimi browser extension act in your own browser, with your own logins and tabs.{fn(10)}{fn(11)}",
      "Each agent gets its own session in Light Browser: its own port, key and background tabs, and optionally its own cookies. Your tab never changes."),
     ("One agent at a time", "None of these tools advertise several isolated agents working in parallel.",
      "8 agents ran at once in our test: 205 pages per minute in 3.6 GB, each agent only in its own tabs."),
     ("Many tokens per page", "Snapshot-style tools return large page dumps to the model.",
      "Scraping 30 Hacker News stories took 855 tokens in Light Browser, against 12,388 with Playwright MCP and 4,466 with Claude in Chrome.")]),
  ],
  them="Them", us="Light Browser",
  src_h="Sources",
  more_l="See the measurements", ai_l="AI benchmarks",
),
"ka": dict(
  title="Light Browser-ის შედარება: Chrome, Edge, Opera, Brave, Firefox",
  desc="Light Browser, Chrome, Edge, Opera, Brave და Firefox: რეკლამის ბლოკერი, მეხსიერება 10 ტაბზე, ინსტალაციის ზომა, ტელემეტრია, Tor და AI აგენტები.",
  k="შედარება", h1="Light Browser იმ ბრაუზერებთან, რომლებსაც იცნობთ.",
  lead="ყველა ბრაუზერისთვის ერთი და იგივე კითხვები: თავად ბლოკავს თუ არა რეკლამას, რამდენ მეხსიერებას ხარჯავს, რას აგზავნის და შეუძლია თუ არა AI აგენტს მასში მუშაობა ისე, რომ თქვენს ტაბებს არ შეეხოს? გაზომილი ციფრები ჩვენი ტესტებიდანაა, დანარჩენს კი საჯარო წყარო ახლავს.",
  date="შემოწმებულია 2026 წლის 30 ნოემბერს",
  m_h="მოკლედ",
  rows=[("ჩაშენებული რეკლამის ბლოკერი", [Y, "მხოლოდ იმ საიტებზე, რომლებიც Better Ads Standards-ს არ აკმაყოფილებს" + fn(2), "თვალთვალის შეზღუდვა, რეკლამის ბლოკერი არა", Y, Y, "თვალთვალისგან დაცვა, რეკლამის ბლოკერი არა"]),
        ("YouTube-ის რეკლამის ბლოკირება", [Y, N, N, NA, NA, N]),
        ("მეხსიერება 10 ტაბზე (გაზომილი)", ["631 MB", "2 522 MB", "1 501 MB", NA, NA, NA]),
        ("ინსტალაციის ზომა (გაზომილი)", ["21 MB", "525 MB", "1 177 MB", NA, "≈970 MB", "≈360 MB"]),
        ("გამოყენების მონაცემების გაგზავნა", ["არა", "სტატისტიკა არჩევითია", "სავალდებულო დიაგნოსტიკური მონაცემები" + fn(3), NA, "კონფიდენციალური მეტრიკა, გამორთვადი", "ტელემეტრია ჩართულია, შეიძლება გამოირთოს"]),
        ("რეკლამის გაზომვა ნაგულისხმევად", ["არ არის", NA, NA, NA, NA, "Privacy-Preserving Attribution (Firefox 128-დან)" + fn(8)]),
        ("ჩაშენებული Tor", [Y, N, N, "ბრაუზერის proxy „VPN“" + fn(5), "Tor-ის პირადი ფანჯრები", N]),
        ("დაცვის დონეები თითო ტაბზე", ["7 დონე", "Incognito ფანჯარა", "InPrivate ფანჯარა", "პირადი ფანჯარა", "პირადი და Tor ფანჯრები", "პირადი ფანჯარა"]),
        ("ჩაშენებული კრიპტო", ["არ არის", "არ არის", "არ არის", NA, "Rewards (BAT) და Wallet" + fn(7), "არ არის"]),
        ("AI აგენტები საკუთარ, იზოლირებულ ტაბებში", [Y, NA, NA, NA, NA, NA]),
        ("რამდენიმე აგენტი ერთად, ცალკე გასაღებითა და cookie-ებით", [Y, NA, NA, NA, NA, NA]),
        ("ჩაშენებული MCP სერვერი", [Y, NA, NA, NA, NA, NA])],
  m_note="„·“ ნიშნავს, რომ ბრაუზერს ეს ჩაშენებული არ აქვს, ან არ შეგვიდარებია. გაზომილი რიგები: ერთი კომპიუტერი, ახალი პროფილები, 2026 წლის 29 და 30 ნოემბერი; მეთოდი წარმადობის გვერდზეა.",
  sec_h="ბრაუზერების მიხედვით",
  secs=[
   ("Chrome", "ყველაზე გავრცელებული ბრაუზერი, Google-ისგან.",
    [("სრული რეკლამის ბლოკერები აღარ მუშაობს", f"Chrome-მა Manifest V2 გაფართოებები გააუქმა, ამიტომ ორიგინალი uBlock Origin მასში აღარ მუშაობს. ხელმისაწვდომია მხოლოდ უფრო შეზღუდული MV3 ვერსია.{fn(1)}",
      "ბლოკერი თავად Light Browser-შია ჩაშენებული, ამიტომ Chrome-ის გაფართოებების წესები მას არ ზღუდავს. ის Brave-ის ღია კოდის adblock-rust ძრავს იყენებს EasyList-ის სრული სინტაქსით."),
     ("ზოგადი რეკლამის ბლოკერი არ აქვს", f"Chrome რეკლამას მხოლოდ იმ საიტებზე ფილტრავს, რომლებიც Better Ads Standards-ს არ აკმაყოფილებს.{fn(2)}",
      "რეკლამა და ტრეკერები ყველა საიტზე იბლოკება მანამ, სანამ მოთხოვნა კომპიუტერს დატოვებს, YouTube-ზე კი რეკლამა პლეერს ვერც აღწევს."),
     ("მეხსიერება ტაბებთან ერთად სწრაფად იზრდება", "ჩვენს ტესტში Chrome-მა 10 ტაბზე 2 522 MB გამოიყენა, ყოველ ახალ ტაბზე კი 266.8 MB, 60 პროცესით.",
      "Light Browser-მა 10 ტაბზე 631 MB გამოიყენა, ყოველ ახალ ტაბზე 52.7 MB, 22 პროცესით. ტაბები, რომლებსაც ტოვებთ, იძინებს.")]),
   ("Edge", "Microsoft-ის ბრაუზერი, Windows-ში ჩაშენებული.",
    [("დიაგნოსტიკური მონაცემები, რომლებსაც ვერ გამორთავთ", f"Edge Microsoft-ს სავალდებულო დიაგნოსტიკურ მონაცემებს ნაგულისხმევად უგზავნის; სახლის მომხმარებელს პარამეტრებიდან მისი გამორთვა არ შეუძლია.{fn(3)}",
      "Light Browser არ აგზავნის გამოყენების სტატისტიკას, ავარიის ანგარიშებს ან მოწყობილობის ID-ს. ყველაფრის სრული სია, რასაც ის აგზავნის, კონფიდენციალურობის გვერდზეა."),
     ("შოპინგი და Copilot", f"Edge-ში ჩაშენებულია შოპინგის ფუნქციები, რომლებიც Copilot-ში ერთიანდება, Copilot კი მთელ ბრაუზერშია გამოკვეთილი.{fn(4)}",
      "Light Browser-ში არ არის შოპინგის ფუნქციები, სპონსორული ფილები და ასისტენტის შეთავაზებები. AI მხოლოდ მაშინ მუშაობს, როცა აგენტს თავად დააკავშირებთ."),
     ("დიდი ინსტალაცია", "ჩვენს სატესტო კომპიუტერზე Edge-ის საქაღალდე 1 177 MB იყო.",
      "Light Browser 21 MB-ს იკავებს, რადგან WebView2 ძრავს იყენებს, რომელიც Windows-ში უკვე არის.")]),
   ("Opera", "Chromium-ზე აგებული ბრაუზერი ბევრი დამატებით.",
    [("უფასო „VPN“ სინამდვილეში ბრაუზერის proxy-ია", f"Opera-ს უფასო VPN მხოლოდ ბრაუზერის ტრაფიკს იცავს; მთელი მოწყობილობისთვის ფასიანი VPN Pro-ა საჭირო.{fn(5)}",
      "Light Browser-ში ნამდვილი Tor არის ჩაშენებული და ერთი დაწკაპებით ყველა ტაბი Tor-ის ქსელით მიდის. უფასო proxy-ების სიაც არის, აშკარად „არასანდოდ“ მონიშნული."),
     ("გადატვირთული გვერდითი პანელი", f"Opera-ს გვერდით პანელში მესენჯერებია, მაგალითად WhatsApp, Telegram და Messenger, და საკუთარი AI ასისტენტი.{fn(6)}",
      "ფანჯარაში მხოლოდ ტაბები, მისამართის ველი და რამდენიმე ხატულაა. არაფერი მუშაობს ისეთი, რაც თავად არ გაგიხსნიათ.")]),
   ("Brave", "Chromium-ზე აგებული ბრაუზერი ძლიერი ბლოკერით.",
    [("ჩაშენებული კრიპტო", f"Brave-ს მოყვება Brave Rewards (BAT) და Brave Wallet. Rewards არჩევითია, საფულის ხატულა კი შეიძლება დაიმალოს.{fn(7)}",
      "Light Browser-ში არ არის კრიპტო, ტოკენები და საფულე. ბლოკირებისთვის ის იმავე adblock-rust ძრავს იყენებს."),
     ("დიდი ინსტალაცია", "ჩვენს სატესტო კომპიუტერზე Brave-ის საქაღალდე დაახლოებით 970 MB იყო.",
      "Light Browser 21 MB-ს იკავებს.")]),
   ("Firefox", "Mozilla-ს ბრაუზერი, საკუთარ Gecko ძრავზე.",
    [("რეკლამის გაზომვა ნაგულისხმევად ჩართულია", f"Firefox 128-ში (2024 წლის ივლისი) ნაგულისხმევად ჩაირთო Privacy-Preserving Attribution, რეკლამის გაზომვის ექსპერიმენტული ფუნქცია. პარამეტრებში შეიძლება მისი გამორთვა.{fn(8)}",
      "Light Browser-ში რეკლამის გაზომვა საერთოდ არ არსებობს."),
     ("შეიცვალა ფორმულირება მონაცემების გაყიდვაზე", f"2025 წელს Mozilla-მ Firefox-ისთვის გამოყენების პირობები შემოიღო და FAQ-დან ამოიღო ფრაზა, რომ მომხმარებლის მონაცემებს არასოდეს ყიდის, იმ განმარტებით, რომ „გაყიდვის“ იურიდიული განსაზღვრება ფართოა.{fn(9)}",
      "Light Browser მონაცემებს არ ყიდის და არც გასაყიდი აქვს: არც ტელემეტრია, არც სარეკლამო პარტნიორები, არც საძიებო გარიგებები."),
     ("ზოგადი რეკლამის ბლოკერი არ აქვს", "Firefox-ის Enhanced Tracking Protection ტრეკერებს ბლოკავს, მაგრამ არა რეკლამას ზოგადად.",
      "რეკლამაც და ტრეკერებიც თავიდანვე იბლოკება.")]),
   ("AI ბრაუზერის აგენტები", "Claude in Chrome, Kimi-ს ბრაუზერის გაფართოება და მსგავსი ინსტრუმენტები.",
    [("აგენტი თქვენს ბრაუზერში მუშაობს", f"Claude in Chrome და Kimi-ს გაფართოება თქვენსავე ბრაუზერში მოქმედებენ, თქვენი ავტორიზაციითა და ტაბებით.{fn(10)}{fn(11)}",
      "Light Browser-ში თითოეულ აგენტს საკუთარი სესია აქვს: ცალკე პორტი, გასაღები, ფონური ტაბები და, სურვილისამებრ, საკუთარი cookie-ები. თქვენი ტაბი არ იცვლება."),
     ("ერთ ჯერზე ერთი აგენტი", "ამ ინსტრუმენტებიდან არცერთი არ გვთავაზობს რამდენიმე იზოლირებულ აგენტს პარალელურად.",
      "ჩვენს ტესტში 8 აგენტი ერთდროულად მუშაობდა: 205 გვერდი წუთში, 3.6 GB, თითოეული მხოლოდ საკუთარ ტაბებში."),
     ("ბევრი ტოკენი თითო გვერდზე", "„snapshot“-ის ტიპის ინსტრუმენტები მოდელს გვერდის დიდ ასლებს აწვდიან.",
      "Hacker News-ის 30 სტატიის ამოღებას Light Browser-ში 855 ტოკენი დასჭირდა, Playwright MCP-ში 12 388, Claude in Chrome-ში კი 4 466.")]),
  ],
  them="მათთან", us="Light Browser-ში",
  src_h="წყაროები",
  more_l="გაზომვები", ai_l="AI გაზომვები",
),
"ru": dict(
  title="Light Browser против Chrome, Edge, Opera, Brave и Firefox",
  desc="Сравнение браузеров: блокировщик рекламы, память при 10 вкладках, размер установки, телеметрия, Tor и ИИ-агенты в Light Browser, Chrome, Edge и Firefox.",
  k="Сравнение", h1="Light Browser рядом с браузерами, которые вы знаете.",
  lead="Для каждого браузера одни и те же вопросы: блокирует ли он рекламу сам, сколько памяти занимает, что отправляет разработчику и может ли ИИ-агент работать в нём, не захватывая ваши вкладки. Измеренные цифры взяты из наших тестов, для всего остального есть ссылка на открытый источник.",
  date="Проверено 30 ноября 2026",
  m_h="Коротко",
  rows=[("Встроенный блокировщик рекламы", [Y, "Только реклама на сайтах, не соответствующих Better Ads Standards" + fn(2), "Защита от отслеживания, без общего блокировщика рекламы", Y, Y, "Защита от отслеживания, без общего блокировщика рекламы"]),
        ("Блокирует рекламу на YouTube", [Y, N, N, NA, NA, N]),
        ("Память при 10 вкладках (замер)", ["631 МБ", "2 522 МБ", "1 501 МБ", NA, NA, NA]),
        ("Размер установки (замер)", ["21 МБ", "525 МБ", "1 177 МБ", NA, "≈970 МБ", "≈360 МБ"]),
        ("Отправляет данные об использовании", ["Нет", "Статистика использования по желанию", "Обязательные диагностические данные по умолчанию" + fn(3), NA, "Метрики с сохранением приватности, можно отключить", "Телеметрия включена по умолчанию, можно отключить"]),
        ("Измерение рекламы по умолчанию", ["Нет", NA, NA, NA, NA, "Privacy-Preserving Attribution (с Firefox 128)" + fn(8)]),
        ("Встроенный Tor", [Y, N, N, "Браузерный прокси «VPN»" + fn(5), "Приватные окна с Tor", N]),
        ("Уровни приватности для вкладки", ["7 уровней", "Окно инкогнито", "Окно InPrivate", "Приватное окно", "Приватные окна и окна с Tor", "Приватное окно"]),
        ("Встроенные криптофункции", ["Нет", "Нет", "Нет", NA, "Rewards (BAT) и Wallet" + fn(7), "Нет"]),
        ("ИИ-агенты в своих изолированных вкладках", [Y, NA, NA, NA, NA, NA]),
        ("Несколько агентов сразу, с отдельными ключами и cookie", [Y, NA, NA, NA, NA, NA]),
        ("Встроенный MCP-сервер", [Y, NA, NA, NA, NA, NA])],
  m_note="«·» означает, что в браузере этого нет из коробки или мы это не сравнивали. Строки с замерами: один компьютер, новые профили, 29 и 30 ноября 2026 года, методика на странице «Производительность».",
  sec_h="Браузер за браузером",
  secs=[
   ("Chrome", "Самый популярный браузер, разработка Google.",
    [("Полноценные блокировщики больше не работают", f"Chrome отказался от расширений Manifest V2, поэтому оригинальный uBlock Origin в нём больше не запускается. Доступна только более ограниченная версия для MV3.{fn(1)}",
      "Блокировщик встроен в сам Light Browser, поэтому правила Chrome для расширений его не ограничивают. Он работает на открытом движке adblock-rust от Brave с полным синтаксисом EasyList."),
     ("Нет общего блокировщика рекламы", f"Chrome фильтрует рекламу только на сайтах, которые не соответствуют Better Ads Standards.{fn(2)}",
      "Реклама и трекеры блокируются на любом сайте до того, как запрос покинет ваш компьютер, а реклама на YouTube удаляется раньше, чем её получит плеер."),
     ("Память быстро растёт с числом вкладок", "В нашем тесте Chrome занял 2 522 МБ при 10 вкладках и по 266.8 МБ на каждую новую вкладку, в 60 процессах.",
      "Light Browser занял 631 МБ при 10 вкладках и 52.7 МБ на каждую новую вкладку, в 22 процессах. Вкладки, с которых вы ушли, засыпают.")]),
   ("Edge", "Браузер Microsoft, встроенный в Windows.",
    [("Диагностические данные, которые нельзя отключить", f"Edge по умолчанию отправляет в Microsoft обязательные диагностические данные, и домашние пользователи не могут отключить это в настройках.{fn(3)}",
      "Light Browser не отправляет статистику использования, отчёты о сбоях и идентификаторы устройства. Полный список того, что он отправляет, есть на странице «Конфиденциальность»."),
     ("Покупки и Copilot", f"В Edge есть встроенные функции для покупок, которые переносятся в Copilot, а сам Copilot продвигается по всему браузеру.{fn(4)}",
      "В Light Browser нет функций для покупок, спонсорских плиток и навязчивых предложений ассистента. ИИ работает, только когда вы сами подключаете агента."),
     ("Большая установка", "На нашем тестовом компьютере папка Edge занимала 1 177 МБ.",
      "Light Browser занимает 21 МБ, потому что использует движок WebView2, который уже есть в Windows.")]),
   ("Opera", "Браузер на Chromium с множеством встроенных дополнений.",
    [("Бесплатный «VPN» на деле браузерный прокси", f"Бесплатный VPN в Opera защищает только трафик браузера; для защиты всего устройства нужен платный VPN Pro.{fn(5)}",
      "В Light Browser встроен настоящий Tor, и одним кликом все вкладки направляются через сеть Tor. Есть и пул бесплатных прокси с явной пометкой «ненадёжные»."),
     ("Перегруженная боковая панель", f"В боковой панели Opera есть мессенджеры, например WhatsApp, Telegram и Messenger, и собственный ИИ-ассистент.{fn(6)}",
      "В окне только вкладки, адресная строка и несколько значков. Не работает ничего, что вы не открыли сами.")]),
   ("Brave", "Браузер на Chromium с сильным встроенным блокировщиком.",
    [("Встроенная криптовалюта", f"Brave поставляется с Brave Rewards (BAT) и Brave Wallet. Rewards включается только по желанию, а значок кошелька можно скрыть.{fn(7)}",
      "В Light Browser нет криптовалюты, токенов и кошелька. Для блокировки он использует тот же движок adblock-rust."),
     ("Большая установка", "На нашем тестовом компьютере папка Brave занимала около 970 МБ.",
      "Light Browser занимает 21 МБ.")]),
   ("Firefox", "Браузер Mozilla на собственном движке Gecko.",
    [("Измерение рекламы включено по умолчанию", f"В Firefox 128 (июль 2024) по умолчанию включили Privacy-Preserving Attribution, экспериментальную функцию измерения эффективности рекламы. Её можно отключить в настройках.{fn(8)}",
      "В Light Browser нет никакого измерения рекламы."),
     ("Изменилась формулировка о продаже данных", f"В 2025 году Mozilla ввела Условия использования Firefox и убрала из FAQ строку о том, что никогда не продаёт данные пользователей, объяснив это тем, что юридическое понятие «продажи» очень широкое.{fn(9)}",
      "Light Browser не продаёт данные, и продавать ему нечего: нет ни телеметрии, ни рекламных партнёров, ни поисковых сделок."),
     ("Нет общего блокировщика рекламы", "Улучшенная защита от отслеживания в Firefox блокирует трекеры, но не рекламу в целом.",
      "По умолчанию блокируются и реклама, и трекеры.")]),
   ("ИИ-агенты для браузера", "Claude in Chrome, браузерное расширение Kimi и похожие инструменты.",
    [("Агент работает в вашем браузере", f"Claude in Chrome и расширение Kimi действуют в вашем собственном браузере, с вашими входами в аккаунты и вашими вкладками.{fn(10)}{fn(11)}",
      "В Light Browser каждый агент получает свой сеанс: свой порт, ключ и фоновые вкладки, а при желании и свои cookie. Ваша вкладка не меняется."),
     ("Один агент за раз", "Ни один из этих инструментов не заявляет о нескольких изолированных агентах, работающих параллельно.",
      "В нашем тесте одновременно работали 8 агентов: 205 страниц в минуту при 3.6 ГБ, каждый агент только в своих вкладках."),
     ("Много токенов на страницу", "Инструменты на основе снимков страницы передают модели большие дампы.",
      "Сбор 30 новостей Hacker News занял 855 токенов в Light Browser, 12 388 в Playwright MCP и 4 466 в Claude in Chrome.")]),
  ],
  them="У них", us="В Light Browser",
  src_h="Источники",
  more_l="Посмотреть замеры", ai_l="Замеры для ИИ",
),
}

def cell(v, lang):
    yes, no = YESNO[lang]
    if v == Y: return f'<td class="ok"><span class="mk yes" aria-label="{yes}">✓</span></td>'
    if v == N: return f'<td class="ok"><span class="mk no" aria-label="{no}">✕</span></td>'
    return f"<td>{v}</td>"

def page(lang):
    s = C[lang]
    th = "".join(f'<th{" class=\"me\"" if i == 0 else ""}>{b}</th>' for i, b in enumerate(BROWSERS))
    rows = "\n".join(f'          <tr><th scope="row">{name}</th>' + "".join(cell(v, lang).replace("<td", '<td class="me-col"', 1) if i == 0 else cell(v, lang) for i, v in enumerate(vals)) + "</tr>" for name, vals in s["rows"])
    cards = "\n".join('<div class="cmp-card"><h4>' + name + '</h4><ul>' + "".join(
        f'<li{" class=\"me\"" if i == 0 else ""}><span class="bn">{BROWSERS[i]}</span><span class="bv">' + cell(v, lang)[cell(v, lang).index(">") + 1:-5] + '</span></li>'
        for i, v in enumerate(vals)) + '</ul></div>' for name, vals in s["rows"])
    toc = "".join(f'<a href="#b-{i}">{name}</a>' for i, (name, _, _) in enumerate(s["secs"]))
    secs = []
    for i, (name, sub, items) in enumerate(s["secs"]):
        its = "".join(f'''<div class="cmp-item">
            <h4>{h}</h4>
            <div class="cmp-pair"><div class="them"><span class="lbl">{s["them"]}</span><p>{t}</p></div><div class="us"><span class="lbl">{s["us"]}</span><p>{u}</p></div></div>
          </div>''' for h, t, u in items)
        secs.append(f'''      <article class="cmp-b reveal" id="b-{i}">
        <header><h3>{name}</h3><p>{sub}</p></header>
        {its}
      </article>''')
    srcs = "".join(f'<li id="src-{i+1}"><a href="{u}" target="_blank" rel="noopener">{t}</a> <span>({d})</span></li>' for i, (t, u, d) in enumerate(SRC))
    main = page_head(s["k"], s["h1"], s["lead"], f'      <p class="updated">{s["date"]}</p>') + f'''
    <section class="block first">
      <header class="sec-h"><h2>{s["m_h"]}</h2></header>
      <div class="tbl-wrap"><table class="data cmp-t">
        <thead><tr><th></th>{th}</tr></thead>
        <tbody>
{rows}
        </tbody>
      </table></div>
      <div class="cmp-cards">
{cards}
      </div>
      <p class="tbl-cap">{s["m_note"]}</p>
      <div class="hero-cta left"><a class="btn ghost" href="{href("performance/", lang)}">{s["more_l"]} {ICON["arrow"]}</a><a class="btn ghost" href="{href("ai/", lang)}#bench">{s["ai_l"]} {ICON["arrow"]}</a></div>
    </section>

    <section class="block">
      <header class="sec-h"><h2>{s["sec_h"]}</h2></header>
      <nav class="toc">{toc}</nav>
      <div class="cmp-list">
{chr(10).join(secs)}
      </div>
    </section>

    <section class="block">
      <header class="sec-h"><h2>{s["src_h"]}</h2></header>
      <ol class="srcs">{srcs}</ol>
    </section>

{cta_band(lang)}'''
    return dict(title=s["title"], desc=s["desc"], main=main, cls="sub")
