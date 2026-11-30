# /about/, /ka/about/ and /ru/about/: who makes Light Browser, why, what we commit to, how we work.
from core import ICON, REPO_URL, ISSUES, MAIL, href, page_head, cta_band

SLUG = "about/"
STUDIO = "https://404friends.ge"
SEC_ADV = REPO_URL + "/security/advisories/new"
RELEASES = REPO_URL + "/releases"

TODO = """    <!-- TODO owner: add the company details this page should carry once they can be published:
         - legal name and legal form of 404 Friends (e.g. LLC / individual entrepreneur) and the Georgian registry ID
         - registered or postal address in Tbilisi
         - names (and optionally photos and roles) of the people who build Light Browser
         - which license Light Browser is distributed under (github.com/ddatunashvili/light_browser holds releases + issues only,
           the source is private and no license is published; the installer says "MIT License" in AppCopyright).
           This page deliberately makes no open-source / license claim until that is settled. -->
"""

C = {
"en": dict(
  title="About Light Browser | Made by 404 Friends in Tbilisi",
  desc="Light Browser, a free lightweight browser for Windows and Linux, is made by 404 Friends in Tbilisi, Georgia. Who we are, what we promise, how to reach us.",
  kicker="About", h1="A small studio building a lighter browser.",
  lead="Light Browser is made by 404 Friends, an independent software studio in Tbilisi, Georgia. We wanted a browser that stays out of the way: small, quick to start, private by default and honest about what it does. So we built one.",
  why_k="Why we build it", why_h="Most browsers ship a whole engine. Your computer already has one.",
  why_p="Windows comes with Microsoft Edge WebView2, a Chromium engine that Windows keeps up to date. Linux distributions ship WebKitGTK. Light Browser is a small native shell on top of that engine, so the download is a few megabytes and the heavy part is shared with your system.",
  why=[("5.2 MB", "Use the engine you already have", "It bundles no Chromium and no Electron. The Windows installer is 5.2 MB, and engine security fixes reach you through WebView2 and your Linux distribution."),
       ("30 s", "Respect the machine", "Background tabs pause after 30 seconds and free their memory after about 10 minutes. The Performance page shows how we measure it."),
       ("0", "Say what we do", "The browser sends no usage statistics. Every request it makes on its own is listed in the privacy policy, with the reason.")],
  fund_k="Money and commitments", fund_h="Free, and not paid for by ads or your data.",
  fund_p="Light Browser is free to download and use, and the browser has no paid features. Advertising, search deals and your data do not fund it. Each commitment below describes how the code already works, and we will not change that quietly.",
  commits=[("We will not sell or rent your data.", "The browser has no telemetry, so there is no usage data to sell. Synced data reaches our server only as ciphertext we cannot read."),
           ("We will not take search deals that track you.", "Searches go straight to the engine you choose (Google, Bing, DuckDuckGo, Brave, Ecosia, Yandex or your own) with no partner or referral codes added."),
           ("We will not show ads of our own.", "The new-tab page has no sponsored tiles, suggestions are never sponsored, and the browser shows no promotions."),
           ("Nobody can pay to get through the ad blocker.", "There is no paid allowlist. The blocker treats every advertiser the same way."),
           ("Your passphrase stays yours.", "Sync is end-to-end encrypted with a passphrase that never leaves your device. If we change anything about what leaves your device, we will say so in the release notes and update the privacy policy first.")],
  oss_k="Public and accountable", oss_h="A public release history and issue tracker.",
  oss_p="Every release is published on GitHub with its SHA-256 checksums and release notes, and you can report bugs and request features in GitHub issues.",
  oss=[("Report a bug or ask for a feature", "Open an issue on GitHub. Steps to reproduce, the browser version from its About page and your Windows version or Linux distribution help most.", ISSUES, "Open an issue"),
       ("Report a security problem", "Please do not use public issues. Use GitHub's private vulnerability reporting or email us; our security policy explains what happens next.", "security/", "Security policy"),
       ("Check what you install", "Every installer has a .sha256 file next to it, and the built-in updater refuses any file whose checksum does not match.", RELEASES, "All releases")],
  work_k="How we work", work_h="Small releases, often, and tested before they ship.",
  work=[("8 Sep 2026", "first public release, version 1.0.0"),
        ("55", "public releases on GitHub so far"),
        ("6", "releases in November 2026, versions 1.13.0 to 1.18.0"),
        ("1 hour", "how often the browser checks for an update")],
  work_p=[
    "We ship a change when it is ready instead of on a fixed calendar, so some days bring several small releases. An automated release workflow builds each one for Windows and Linux and publishes it on GitHub with checksums. The updater installs it only after the checksum matches.",
    "Automated tests cover the parts where a mistake would hurt most: the sync encryption format (the Windows and Linux builds must open each other's data), the ad blocker, the updater's checksum check, the import helper, and the isolation between AI agent sessions, which checks that an agent cannot see or touch your tabs or another agent's tabs.",
    "Only the latest release is supported. Fixes go out in a new release, we do not backport them, and the browser updates itself."],
  contact_k="Contact", contact_h="Write to the right place.",
  contact_cols=("What it is about", "Where to write"),
  contact=[("General questions, partnerships, press", f'<a href="mailto:{MAIL}">{MAIL}</a>'),
           ("Bugs and feature requests", f'<a href="{ISSUES}" target="_blank" rel="noopener">GitHub issues</a>'),
           ("Security vulnerabilities", f'<a href="{SEC_ADV}" target="_blank" rel="noopener">Private report on GitHub</a> or <a href="mailto:{MAIL}">{MAIL}</a>'),
           ("Your data: sync account deletion, access requests", f'<a href="mailto:{MAIL}?subject=Privacy%20request">{MAIL}</a>, subject “Privacy request”, from the email address of the account'),
           ("Accessibility barriers", f'<a href="mailto:{MAIL}?subject=Accessibility">{MAIL}</a>, subject “Accessibility”')],
  contact_note="We are a small team and answer in English or Georgian, usually within a few working days.",
  ind_k="Independence", ind_h="Not affiliated with anyone whose technology we use.",
  ind_p=f"Light Browser is an independent product of 404 Friends. We are not affiliated with, sponsored by or endorsed by Microsoft, Google, Brave, the Tor Project, the EasyList authors or any other project whose open technology the browser builds on; their names appear on this site only to describe what Light Browser uses. More about the studio: <a href=\"{STUDIO}\" target=\"_blank\" rel=\"noopener\">404friends.ge</a>.",
  studio_cta="Visit 404friends.ge",
),
"ka": dict(
  title="Light Browser-ის შესახებ | 404 Friends, თბილისი",
  desc="Light Browser, უფასო და მსუბუქი ბრაუზერი Windows-ისა და Linux-ისთვის, თბილისში 404 Friends-ი ქმნის. ვინ ვართ, რას გპირდებით და როგორ დაგვიკავშირდეთ.",
  kicker="ჩვენ შესახებ", h1="პატარა სტუდია, რომელიც უფრო მსუბუქ ბრაუზერს ქმნის.",
  lead="Light Browser-ს ქმნის 404 Friends, დამოუკიდებელი პროგრამული სტუდია თბილისში. თავად გვინდოდა ბრაუზერი, რომელიც ხელს არ შეგიშლით: პატარა, სწრაფად გასაშვები, თავიდანვე დაცული და გულწრფელი იმაში, რასაც აკეთებს. ამიტომ შევქმენით.",
  why_k="რატომ ვქმნით", why_h="ბრაუზერების უმეტესობას საკუთარი ძრავი მოაქვს. თქვენს კომპიუტერს კი ის უკვე აქვს.",
  why_p="Windows-ს თან ახლავს Microsoft Edge WebView2, Chromium-ის ძრავი, რომელსაც თავად Windows აახლებს. Linux-ის დისტრიბუტივებში კი WebKitGTK-ია. Light Browser ამ ძრავზე აგებული პატარა ნატიური გარსია, ამიტომ ჩამოსატვირთი ფაილი რამდენიმე მეგაბაიტია, მძიმე ნაწილს კი სისტემა იზიარებს.",
  why=[("5.2 MB", "ძრავი, რომელიც უკვე გაქვთ", "მას არც Chromium მოყვება და არც Electron. Windows-ის ინსტალერი 5.2 მეგაბაიტია, ძრავის უსაფრთხოების განახლებებს კი WebView2 და თქვენი Linux-ის დისტრიბუტივი გაწვდით."),
       ("30 წმ", "კომპიუტერის რესურსის დაზოგვა", "ფონური ტაბი 30 წამში ჩერდება, დაახლოებით 10 წუთში კი მეხსიერებას ათავისუფლებს. როგორ ვზომავთ, „წარმადობის“ გვერდზე წერია."),
       ("0", "ვამბობთ, რასაც ვაკეთებთ", "ბრაუზერი გამოყენების სტატისტიკას არ აგზავნის. ყველა მოთხოვნა, რომელსაც ის საკუთარი ინიციატივით აგზავნის, მიზეზთან ერთად ჩამოთვლილია კონფიდენციალურობის პოლიტიკაში.")],
  fund_k="ფინანსები და ვალდებულებები", fund_h="უფასოა და მას არც რეკლამა აფინანსებს, არც თქვენი მონაცემები.",
  fund_p="Light Browser-ის ჩამოტვირთვა და გამოყენება უფასოა, ბრაუზერში ფასიანი ფუნქციები არ არის. მას არ აფინანსებს რეკლამა, საძიებო სისტემებთან გარიგება ან თქვენი მონაცემები. ქვემოთ ჩამოთვლილი თითოეული ვალდებულება აღწერს, როგორ მუშაობს კოდი უკვე დღეს, და ამას ჩუმად არ შევცვლით.",
  commits=[("თქვენს მონაცემებს არ გავყიდით და არ გავაქირავებთ.", "ბრაუზერს ტელემეტრია არ აქვს, ამიტომ გასაყიდი სტატისტიკა არ არსებობს. სინქრონიზებული მონაცემები ჩვენს სერვერამდე მხოლოდ დაშიფრული სახით აღწევს და მათ წაკითხვას ვერ ვახერხებთ."),
           ("არ დავდებთ საძიებო გარიგებებს, რომლებიც თქვენ გითვალთვალებთ.", "ძიება პირდაპირ თქვენ მიერ არჩეულ სისტემაში მიდის (Google, Bing, DuckDuckGo, Brave, Ecosia, Yandex ან საკუთარი), პარტნიორული ან სარეფერალო კოდების გარეშე."),
           ("საკუთარ რეკლამას არ ვაჩვენებთ.", "ახალ ტაბზე სპონსორებული ფილები არ არის, შეთავაზებები არასოდეს არის სპონსორებული და ბრაუზერი სარეკლამო შეტყობინებებს არ აჩვენებს."),
           ("რეკლამის ბლოკერს ფულით ვერავინ გაივლის.", "ფასიანი „თეთრი სია“ არ არსებობს. ბლოკერი ყველა რეკლამის განმთავსებელს ერთნაირად ეპყრობა."),
           ("თქვენი საიდუმლო ფრაზა მხოლოდ თქვენია.", "სინქრონიზაცია ბოლომდე დაშიფრულია ფრაზით, რომელიც თქვენს მოწყობილობას არ ტოვებს. თუ ოდესმე შეიცვლება ის, თუ რა გადის თქვენი მოწყობილობიდან, ჯერ ვერსიის აღწერაში ვიტყვით და კონფიდენციალურობის პოლიტიკას განვაახლებთ.")],
  oss_k="საჯარო და ანგარიშვალდებული", oss_h="ვერსიების საჯარო ისტორია და ხარვეზების სია.",
  oss_p="ყოველი ვერსია SHA-256 საკონტროლო ჯამებითა და ცვლილებების აღწერით GitHub-ზე ქვეყნდება. იქვე, GitHub issues-ში, შეგიძლიათ შეგვატყობინოთ ხარვეზი ან მოითხოვოთ ახალი ფუნქცია.",
  oss=[("შეგვატყობინეთ ხარვეზი ან მოგვწერეთ იდეა", "გახსენით issue GitHub-ზე. ყველაზე მეტად გვეხმარება ხარვეზის გამეორების ნაბიჯები, ბრაუზერის ვერსია (იხ. გვერდი „შესახებ“) და Windows-ის ვერსია ან Linux-ის დისტრიბუტივი.", ISSUES, "Issue-ს გახსნა"),
       ("შეგვატყობინეთ უსაფრთხოების პრობლემა", "გთხოვთ, ამისთვის საჯარო issue არ გამოიყენოთ. მოგვწერეთ GitHub-ის კონფიდენციალური შეტყობინებით ან ელფოსტით. რა ხდება შემდეგ, უსაფრთხოების პოლიტიკაში წერია.", "security/", "უსაფრთხოების პოლიტიკა"),
       ("შეამოწმეთ, რას აყენებთ", "ყოველ ინსტალერს გვერდით .sha256 ფაილი ახლავს, ჩაშენებული განახლების სისტემა კი არ დააყენებს ფაილს, რომლის საკონტროლო ჯამიც არ ემთხვევა.", RELEASES, "ყველა ვერსია")],
  work_k="როგორ ვმუშაობთ", work_h="ხშირი, პატარა ვერსიები, გამოშვებამდე შემოწმებული.",
  work=[("8 სექტ. 2026", "პირველი საჯარო ვერსია, 1.0.0"),
        ("55", "საჯარო ვერსია GitHub-ზე დღემდე"),
        ("6", "ვერსია 2026 წლის ნოემბერში, 1.13.0-დან 1.18.0-მდე"),
        ("1 საათი", "რა სიხშირით ამოწმებს ბრაუზერი განახლებას")],
  work_p=[
    "ცვლილებას მაშინ ვუშვებთ, როცა მზადაა, და არა წინასწარ დადგენილი გრაფიკით, ამიტომ ზოგ დღეს რამდენიმე პატარა ვერსია გამოდის. თითოეულს ავტომატური პროცესი აწყობს Windows-ისა და Linux-ისთვის და GitHub-ზე საკონტროლო ჯამებთან ერთად აქვეყნებს. განახლების სისტემა მას მხოლოდ მაშინ აყენებს, როცა ჯამი ემთხვევა.",
    "ავტომატური ტესტები ფარავს იმ ნაწილებს, სადაც შეცდომა ყველაზე ძვირი დაჯდებოდა: სინქრონიზაციის დაშიფვრის ფორმატს (Windows-ისა და Linux-ის ვერსიები ერთმანეთის მონაცემებს უნდა ხსნიდნენ), რეკლამის ბლოკერს, განახლების საკონტროლო ჯამის შემოწმებას, იმპორტის დამხმარე პროგრამას და AI აგენტების სესიების იზოლაციას. ბოლო ტესტი ამოწმებს, რომ აგენტი ვერც თქვენს ტაბებს ხედავს და ვერც სხვა აგენტისას.",
    "მხარდაჭერილია მხოლოდ უახლესი ვერსია. გასწორებები ახალი ვერსიით გამოდის, ძველ ვერსიებზე მათ არ ვამატებთ, ბრაუზერი კი თავად ახლდება."],
  contact_k="კონტაქტი", contact_h="მოგვწერეთ სწორ მისამართზე.",
  contact_cols=("საკითხი", "სად მოგვწეროთ"),
  contact=[("ზოგადი კითხვები, თანამშრომლობა, მედია", f'<a href="mailto:{MAIL}">{MAIL}</a>'),
           ("ხარვეზები და ახალი ფუნქციების თხოვნა", f'<a href="{ISSUES}" target="_blank" rel="noopener">GitHub issues</a>'),
           ("უსაფრთხოების სისუსტეები", f'<a href="{SEC_ADV}" target="_blank" rel="noopener">კონფიდენციალური შეტყობინება GitHub-ზე</a> ან <a href="mailto:{MAIL}">{MAIL}</a>'),
           ("თქვენი მონაცემები: ანგარიშის წაშლა, მონაცემებზე წვდომა", f'<a href="mailto:{MAIL}?subject=Privacy%20request">{MAIL}</a>, თემა „Privacy request“, ანგარიშის ელფოსტიდან'),
           ("ხელმისაწვდომობის ბარიერები", f'<a href="mailto:{MAIL}?subject=Accessibility">{MAIL}</a>, თემა „Accessibility“')],
  contact_note="პატარა გუნდი ვართ; გიპასუხებთ ქართულად ან ინგლისურად, ჩვეულებრივ რამდენიმე სამუშაო დღეში.",
  ind_k="დამოუკიდებლობა", ind_h="არავისთან ვართ აფილირებული, ვისი ტექნოლოგიითაც ვსარგებლობთ.",
  ind_p=f"Light Browser 404 Friends-ის დამოუკიდებელი პროდუქტია. ჩვენ არ ვართ დაკავშირებული Microsoft-თან, Google-თან, Brave-თან, Tor Project-თან, EasyList-ის ავტორებთან ან სხვა პროექტთან, რომლის ღია ტექნოლოგიასაც ბრაუზერი იყენებს; არც მათი სპონსორობით ან მხარდაჭერით ვმუშაობთ. მათი სახელები ამ საიტზე მხოლოდ იმის აღსაწერად გვხვდება, რას იყენებს Light Browser. სტუდიის შესახებ მეტი: <a href=\"{STUDIO}\" target=\"_blank\" rel=\"noopener\">404friends.ge</a>.",
  studio_cta="404friends.ge",
),
"ru": dict(
  title="О Light Browser | Браузер от 404 Friends из Тбилиси",
  desc="Light Browser, бесплатный лёгкий браузер для Windows и Linux, делает студия 404 Friends из Тбилиси. Кто мы, что обещаем и как с нами связаться.",
  kicker="О нас", h1="Небольшая студия, которая делает лёгкий браузер.",
  lead="Light Browser делает 404 Friends, независимая студия разработки из Тбилиси. Нам самим нужен был браузер, который не мешает: компактный, быстро запускается, приватный по умолчанию и честно говорит о том, что делает. Поэтому мы его написали.",
  why_k="Зачем мы его делаем", why_h="Большинство браузеров везут с собой целый движок. А на вашем компьютере он уже есть.",
  why_p="В Windows встроен Microsoft Edge WebView2, движок Chromium, который Windows обновляет сама. В дистрибутивах Linux есть WebKitGTK. Light Browser представляет собой небольшую нативную оболочку поверх этого движка, поэтому установщик весит несколько мегабайт, а самую тяжёлую часть браузер делит с системой.",
  why=[("5,2 МБ", "Движок, который у вас уже есть", "Внутри нет ни собственного Chromium, ни Electron. Установщик для Windows весит 5,2 МБ, а исправления безопасности движка приходят через WebView2 и ваш дистрибутив Linux."),
       ("30 с", "Бережно к компьютеру", "Фоновые вкладки засыпают через 30 секунд и освобождают память примерно через 10 минут. Как мы это измеряем, описано на странице «Производительность»."),
       ("0", "Говорим, что делаем", "Браузер не отправляет статистику использования. Каждый запрос, который он делает сам, перечислен в политике конфиденциальности вместе с причиной.")],
  fund_k="Деньги и обязательства", fund_h="Бесплатно, и платят за это не реклама и не ваши данные.",
  fund_p="Light Browser можно скачать и использовать бесплатно, платных функций в браузере нет. Его не финансируют реклама, сделки с поисковиками или ваши данные. Каждое обязательство ниже описывает, как код работает уже сейчас, и втихую мы это не изменим.",
  commits=[("Мы не продаём и не сдаём в аренду ваши данные.", "В браузере нет телеметрии, поэтому продавать попросту нечего. Синхронизированные данные попадают на наш сервер только в зашифрованном виде, и прочитать их мы не можем."),
           ("Мы не заключаем поисковых сделок, которые следят за вами.", "Запросы уходят напрямую в выбранную вами поисковую систему (Google, Bing, DuckDuckGo, Brave, Ecosia, Yandex или свою), без партнёрских и реферальных кодов."),
           ("Мы не показываем собственную рекламу.", "На новой вкладке нет спонсорских плиток, подсказки никогда не бывают спонсорскими, и браузер не показывает промоакций."),
           ("Обойти блокировщик рекламы за деньги нельзя.", "Платного белого списка нет. Блокировщик относится ко всем рекламодателям одинаково."),
           ("Ваша парольная фраза остаётся только у вас.", "Синхронизация защищена сквозным шифрованием с парольной фразой, которая не покидает ваше устройство. Если мы изменим что-либо в том, какие данные уходят с устройства, мы заранее сообщим об этом в описании версии и обновим политику конфиденциальности.")],
  oss_k="Открыто и подотчётно", oss_h="Публичная история версий и трекер ошибок.",
  oss_p="Каждая версия публикуется на GitHub вместе с контрольными суммами SHA-256 и описанием изменений. Там же, в GitHub issues, можно сообщить об ошибке или предложить новую функцию.",
  oss=[("Сообщить об ошибке или предложить функцию", "Создайте issue на GitHub. Больше всего помогают шаги для воспроизведения, версия браузера со страницы «О программе» и версия Windows или дистрибутив Linux.", ISSUES, "Создать issue"),
       ("Сообщить о проблеме безопасности", "Пожалуйста, не используйте для этого публичные issues. Отправьте закрытый отчёт через GitHub или напишите нам на почту. Что происходит дальше, описано в нашей политике безопасности.", "security/", "Политика безопасности"),
       ("Проверить, что вы устанавливаете", "Рядом с каждым установщиком лежит файл .sha256, а встроенный модуль обновления отклоняет любой файл, контрольная сумма которого не совпадает.", RELEASES, "Все версии")],
  work_k="Как мы работаем", work_h="Небольшие версии, часто и с проверкой перед выпуском.",
  work=[("8 сент. 2026", "первая публичная версия, 1.0.0"),
        ("55", "публичных версий на GitHub на сегодня"),
        ("6", "версий в ноябре 2026 года, с 1.13.0 по 1.18.0"),
        ("1 час", "как часто браузер проверяет обновления")],
  work_p=[
    "Мы выпускаем изменение, когда оно готово, а не по фиксированному графику, поэтому иногда за день выходит несколько небольших версий. Каждую собирает автоматический процесс сборки для Windows и Linux и публикует на GitHub с контрольными суммами. Модуль обновления устанавливает её, только если контрольная сумма совпала.",
    "Автоматические тесты покрывают те части, где ошибка обошлась бы дороже всего: формат шифрования синхронизации (версии для Windows и Linux должны открывать данные друг друга), блокировщик рекламы, проверку контрольной суммы при обновлении, помощник импорта и изоляцию сессий ИИ-агентов. Последний тест проверяет, что агент не может ни видеть, ни трогать ваши вкладки или вкладки другого агента.",
    "Поддерживается только последняя версия. Исправления выходят в новой версии, в старые мы их не переносим, а браузер обновляется сам."],
  contact_k="Контакты", contact_h="Напишите по нужному адресу.",
  contact_cols=("Тема обращения", "Куда писать"),
  contact=[("Общие вопросы, сотрудничество, пресса", f'<a href="mailto:{MAIL}">{MAIL}</a>'),
           ("Ошибки и предложения функций", f'<a href="{ISSUES}" target="_blank" rel="noopener">GitHub issues</a>'),
           ("Уязвимости", f'<a href="{SEC_ADV}" target="_blank" rel="noopener">Закрытый отчёт на GitHub</a> или <a href="mailto:{MAIL}">{MAIL}</a>'),
           ("Ваши данные: удаление аккаунта синхронизации, запрос доступа", f'<a href="mailto:{MAIL}?subject=Privacy%20request">{MAIL}</a>, тема «Privacy request», с адреса, к которому привязан аккаунт'),
           ("Барьеры доступности", f'<a href="mailto:{MAIL}?subject=Accessibility">{MAIL}</a>, тема «Accessibility»')],
  contact_note="Мы небольшая команда и отвечаем на английском или грузинском, обычно в течение нескольких рабочих дней.",
  ind_k="Независимость", ind_h="Мы не связаны с теми, чьи технологии используем.",
  ind_p=f"Light Browser является независимым продуктом 404 Friends. Мы не аффилированы с Microsoft, Google, Brave, Tor Project, авторами EasyList или другими проектами, на открытых технологиях которых построен браузер, и не получаем от них спонсорской поддержки или одобрения. Их названия упоминаются на сайте только для того, чтобы описать, что использует Light Browser. Подробнее о студии: <a href=\"{STUDIO}\" target=\"_blank\" rel=\"noopener\">404friends.ge</a>.",
  studio_cta="Сайт 404friends.ge",
),
}

def _link(u, lang):
    return (u, ' target="_blank" rel="noopener"') if u.startswith("http") else (href(u, lang), "")

def page(lang):
    s = C[lang]
    why = "\n".join(f'''        <div class="card ab-why">
          <b class="ab-num">{n}</b>
          <h3>{h}</h3><p>{p}</p>
        </div>''' for n, h, p in s["why"])
    commits = "\n".join(f'        <li><b>{h}</b> <span>{p}</span></li>' for h, p in s["commits"])
    oss = []
    for h, p, u, m in s["oss"]:
        url, ext = _link(u, lang)
        oss.append(f'''        <div class="tcard">
          <h3>{h}</h3><p>{p}</p>
          <a href="{url}"{ext}>{m} {ICON["arrow"]}</a>
        </div>''')
    work = "\n".join(f'        <li><b>{v}</b><span>{t}</span></li>' for v, t in s["work"])
    work_p = "\n".join(f"        <p>{p}</p>" for p in s["work_p"])
    rows = "\n".join(f'            <tr><td>{a}</td><td>{b}</td></tr>' for a, b in s["contact"])
    main = f'''{page_head(s["kicker"], s["h1"], s["lead"], f'      <div class="hero-cta"><a class="btn ghost" href="{STUDIO}" target="_blank" rel="noopener"><img src="/404friends.png" alt="" width="20" height="20" class="ab-logo">{s["studio_cta"]}</a></div>')}
{TODO}
    <section class="block" aria-labelledby="ab-why">
      <header class="sec-h"><p class="kicker">{s["why_k"]}</p><h2 id="ab-why">{s["why_h"]}</h2><p class="intro">{s["why_p"]}</p></header>
      <div class="cards">
{why}
      </div>
    </section>

    <section class="block" aria-labelledby="ab-fund">
      <header class="sec-h"><p class="kicker">{s["fund_k"]}</p><h2 id="ab-fund">{s["fund_h"]}</h2><p class="intro">{s["fund_p"]}</p></header>
      <ol class="ab-commits">
{commits}
      </ol>
    </section>

    <section class="block" aria-labelledby="ab-oss">
      <header class="sec-h"><p class="kicker">{s["oss_k"]}</p><h2 id="ab-oss">{s["oss_h"]}</h2><p class="intro">{s["oss_p"]}</p></header>
      <div class="tgrid ab-three">
{"".join(chr(10) + o for o in oss)}
      </div>
    </section>

    <section class="block ab-work" aria-labelledby="ab-work">
      <header class="sec-h"><p class="kicker">{s["work_k"]}</p><h2 id="ab-work">{s["work_h"]}</h2></header>
      <ul class="ab-stats">
{work}
      </ul>
      <div class="ab-text">
{work_p}
      </div>
    </section>

    <section class="block" aria-labelledby="ab-contact" id="contact">
      <header class="sec-h"><p class="kicker">{s["contact_k"]}</p><h2 id="ab-contact">{s["contact_h"]}</h2></header>
      <div class="tbl-wrap">
        <table class="data ab-contact">
          <thead><tr><th scope="col">{s["contact_cols"][0]}</th><th scope="col">{s["contact_cols"][1]}</th></tr></thead>
          <tbody>
{rows}
          </tbody>
        </table>
      </div>
      <p class="tbl-cap">{s["contact_note"]}</p>
    </section>

    <section class="block" aria-labelledby="ab-ind">
      <div class="ab-ind">
        <img src="/404friends.png" alt="404 Friends" width="64" height="64">
        <div>
          <p class="kicker">{s["ind_k"]}</p>
          <h2 id="ab-ind">{s["ind_h"]}</h2>
          <p>{s["ind_p"]}</p>
        </div>
      </div>
    </section>

{cta_band(lang)}'''
    return dict(title=s["title"], desc=s["desc"], main=main, cls="sub")
