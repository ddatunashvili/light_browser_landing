# /press/, /ka/press/ and /ru/press/: press kit with descriptions in all three languages, fact sheet,
# logo and screenshot downloads (existing files only), brand notes and press contact.
from core import ICON, MAIL, REPO_URL, href, page_head

SLUG = "press/"
RELEASES = REPO_URL + "/releases"

# Descriptions are shown in all three languages on every page, so a journalist can copy any of them.
SHORT = {
 "en": "Light Browser is a free browser for Windows and Linux from 404 Friends, a small studio in Tbilisi, Georgia. It runs on the web engine already built into the system, so the Windows installer is 7.6 MB. It blocks ads before they load, puts idle tabs to sleep and lets AI agents work in tabs of their own.",
 "ru": "Бесплатный браузер Light Browser для Windows и Linux делает 404 Friends, небольшая студия из Тбилиси. Он работает на веб-движке, который уже встроен в систему, поэтому установщик для Windows весит 7,6 МБ. Браузер блокирует рекламу до её загрузки, усыпляет неактивные вкладки и даёт ИИ-агентам работать в отдельных вкладках.",
 "ka": "Light Browser უფასო ბრაუზერია Windows-ისა და Linux-ისთვის. მას ქმნის 404 Friends, პატარა სტუდია თბილისიდან. ბრაუზერი სისტემაში უკვე ჩაშენებულ ვებ-ძრავზე მუშაობს, ამიტომ Windows-ის ინსტალერი მხოლოდ 7.6 მეგაბაიტია. რეკლამას ჩატვირთვამდე ბლოკავს, გამოუყენებელ ტაბებს აძინებს, AI აგენტებს კი საკუთარ ტაბებში ამუშავებს.",
}
LONG = {
 "en": ["Light Browser is a small, fast and private web browser for Windows 10, Windows 11 and Linux, made by 404 Friends in Tbilisi, Georgia. Instead of shipping its own copy of Chromium, it is a native shell on top of the engine the system already has: Microsoft Edge WebView2 on Windows and WebKitGTK on Linux. The Windows installer is 7.6 MB.",
        "The browser is built to stay light on the computer. Background tabs pause after 30 seconds and are unloaded after about ten minutes, and a memory limit can be set. Ads and trackers are blocked before they load, using Brave's open-source adblock-rust engine and the EasyList filter lists; on YouTube, ad placements are removed before the player sees them.",
        "Privacy is on by default: seven privacy levels per tab, from tracker blocking to disposable identities, optional routing through Tor, and sync of bookmarks, passwords and settings that is end-to-end encrypted with a passphrase only the user knows. The browser sends no usage statistics.",
        "Light Browser also lets AI agents such as Claude work in sessions of their own, with their own tabs, keys and limits, through a local connection and a built-in MCP server, so an agent never takes over the tab the user is working in. Light Browser is free and shows no ads of its own."],
 "ru": ["Light Browser представляет собой небольшой, быстрый и приватный браузер для Windows 10, Windows 11 и Linux. Его делает студия 404 Friends из Тбилиси. Вместо собственной копии Chromium он работает как нативная оболочка поверх движка, который уже есть в системе: Microsoft Edge WebView2 в Windows и WebKitGTK в Linux. Установщик для Windows весит 7,6 МБ.",
        "Браузер устроен так, чтобы не нагружать компьютер. Фоновые вкладки засыпают через 30 секунд и выгружаются примерно через десять минут, а ещё можно задать лимит памяти. Реклама и трекеры блокируются до загрузки с помощью открытого движка adblock-rust от Brave и списков фильтров EasyList; на YouTube рекламные вставки удаляются ещё до того, как их увидит плеер.",
        "Приватность включена по умолчанию: семь уровней защиты для каждой вкладки, от блокировки трекеров до одноразовых цифровых личностей, подключение через Tor по желанию и синхронизация закладок, паролей и настроек со сквозным шифрованием по парольной фразе, которую знает только пользователь. Браузер не отправляет статистику использования.",
        "Кроме того, Light Browser позволяет ИИ-агентам, например Claude, работать в отдельных сессиях со своими вкладками, ключами и ограничениями через локальное подключение и встроенный MCP-сервер, поэтому агент никогда не занимает вкладку, в которой работает пользователь. Light Browser бесплатен и не показывает собственную рекламу."],
 "ka": ["Light Browser პატარა, სწრაფი და დაცული ვებ-ბრაუზერია Windows 10-ის, Windows 11-ისა და Linux-ისთვის. მას თბილისში ქმნის სტუდია 404 Friends. Chromium-ის საკუთარი ასლის ნაცვლად ის ნატიური გარსია იმ ძრავზე, რომელიც სისტემას უკვე აქვს (Windows-ზე Microsoft Edge WebView2, Linux-ზე კი WebKitGTK). Windows-ის ინსტალერი 7.6 მეგაბაიტია.",
        "ბრაუზერი ისეა აგებული, რომ კომპიუტერს არ დატვირთოს. ფონური ტაბი 30 წამში ჩერდება, დაახლოებით ათ წუთში კი მთლიანად იტვირთება მეხსიერებიდან; შეგიძლიათ მეხსიერების ლიმიტიც დააწესოთ. რეკლამა და ტრეკერები ჩატვირთვამდე იბლოკება Brave-ის ღია კოდის ძრავით (adblock-rust) და EasyList-ის სიებით; YouTube-ზე სარეკლამო ჩანართები პლეერამდე იშლება.",
        "დაცვა თავიდანვე ჩართულია: შვიდი დონე თითოეულ ტაბზე, ტრეკერების ბლოკირებიდან ერთჯერად ციფრულ იდენტობამდე, სურვილისამებრ Tor-ით დაკავშირება და სანიშნეების, პაროლებისა და პარამეტრების სინქრონიზაცია, რომელიც ბოლომდე იშიფრება მხოლოდ მომხმარებლისთვის ცნობილი ფრაზით. ბრაუზერი გამოყენების სტატისტიკას არ აგზავნის.",
        "Light Browser AI აგენტებს, მაგალითად Claude-ს, საკუთარ სესიებში ამუშავებს, ცალკე ტაბებით, გასაღებებითა და შეზღუდვებით, ლოკალური კავშირისა და ჩაშენებული MCP სერვერის საშუალებით. ასე აგენტი არასოდეს იკავებს იმ ტაბს, რომელშიც მომხმარებელი მუშაობს. Light Browser უფასოა და საკუთარ რეკლამას არ აჩვენებს."],
}

C = {
"en": dict(
  title="Light Browser press kit | Logos, screenshots, facts",
  desc="Light Browser press kit: descriptions in three languages, fact sheet, logos, screenshots and brand rules for the lightweight browser for Windows and Linux.",
  kicker="Press kit", h1="Writing about Light Browser?",
  lead="Descriptions, facts, logos and screenshots in one place. You may use everything on this page in articles, reviews and videos about Light Browser.",
  toc=[("pk-desc", "Descriptions"), ("pk-facts", "Fact sheet"), ("pk-logo", "Logos"), ("pk-shots", "Screenshots"), ("pk-brand", "Using the name and logo"), ("pk-contact", "Press contact")],
  desc_h="Descriptions", short_h="Short description", long_h="Long description", words="{n} words",
  facts_h="Fact sheet",
  facts=[("Name", "Light Browser"),
         ("Made by", '404 Friends, an independent studio in Tbilisi, Georgia · <a href="https://404friends.ge" target="_blank" rel="noopener">404friends.ge</a>'),
         ("Website", '<a href="https://lightbrowser.net/">lightbrowser.net</a>'),
         ("First release", "Version 1.0.0, 8 September 2026"),
         ("Current version", f'1.18.0, 29 November 2026 (see <a href="{href("releases/", "en")}">release notes</a> for newer)'),
         ("Releases so far", "55 public releases on GitHub"),
         ("Platforms", "Windows 10 and Windows 11 (64-bit); Linux (.deb package and tarball, built for Ubuntu 24.04 / Debian 12 and later)"),
         ("Engine", "Microsoft Edge WebView2 (Chromium) on Windows, WebKitGTK 6.0 on Linux"),
         ("Download size", "7.6 MB Windows installer · under 1 MB Linux package"),
         ("Price", "Free, with no paid tier and no ads of its own"),
         ("Release history", f'Public on <a href="{RELEASES}" target="_blank" rel="noopener">GitHub Releases</a>, each file with a SHA-256 checksum'),
         ("Telemetry", "None, the browser sends no usage statistics"),
         ("Key features", "Built-in ad and tracker blocker (adblock-rust + EasyList), tab sleeping and memory limit, seven privacy levels, Tor in one click, end-to-end encrypted sync, AI agent sessions with a built-in MCP server")],
  facts_note="Figures are for version 1.18.0. The download size changes slightly between releases.",
  logo_h="Logos", logo_p="The logo is a white lightning bolt on a blue-to-cyan rounded square. Use the SVG wherever you can.",
  logos=[("/logo.svg", "logo.svg", "Vector logo", "SVG · scales to any size", "logo-svg"),
         ("/logo.png", "logo.png", "Logo, PNG", "PNG · 512 × 512 px", "logo-png"),
         ("/og-image.png", "og-image.png", "Social card", "PNG · 1200 × 630 px", "og")],
  dl="Download",
  shots_h="Screenshots", shots_p="Real screenshots of Light Browser 1.18.0 on Windows, dark theme.",
  shots=[("/img/hero.jpg", "/img/hero.webp", 1584, 992, "Light Browser 1.18.0 on Windows in dark mode. GitHub Trending is open in front, next to two AI agent tabs, Hacker News and MDN, marked with purple and blue bars.", "Main window with two AI agent tabs (purple and blue bars) next to the user's tabs.", "JPG 1584 × 992", "WebP"),
         ("/img/agents-poster.webp", None, 1280, 800, "Light Browser with GitHub Trending open. Agent tabs for Hacker News and web.dev sit in the tab strip under coloured bars.", "Tab strip with agent tabs marked by coloured bars; the toolbar shows the ad-block and tracker counters.", "WebP 1280 × 800", None)],
  brand_h="Using the name and logo",
  brand_do=["Write the name as <b>Light Browser</b>: two words, both capitalised. In Georgian text, keep the name in Latin letters.",
            "Write the maker as <b>404 Friends</b>.",
            "Use the logo files above as they are, on any background, with clear space around them of at least a quarter of the logo's width.",
            "Link to <a href=\"https://lightbrowser.net/\">lightbrowser.net</a> when you mention where to download it."],
  brand_dont=["Do not change the logo's colours, proportions or shape, add effects, or combine it with another mark.",
              "Do not use the name or logo in a way that suggests 404 Friends made, sponsors or endorses something it did not.",
              "Do not use the name or logo for another browser, a modified build or a download mirror. Permission to use the browser for free does not include the name and logo; see the <a href=\"{terms}\">terms of use</a>."],
  do_h="Please", dont_h="Please don't",
  contact_h="Press contact",
  contact_p=f'Write to <a href="mailto:{MAIL}?subject=Press">{MAIL}</a> with “Press” in the subject. We answer in English or Georgian, usually within a few working days.',
  about_h="About 404 Friends",
  about_p='404 Friends is a small independent software studio in Tbilisi, Georgia. <a href="{about}">More about us</a>.',
),
"ka": dict(
  title="Light Browser მედიისთვის | ლოგოები, სურათები, ფაქტები",
  desc="Light Browser-ის მედია-ნაკრები: აღწერები სამ ენაზე, ძირითადი ფაქტები, ლოგოები, ეკრანის სურათები და ბრენდის წესები მსუბუქი ბრაუზერისთვის.",
  kicker="მედიისთვის", h1="წერთ Light Browser-ზე?",
  lead="აღწერები, ფაქტები, ლოგოები და ეკრანის სურათები ერთ გვერდზე. ამ გვერდზე განთავსებული ყველა მასალის გამოყენება შეგიძლიათ Light Browser-ის შესახებ სტატიებში, მიმოხილვებსა და ვიდეოებში.",
  toc=[("pk-desc", "აღწერები"), ("pk-facts", "ძირითადი ფაქტები"), ("pk-logo", "ლოგოები"), ("pk-shots", "ეკრანის სურათები"), ("pk-brand", "სახელისა და ლოგოს გამოყენება"), ("pk-contact", "კონტაქტი მედიისთვის")],
  desc_h="აღწერები", short_h="მოკლე აღწერა", long_h="ვრცელი აღწერა", words="{n} სიტყვა",
  facts_h="ძირითადი ფაქტები",
  facts=[("სახელი", "Light Browser"),
         ("შემქმნელი", '404 Friends, დამოუკიდებელი სტუდია თბილისში · <a href="https://404friends.ge" target="_blank" rel="noopener">404friends.ge</a>'),
         ("ვებგვერდი", '<a href="https://lightbrowser.net/ka/">lightbrowser.net</a>'),
         ("პირველი ვერსია", "1.0.0, 2026 წლის 8 სექტემბერი"),
         ("მიმდინარე ვერსია", f'1.18.0, 2026 წლის 29 ნოემბერი (უფრო ახალი ვერსიებისთვის იხილეთ <a href="{href("releases/", "ka")}">ვერსიების გვერდი</a>)'),
         ("გამოშვებული ვერსიები", "55 საჯარო ვერსია GitHub-ზე"),
         ("პლატფორმები", "Windows 10 და Windows 11 (64-ბიტიანი); Linux (.deb პაკეტი და არქივი, Ubuntu 24.04-ისა და Debian 12-ისა და უფრო ახალი ვერსიებისთვის)"),
         ("ძრავი", "Windows-ზე Microsoft Edge WebView2 (Chromium), Linux-ზე WebKitGTK 6.0"),
         ("ზომა", "Windows-ის ინსტალერი 7.6 MB · Linux-ის პაკეტი 1 MB-ზე ნაკლები"),
         ("ფასი", "უფასო. ფასიანი ვერსია და საკუთარი რეკლამა არ არის"),
         ("ვერსიების ისტორია", f'საჯაროა <a href="{RELEASES}" target="_blank" rel="noopener">GitHub Releases-ზე</a>, ყოველ ფაილს SHA-256 საკონტროლო ჯამი ახლავს'),
         ("ტელემეტრია", "არ არის. ბრაუზერი გამოყენების სტატისტიკას არ აგზავნის"),
         ("მთავარი ფუნქციები", "ჩაშენებული რეკლამისა და ტრეკერების ბლოკერი (adblock-rust + EasyList), ტაბების დაძინება და მეხსიერების ლიმიტი, დაცვის შვიდი დონე, Tor ერთი დაწკაპებით, ბოლომდე დაშიფრული სინქრონიზაცია, AI აგენტების სესიები ჩაშენებული MCP სერვერით")],
  facts_note="მონაცემები 1.18.0 ვერსიას ეხება. ფაილის ზომა ვერსიიდან ვერსიამდე ოდნავ იცვლება.",
  logo_h="ლოგოები", logo_p="ლოგო თეთრი ელვაა ლურჯიდან ცისფერში გადასულ, მომრგვალებულ კვადრატზე. სადაც შესაძლებელია, SVG ვერსია გამოიყენეთ.",
  logos=[("/logo.svg", "logo.svg", "ვექტორული ლოგო", "SVG · ნებისმიერი ზომით", "logo-svg"),
         ("/logo.png", "logo.png", "ლოგო, PNG", "PNG · 512 × 512 პიქსელი", "logo-png"),
         ("/og-image.png", "og-image.png", "სოციალური ქსელების ბარათი", "PNG · 1200 × 630 პიქსელი", "og")],
  dl="ჩამოტვირთვა",
  shots_h="ეკრანის სურათები", shots_p="Light Browser 1.18.0-ის ნამდვილი ეკრანის სურათები Windows-ზე, მუქ თემაში.",
  shots=[("/img/hero.jpg", "/img/hero.webp", 1584, 992, "Light Browser 1.18.0 Windows-ზე, მუქ თემაში. წინ GitHub Trending-ის გვერდია, გვერდით კი ორი AI აგენტის ტაბი, Hacker News და MDN, მეწამული და ლურჯი ზოლით მონიშნული.", "მთავარი ფანჯარა: მომხმარებლის ტაბების გვერდით ორი AI აგენტის ტაბია (მეწამული და ლურჯი ზოლით).", "JPG 1584 × 992", "WebP"),
         ("/img/agents-poster.webp", None, 1280, 800, "Light Browser-ში GitHub Trending-ის გვერდია გახსნილი. ტაბების ზოლში ფერადი ზოლებით მონიშნული აგენტის ტაბებია: Hacker News და web.dev.", "ტაბების ზოლი ფერადი ზოლებით მონიშნული აგენტის ტაბებით; ხელსაწყოთა ზოლზე რეკლამისა და ტრეკერების მთვლელები ჩანს.", "WebP 1280 × 800", None)],
  brand_h="სახელისა და ლოგოს გამოყენება",
  brand_do=["დაწერეთ სახელი ასე: <b>Light Browser</b>, ორი სიტყვა, ორივე დიდი ასოთი. ქართულ ტექსტშიც სახელი ლათინური ასოებით დატოვეთ.",
            "შემქმნელის სახელი დაწერეთ ასე: <b>404 Friends</b>.",
            "ლოგოს ფაილები გამოიყენეთ ისე, როგორც არის, ნებისმიერ ფონზე; ლოგოს გარშემო დატოვეთ თავისუფალი სივრცე, მისი სიგანის მეოთხედზე არანაკლები.",
            "როცა ჩამოტვირთვის ადგილს ახსენებთ, მიუთითეთ <a href=\"https://lightbrowser.net/ka/\">lightbrowser.net</a>."],
  brand_dont=["არ შეცვალოთ ლოგოს ფერები, პროპორციები ან ფორმა, არ დაამატოთ ეფექტები და არ გააერთიანოთ ის სხვა ნიშანთან.",
              "არ გამოიყენოთ სახელი ან ლოგო ისე, რომ ჩანდეს, თითქოს 404 Friends-მა შექმნა, დააფინანსა ან მოიწონა ის, რაც არ შეუქმნია, არ დაუფინანსებია და არ მოუწონებია.",
              "არ გამოიყენოთ სახელი ან ლოგო სხვა ბრაუზერისთვის, შეცვლილი ვერსიისთვის ან ჩამოტვირთვის სარკისთვის. ბრაუზერის უფასოდ გამოყენების უფლება სახელსა და ლოგოზე არ ვრცელდება; იხილეთ <a href=\"{terms}\">გამოყენების პირობები</a>."],
  do_h="გთხოვთ", dont_h="გთხოვთ, ნუ",
  contact_h="კონტაქტი მედიისთვის",
  contact_p=f'მოგვწერეთ მისამართზე <a href="mailto:{MAIL}?subject=Press">{MAIL}</a>, თემაში მიუთითეთ „Press“. გიპასუხებთ ქართულად ან ინგლისურად, ჩვეულებრივ რამდენიმე სამუშაო დღეში.',
  about_h="404 Friends-ის შესახებ",
  about_p='404 Friends პატარა დამოუკიდებელი პროგრამული სტუდიაა თბილისში. <a href="{about}">მეტი ჩვენ შესახებ</a>.',
),
"ru": dict(
  title="Light Browser для прессы | Логотипы, скриншоты, факты",
  desc="Пресс-кит Light Browser: описания на трёх языках, ключевые факты, логотипы, скриншоты и правила бренда лёгкого браузера для Windows и Linux.",
  kicker="Для прессы", h1="Пишете о Light Browser?",
  lead="Описания, факты, логотипы и скриншоты собраны на одной странице. Все материалы отсюда можно использовать в статьях, обзорах и видео о Light Browser.",
  toc=[("pk-desc", "Описания"), ("pk-facts", "Ключевые факты"), ("pk-logo", "Логотипы"), ("pk-shots", "Скриншоты"), ("pk-brand", "Название и логотип"), ("pk-contact", "Контакт для прессы")],
  desc_h="Описания", short_h="Краткое описание", long_h="Подробное описание", words="слов: {n}",
  facts_h="Ключевые факты",
  facts=[("Название", "Light Browser"),
         ("Разработчик", '404 Friends, независимая студия из Тбилиси (Грузия) · <a href="https://404friends.ge" target="_blank" rel="noopener">404friends.ge</a>'),
         ("Сайт", '<a href="https://lightbrowser.net/ru/">lightbrowser.net</a>'),
         ("Первая версия", "1.0.0, 8 сентября 2026 года"),
         ("Текущая версия", f'1.18.0, 29 ноября 2026 года (более новые версии смотрите на <a href="{href("releases/", "ru")}">странице версий</a>)'),
         ("Выпущено версий", "55 публичных версий на GitHub"),
         ("Платформы", "Windows 10 и Windows 11 (64-бит); Linux (пакет .deb и архив, для Ubuntu 24.04 / Debian 12 и новее)"),
         ("Движок", "Microsoft Edge WebView2 (Chromium) в Windows, WebKitGTK 6.0 в Linux"),
         ("Размер", "Установщик для Windows 7,6 МБ · пакет для Linux меньше 1 МБ"),
         ("Цена", "Бесплатно, без платной версии и без собственной рекламы"),
         ("История версий", f'Публично на <a href="{RELEASES}" target="_blank" rel="noopener">GitHub Releases</a>, у каждого файла есть контрольная сумма SHA-256'),
         ("Телеметрия", "Нет, браузер не отправляет статистику использования"),
         ("Основные функции", "Встроенный блокировщик рекламы и трекеров (adblock-rust + EasyList), усыпление вкладок и лимит памяти, семь уровней приватности, Tor в один клик, синхронизация со сквозным шифрованием, сессии ИИ-агентов со встроенным MCP-сервером")],
  facts_note="Данные приведены для версии 1.18.0. Размер файлов немного меняется от версии к версии.",
  logo_h="Логотипы", logo_p="Логотип представляет собой белую молнию на скруглённом квадрате с переходом от синего к бирюзовому. По возможности используйте SVG.",
  logos=[("/logo.svg", "logo.svg", "Векторный логотип", "SVG · любой размер", "logo-svg"),
         ("/logo.png", "logo.png", "Логотип, PNG", "PNG · 512 × 512 пикс.", "logo-png"),
         ("/og-image.png", "og-image.png", "Карточка для соцсетей", "PNG · 1200 × 630 пикс.", "og")],
  dl="Скачать",
  shots_h="Скриншоты", shots_p="Настоящие скриншоты Light Browser 1.18.0 в Windows, тёмная тема.",
  shots=[("/img/hero.jpg", "/img/hero.webp", 1584, 992, "Light Browser 1.18.0 в Windows, тёмная тема. На переднем плане открыт GitHub Trending, рядом две вкладки ИИ-агентов, Hacker News и MDN, отмеченные фиолетовой и синей полосой.", "Главное окно: рядом с вкладками пользователя две вкладки ИИ-агентов (фиолетовая и синяя полосы).", "JPG 1584 × 992", "WebP"),
         ("/img/agents-poster.webp", None, 1280, 800, "Light Browser с открытым GitHub Trending. Вкладки агентов с Hacker News и web.dev стоят в панели вкладок под цветными полосами.", "Панель вкладок с вкладками агентов, отмеченными цветными полосами; на панели инструментов видны счётчики заблокированной рекламы и трекеров.", "WebP 1280 × 800", None)],
  brand_h="Название и логотип",
  brand_do=["Пишите название как <b>Light Browser</b>: два слова, оба с заглавной буквы. В русском тексте оставляйте название латиницей и не склоняйте его.",
            "Название разработчика пишите как <b>404 Friends</b>.",
            "Используйте файлы логотипа выше без изменений, на любом фоне, оставляя вокруг свободное поле не меньше четверти ширины логотипа.",
            "Когда указываете, где скачать браузер, ставьте ссылку на <a href=\"https://lightbrowser.net/ru/\">lightbrowser.net</a>."],
  brand_dont=["Не меняйте цвета, пропорции или форму логотипа, не добавляйте эффекты и не объединяйте его с другими знаками.",
              "Не используйте название или логотип так, будто 404 Friends создала, спонсирует или одобряет то, к чему она не имеет отношения.",
              "Не используйте название или логотип для другого браузера, модифицированной сборки или зеркала загрузки. Право бесплатно пользоваться браузером не распространяется на название и логотип; подробнее в <a href=\"{terms}\">условиях использования</a>."],
  do_h="Пожалуйста", dont_h="Пожалуйста, не надо",
  contact_h="Контакт для прессы",
  contact_p=f'Пишите на <a href="mailto:{MAIL}?subject=Press">{MAIL}</a> с темой «Press». Мы отвечаем на английском или грузинском, обычно в течение нескольких рабочих дней.',
  about_h="О 404 Friends",
  about_p='404 Friends является небольшой независимой студией разработки из Тбилиси (Грузия). <a href="{about}">Подробнее о нас</a>.',
),
}

LANG_NAME = {"en": "In English", "ka": "ქართულად", "ru": "На русском"}   # each label in its own language

def _desc_block(kind, lang, s):
    def body(l):
        if kind == "short":
            return f"<p>{SHORT[l]}</p>", len(SHORT[l].split())
        return "".join(f"<p>{p}</p>" for p in LONG[l]), sum(len(p.split()) for p in LONG[l])
    a, na = body(lang)
    w = s["words"]
    boxes = [f'          <div class="pk-text" lang="{lang}"><p class="pk-lang">{LANG_NAME[lang]} · {w.format(n=na)}</p>{a}</div>']
    for o in ("en", "ka", "ru"):   # the page language first, then the other two
        if o != lang:
            boxes.append(f'          <div class="pk-text" lang="{o}"><p class="pk-lang">{LANG_NAME[o]}</p>{body(o)[0]}</div>')
    return '        <div class="pk-pair">\n' + "\n".join(boxes) + '\n        </div>'

def page(lang):
    s = C[lang]
    terms, about = href("legal/terms/", lang), href("about/", lang)
    toc = "".join(f'<a href="#{i}">{t}</a>' for i, t in s["toc"])
    facts = "\n".join(f'            <tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in s["facts"])
    logos = "\n".join(f'''        <figure class="pk-asset">
          <div class="pk-prev pk-{cls}"><img src="{src}" alt="" loading="lazy" decoding="async"></div>
          <figcaption><b>{name}</b><span>{meta}</span>
            <a class="btn ghost" href="{src}" download="{fn}">{ICON["dl"]}<span>{s["dl"]} {fn}</span></a></figcaption>
        </figure>''' for src, fn, name, meta, cls in s["logos"])
    shots = []
    for jpg, webp, w, h, alt, cap, f1, f2 in s["shots"]:
        pic = (f'<picture><source type="image/webp" srcset="{webp}"><img src="{jpg}" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async"></picture>'
               if webp else f'<img src="{jpg}" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async">')
        links = f'<a href="{jpg}" download>{f1}</a>' + (f' · <a href="{webp}" download>{f2}</a>' if webp else "")
        shots.append(f'''        <figure class="shotfig">
          <div class="frame">{pic}</div>
          <figcaption>{cap} <span class="pk-files">{s["dl"]}: {links}</span></figcaption>
        </figure>''')
    do = "".join(f"<li>{x}</li>" for x in s["brand_do"])
    dont = "".join(f"<li>{x.format(terms=terms)}</li>" for x in s["brand_dont"])
    main = f'''{page_head(s["kicker"], s["h1"], s["lead"], f'      <nav class="toc" aria-label="{s["kicker"]}">{toc}</nav>')}
    <section class="block" id="pk-desc" aria-labelledby="pk-desc-h">
      <header class="sec-h"><h2 id="pk-desc-h">{s["desc_h"]}</h2></header>
      <h3 class="pk-sub">{s["short_h"]}</h3>
{_desc_block("short", lang, s)}
      <h3 class="pk-sub">{s["long_h"]}</h3>
{_desc_block("long", lang, s)}
    </section>

    <section class="block" id="pk-facts" aria-labelledby="pk-facts-h">
      <header class="sec-h"><h2 id="pk-facts-h">{s["facts_h"]}</h2></header>
      <div class="tbl-wrap">
        <table class="data pk-facts">
          <tbody>
{facts}
          </tbody>
        </table>
      </div>
      <p class="tbl-cap">{s["facts_note"]}</p>
    </section>

    <section class="block" id="pk-logo" aria-labelledby="pk-logo-h">
      <header class="sec-h"><h2 id="pk-logo-h">{s["logo_h"]}</h2><p class="intro">{s["logo_p"]}</p></header>
      <div class="pk-assets">
{logos}
      </div>
    </section>

    <section class="block" id="pk-shots" aria-labelledby="pk-shots-h">
      <header class="sec-h"><h2 id="pk-shots-h">{s["shots_h"]}</h2><p class="intro">{s["shots_p"]}</p></header>
      <div class="shots2">
{chr(10).join(shots)}
      </div>
    </section>

    <section class="block" id="pk-brand" aria-labelledby="pk-brand-h">
      <header class="sec-h"><h2 id="pk-brand-h">{s["brand_h"]}</h2></header>
      <div class="cards two">
        <div class="card pk-do"><h3>{ICON["check"]} {s["do_h"]}</h3><ul>{do}</ul></div>
        <div class="card pk-dont"><h3><span aria-hidden="true">×</span> {s["dont_h"]}</h3><ul>{dont}</ul></div>
      </div>
    </section>

    <section class="block" id="pk-contact" aria-labelledby="pk-contact-h">
      <div class="pk-contact">
        <div>
          <h2 id="pk-contact-h">{s["contact_h"]}</h2>
          <p>{s["contact_p"]}</p>
        </div>
        <div class="pk-boiler">
          <img src="/404friends.png" alt="" width="40" height="40">
          <div><h3>{s["about_h"]}</h3><p>{s["about_p"].format(about=about)}</p></div>
        </div>
      </div>
    </section>'''
    return dict(title=s["title"], desc=s["desc"], main=main, cls="sub")
