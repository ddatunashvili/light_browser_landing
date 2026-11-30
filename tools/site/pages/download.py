# /download/: every build, system requirements, checksums, install guide, updates.
# app.js fills the live release data into: version, details, download, portable, deb,
# tgz, linux-details, checksum, checksum-wrap, hero-dl, hero-meta. The small inline
# script below adds the rest (portable/tarball sizes, Linux file names and checksums).
from core import ICON, GH, REPO_URL, ISSUES, MAIL, href, page_head

SLUG = "download/"
ADV = "https://github.com/ddatunashvili/light_browser/security/advisories/new"
RELS = REPO_URL + "/releases"
SETUP, PORT = GH + "/download/LightBrowser-Setup.exe", GH + "/download/LightBrowser.exe"

C = {
"en": dict(
  title="Download Light Browser | Free browser for Windows and Linux",
  desc="Download Light Browser, a free 5 MB browser with a built-in ad blocker, for Windows 10 and 11 (installer or portable .exe) or Linux (.deb or tarball).",
  kicker="Download", h1="Download Light Browser",
  lead="Free for Windows 10, Windows 11 and Linux. The installer is about 5 MB, because the web engine is already part of your system.",
  cta="Download for Windows", cta_linux="Download for Linux (.deb)", cta2="All builds", meta="Windows 10 / 11 · 64-bit",
  latest="latest", notes="Release notes",
  os_note="Light Browser runs on Windows and Linux only. There is no macOS or mobile version yet.",
  b_k="Every build", b_h="Choose a file",
  b_p="All four files come from the same release on GitHub. If you are not sure which one you need, take the Windows installer.",
  rec="Recommended", sum="Checksum (.sha256)",
  builds=[
    ("win", "Windows installer", "LightBrowser-Setup.exe", "file-setup",
     "Installs for your user account without admin rights, adds the WebView2 Runtime if it is missing, and keeps itself up to date.",
     "download", SETUP, "Download installer", "details", "64-bit", "checksum", GH + "/download/LightBrowser-Setup.exe.sha256", True),
    ("win", "Windows portable", "LightBrowser.exe", "file-portable",
     "One file and nothing to install. Run it from any folder or a USB stick. It needs WebView2, which Windows 10 and 11 normally already have, and it does not update itself.",
     "portable", PORT, "Download portable .exe", "portable-meta", "64-bit · no install", "sha-portable", GH + "/download/LightBrowser.exe.sha256", False),
    ("tux", "Linux .deb", "lightbrowser_&lt;version&gt;_amd64.deb", "file-deb",
     "For Ubuntu 24.04 and newer and other Debian-based systems. apt installs GTK 4 and WebKitGTK along with it.",
     "deb", GH, "Download .deb", "linux-details", "amd64", "sha-deb", GH, False),
    ("tux", "Linux tarball", "lightbrowser-&lt;version&gt;-Linux.tar.gz", "file-tgz",
     "For other 64-bit distributions. Unpack it and run it. Your system needs GTK 4.10+, libadwaita 1.4+ and WebKitGTK 6.0.",
     "tgz", GH, "Download tarball", "tgz-meta", "amd64", "sha-tgz", GH, False),
  ],
  fallback=f'Download didn’t start? Get the files straight from <a href="{GH}" target="_blank" rel="noopener">GitHub Releases</a>. Older versions are all on the <a href="%REL%">release notes</a> page.',
  r_k="Requirements", r_h="System requirements",
  r_cols=("", "Windows", "Linux"),
  r_rows=[
    ("Operating system", "Windows 10 version 1809 or newer, or Windows 11",
     "Ubuntu 24.04 LTS or newer, Debian 13 or newer, or another distribution with the libraries below"),
    ("Processor", "64-bit x86 (x64)", "64-bit x86 (amd64)"),
    ("Memory", "4 GB or more recommended. One tab takes about 110 MB, ten busy tabs about 750 MB.", "4 GB or more recommended"),
    ("Disk space", "About 10 MB for the browser, plus up to 256 MB of cache", "Under 10 MB for the browser, plus cache"),
    ("Web engine", "Microsoft Edge WebView2 Runtime. It is built into Windows 11 and updated Windows 10. If it is missing, the installer downloads it from Microsoft (internet needed). The portable .exe cannot add it.",
     "WebKitGTK 6.0, GTK 4.10+, libadwaita 1.4+, libcurl, OpenSSL 3 and libsecret. apt installs them with the .deb."),
    ("Not supported", "macOS, 32-bit Windows, phones and tablets", "ARM (arm64) processors"),
  ],
  r_cap='Memory figures come from our benchmark on Windows 11 with ad blocking on. <a href="%PERF%">How we measured</a>.',
  v_k="Verify", v_h="Verify your download",
  v_p="Every file has a matching <code>.sha256</code> file in the same release. If the checksum you compute matches it, your file is exactly the one we published.",
  v_cols=("File", "Checksum file"),
  v_win="Windows (PowerShell)", v_lin="Linux (terminal)",
  v_win_code='cd $HOME\\Downloads\n(Get-FileHash .\\LightBrowser-Setup.exe -Algorithm SHA256).Hash -eq (Get-Content .\\LightBrowser-Setup.exe.sha256).Split(" ")[0]\n# prints True when the file is intact',
  v_lin_code="cd ~/Downloads\nsha256sum -c lightbrowser_*_amd64.deb.sha256\n# prints OK when the file is intact",
  v_win_note="For the portable build, put <code>LightBrowser.exe</code> in both places.",
  v_lin_note="For the tarball, use <code>lightbrowser-*-Linux.tar.gz.sha256</code>. Keep the file and its <code>.sha256</code> in the same folder.",
  v_notes=["The built-in updater runs this same check on every update and deletes any file that does not match.",
           "A checksum proves the file was not damaged or swapped after we published it on GitHub. It is not a code signature."],
  i_k="Install", i_h="Install in three steps",
  steps=[("Download", "Use the button at the top of this page. The Windows installer is about 5 MB."),
         ("Run LightBrowser-Setup.exe", "It installs for your account only, so Windows does not ask for admin rights. If WebView2 is missing, the installer gets it from Microsoft first."),
         ("Make it yours", "The welcome page lets you pick a theme, a memory limit and a search engine, import from your old browser and make Light Browser your default.")],
  ss_h="About the “Windows protected your PC” screen",
  ss_p=["Light Browser releases are not code-signed yet. Because of that, the first time you run a freshly downloaded installer, Microsoft Defender SmartScreen may show a blue <b>Windows protected your PC</b> screen that names an <b>Unknown publisher</b>.",
        "Click <b>More info</b>, check that the app is <code>LightBrowser-Setup.exe</code>, then click <b>Run anyway</b>. To check the file first, <a href=\"#verify\">verify the checksum</a>."],
  lx_h="On Linux",
  lx_p="Install the .deb from the folder you downloaded it to:",
  lx_code="sudo apt install ./lightbrowser_*_amd64.deb",
  lx_p2="Light Browser then shows up in your app menu, or start it with <code>lightbrowser</code>. With the tarball, unpack it (<code>tar -xzf</code>) and run the <code>lightbrowser</code> program inside.",
  u_k="Updates", u_h="Updates install themselves",
  upd=[("Windows installer", "Checks GitHub about 15 seconds after launch and then every hour. A new version downloads in the background and must match its SHA-256 checksum. It installs when you step away from the PC (never while media plays, a download runs or a form has unsaved text), when you close the browser, or when you choose <b>⋮ → Restart to update</b>. To be asked first, turn off automatic updates in <b>Settings → Updates</b>."),
       ("Portable .exe", "Never replaces itself. Download the new <code>LightBrowser.exe</code> here and swap it for the old one."),
       ("Linux", "Shows a notice when a new version is out. Install the new .deb with the same <code>apt</code> command."),
       ("Ad filters", "Update separately, without a new browser version: every 6 hours on Windows and once a day on Linux.")],
  u_more="Release notes and update details",
  s_k="More", s_cards=[
    ("Source code", f"The public GitHub repository holds the releases, checksums and issue tracker. The code itself is developed in a private repository for now, so there is no public build-from-source guide yet.", REPO_URL, "Repository on GitHub"),
    ("Something not working?", "Help &amp; FAQ has quick fixes for most problems. If yours is not there, tell us on GitHub and include your version number.", "help/", "Help &amp; FAQ")],
),
"ka": dict(
  title="Light Browser-ის ჩამოტვირთვა | ბრაუზერი Windows-ისა და Linux-ისთვის",
  desc="ჩამოტვირთეთ Light Browser, უფასო 5-მეგაბაიტიანი ბრაუზერი ჩაშენებული რეკლამის ბლოკერით, Windows 10-ისა და 11-ისთვის ან Linux-ისთვის (.deb ან არქივი).",
  kicker="ჩამოტვირთვა", h1="ჩამოტვირთეთ Light Browser",
  lead="უფასოა Windows 10-ის, Windows 11-ისა და Linux-ისთვის. ინსტალერი სულ 5 მეგაბაიტია, რადგან ვებ-ძრავი თქვენს სისტემაში უკვე არის.",
  cta="ჩამოტვირთვა Windows-ისთვის", cta_linux="ჩამოტვირთვა Linux-ისთვის (.deb)", cta2="ყველა ფაილი", meta="Windows 10 / 11 · 64-bit",
  latest="უახლესი", notes="რა შეიცვალა",
  os_note="Light Browser ჯერჯერობით მხოლოდ Windows-სა და Linux-ზე მუშაობს. macOS-ისა და მობილურის ვერსია ჯერ არ არსებობს.",
  b_k="ყველა ვერსია", b_h="აირჩიეთ ფაილი",
  b_p="ოთხივე ფაილი GitHub-ზე ერთი და იმავე გამოშვებიდანაა. თუ არ იცით, რომელი გჭირდებათ, აიღეთ Windows-ის ინსტალერი.",
  rec="გირჩევთ", sum="საკონტროლო ჯამი (.sha256)",
  builds=[
    ("win", "Windows-ის ინსტალერი", "LightBrowser-Setup.exe", "file-setup",
     "თქვენს ანგარიშზე დგება ადმინისტრატორის უფლებების გარეშე, საჭიროებისას WebView2-საც აყენებს და შემდეგ თავად ახლდება.",
     "download", SETUP, "ინსტალერის ჩამოტვირთვა", "details", "64-bit", "checksum", GH + "/download/LightBrowser-Setup.exe.sha256", True),
    ("win", "Windows-ის პორტატული ვერსია", "LightBrowser.exe", "file-portable",
     "ერთი ფაილი, ინსტალაციის გარეშე. გაუშვით ნებისმიერი საქაღალდიდან ან ფლეშკიდან. სჭირდება WebView2, რომელიც Windows 10-სა და 11-ში ჩვეულებრივ უკვე არის. თავად არ ახლდება.",
     "portable", PORT, "პორტატული .exe", "portable-meta", "64-bit · ინსტალაციის გარეშე", "sha-portable", GH + "/download/LightBrowser.exe.sha256", False),
    ("tux", "Linux .deb", "lightbrowser_&lt;ვერსია&gt;_amd64.deb", "file-deb",
     "Ubuntu 24.04-ისა და უფრო ახალი, Debian-ზე დაფუძნებული სისტემებისთვის. GTK 4-სა და WebKitGTK-ს apt თავად დააყენებს.",
     "deb", GH, ".deb-ის ჩამოტვირთვა", "linux-details", "amd64", "sha-deb", GH, False),
    ("tux", "Linux-ის არქივი", "lightbrowser-&lt;ვერსია&gt;-Linux.tar.gz", "file-tgz",
     "სხვა 64-ბიტიანი დისტრიბუტივებისთვის. გახსენით არქივი და გაუშვით. სისტემაში უნდა იყოს GTK 4.10+, libadwaita 1.4+ და WebKitGTK 6.0.",
     "tgz", GH, "არქივის ჩამოტვირთვა", "tgz-meta", "amd64", "sha-tgz", GH, False),
  ],
  fallback=f'ჩამოტვირთვა არ დაიწყო? ფაილები პირდაპირ <a href="{GH}" target="_blank" rel="noopener">GitHub-იდან</a> აიღეთ. ძველი ვერსია გჭირდებათ? ყველა მათგანი <a href="%REL%">ვერსიების გვერდზეა</a>.',
  r_k="მოთხოვნები", r_h="სისტემური მოთხოვნები",
  r_cols=("", "Windows", "Linux"),
  r_rows=[
    ("ოპერაციული სისტემა", "Windows 10 (ვერსია 1809 ან უფრო ახალი) ან Windows 11",
     "Ubuntu 24.04 LTS ან უფრო ახალი, Debian 13 ან უფრო ახალი, ან ნებისმიერი დისტრიბუტივი ქვემოთ ჩამოთვლილი ბიბლიოთეკებით"),
    ("პროცესორი", "64-ბიტიანი x86 (x64)", "64-ბიტიანი x86 (amd64)"),
    ("ოპერატიული მეხსიერება", "სასურველია 4 GB ან მეტი. ერთ ტაბს დაახლოებით 110 MB სჭირდება, ათ აქტიურ ტაბს დაახლოებით 750 MB.", "სასურველია 4 GB ან მეტი"),
    ("ადგილი დისკზე", "ბრაუზერს დაახლოებით 10 MB, ქეშს კიდევ 256 MB-მდე", "ბრაუზერს 10 MB-ზე ნაკლები, პლუს ქეში"),
    ("ვებ-ძრავი", "Microsoft Edge WebView2 Runtime. Windows 11-ში და განახლებულ Windows 10-ში უკვე არის. თუ აკლია, ინსტალერი მას Microsoft-იდან ჩამოტვირთავს (ინტერნეტი დაგჭირდებათ). პორტატული ვერსია ამას ვერ აკეთებს.",
     "WebKitGTK 6.0, GTK 4.10+, libadwaita 1.4+, libcurl, OpenSSL 3 და libsecret. .deb-ის დაყენებისას apt ყველაფერს თავად დააყენებს."),
    ("არ არის მხარდაჭერილი", "macOS, 32-ბიტიანი Windows, ტელეფონები და პლანშეტები", "ARM (arm64) პროცესორები"),
  ],
  r_cap='მეხსიერების მონაცემები ჩვენი გაზომვებიდანაა: Windows 11, ჩართული რეკლამის ბლოკერით. <a href="%PERF%">როგორ ვზომავდით</a>.',
  v_k="შემოწმება", v_h="შეამოწმეთ ჩამოტვირთული ფაილი",
  v_p="ყოველ ფაილს იმავე გამოშვებაში თავისი <code>.sha256</code> ფაილი ახლავს. თუ თქვენ მიერ გამოთვლილი ჯამი მას ემთხვევა, ფაილი ზუსტად ისეთია, როგორიც გამოვაქვეყნეთ.",
  v_cols=("ფაილი", "საკონტროლო ჯამი"),
  v_win="Windows (PowerShell)", v_lin="Linux (ტერმინალი)",
  v_win_code='cd $HOME\\Downloads\n(Get-FileHash .\\LightBrowser-Setup.exe -Algorithm SHA256).Hash -eq (Get-Content .\\LightBrowser-Setup.exe.sha256).Split(" ")[0]\n# True ნიშნავს, რომ ფაილი უცვლელია',
  v_lin_code="cd ~/Downloads\nsha256sum -c lightbrowser_*_amd64.deb.sha256\n# OK ნიშნავს, რომ ფაილი უცვლელია",
  v_win_note="პორტატული ვერსიისთვის ორივე ადგილას ჩაწერეთ <code>LightBrowser.exe</code>.",
  v_lin_note="არქივისთვის გამოიყენეთ <code>lightbrowser-*-Linux.tar.gz.sha256</code>. ფაილი და მისი <code>.sha256</code> ერთ საქაღალდეში უნდა იყოს.",
  v_notes=["ჩაშენებული განახლების სისტემა ყოველი განახლებისას იმავე შემოწმებას აკეთებს და შეუსაბამო ფაილს შლის.",
           "საკონტროლო ჯამი ადასტურებს, რომ GitHub-ზე გამოქვეყნების შემდეგ ფაილი არ დაზიანებულა და არავის შეუცვლია. ციფრული ხელმოწერა ეს არ არის."],
  i_k="დაყენება", i_h="დაყენება სამ ნაბიჯად",
  steps=[("ჩამოტვირთეთ", "გამოიყენეთ ღილაკი ამ გვერდის თავში. Windows-ის ინსტალერი დაახლოებით 5 მეგაბაიტია."),
         ("გაუშვით LightBrowser-Setup.exe", "ბრაუზერი მხოლოდ თქვენს ანგარიშზე დგება, ამიტომ Windows ადმინისტრატორის უფლებებს არ მოითხოვს. თუ WebView2 აკლია, ინსტალერი ჯერ მას ჩამოტვირთავს Microsoft-იდან."),
         ("მოირგეთ", "მისასალმებელ გვერდზე აირჩევთ თემას, მეხსიერების ლიმიტსა და საძიებო სისტემას, გადმოიტანთ მონაცემებს ძველი ბრაუზერიდან და, თუ გსურთ, Light Browser-ს მთავარ ბრაუზერად დააყენებთ.")],
  ss_h="რატომ ჩნდება ფანჯარა „Windows protected your PC“",
  ss_p=["Light Browser-ის ვერსიებს ჯერ ციფრული ხელმოწერა (code signing) არ აქვს. ამიტომ ახლად ჩამოტვირთული ინსტალერის პირველად გაშვებისას Microsoft Defender SmartScreen-მა შეიძლება ლურჯი ფანჯარა აჩვენოს წარწერით <b>Windows protected your PC</b>, გამომცემლის ადგილას კი <b>Unknown publisher</b> ეწეროს.",
        "დააჭირეთ <b>More info</b>-ს, დარწმუნდით, რომ ფაილი <code>LightBrowser-Setup.exe</code>-ია, და აირჩიეთ <b>Run anyway</b>. თუ ჯერ შემოწმება გირჩევნიათ, <a href=\"#verify\">შეადარეთ საკონტროლო ჯამი</a>."],
  lx_h="Linux-ზე",
  lx_p="გახსენით ტერმინალი იმ საქაღალდეში, სადაც .deb ჩამოიტვირთა, და გაუშვით:",
  lx_code="sudo apt install ./lightbrowser_*_amd64.deb",
  lx_p2="ამის შემდეგ Light Browser აპების მენიუში გამოჩნდება, ან გაუშვით ბრძანებით <code>lightbrowser</code>. არქივის შემთხვევაში გახსენით ის (<code>tar -xzf</code>) და გაუშვით შიგნით არსებული <code>lightbrowser</code> პროგრამა.",
  u_k="განახლებები", u_h="განახლებები თავისით ყენდება",
  upd=[("Windows-ის ინსტალერი", "გაშვებიდან დაახლოებით 15 წამში, შემდეგ კი ყოველ საათში ამოწმებს GitHub-ს. ახალი ვერსია ფონურად ჩამოიტვირთება და SHA-256 ჯამს უნდა ემთხვეოდეს. დგება მაშინ, როცა კომპიუტერს მოშორდებით (ოღონდ არასოდეს ვიდეოს ან მუსიკის დაკვრისას, ჩამოტვირთვის მიმდინარეობისას ან შეუნახავი ფორმის დროს), ბრაუზერის დახურვისას, ან როცა აირჩევთ <b>⋮ → Restart to update</b>. თუ გირჩევნიათ, ჯერ გკითხოთ, გამორთეთ ავტომატური განახლება: <b>Settings → Updates</b>."),
       ("პორტატული .exe", "საკუთარ თავს არ ანაცვლებს. ჩამოტვირთეთ აქედან ახალი <code>LightBrowser.exe</code> და ძველი ჩაანაცვლეთ."),
       ("Linux", "ახალი ვერსიის გამოსვლისას შეტყობინებას გაჩვენებთ. ახალი .deb იმავე <code>apt</code> ბრძანებით დააყენეთ."),
       ("რეკლამის ფილტრები", "ბრაუზერის ვერსიისგან დამოუკიდებლად ახლდება: Windows-ზე ყოველ 6 საათში, Linux-ზე დღეში ერთხელ.")],
  u_more="ვერსიები და განახლების დეტალები",
  s_k="კიდევ", s_cards=[
    ("საწყისი კოდი", "GitHub-ის საჯარო რეპოზიტორიაში ინახება ვერსიები, საკონტროლო ჯამები და ხარვეზების სია. თავად კოდი ჯერჯერობით დახურულ რეპოზიტორიაში იწერება, ამიტომ წყაროდან აწყობის საჯარო ინსტრუქცია ჯერ არ გვაქვს.", REPO_URL, "რეპოზიტორია GitHub-ზე"),
    ("რამე არ მუშაობს?", "პრობლემების უმეტესობას დახმარების გვერდზე სწრაფი გამოსავალი აქვს. თუ თქვენსას არა, მოგვწერეთ GitHub-ზე და მიუთითეთ ვერსიის ნომერი.", "help/", "დახმარება და კითხვები")],
),
"ru": dict(
  title="Скачать Light Browser | Браузер для Windows и Linux",
  desc="Скачайте Light Browser, бесплатный браузер на 5 МБ со встроенным блокировщиком рекламы, для Windows 10 и 11 или Linux (.deb или архив).",
  kicker="Скачать", h1="Скачать Light Browser",
  lead="Бесплатно для Windows 10, Windows 11 и Linux. Установщик весит около 5 МБ, потому что веб-движок уже есть в вашей системе.",
  cta="Скачать для Windows", cta_linux="Скачать для Linux (.deb)", cta2="Все сборки", meta="Windows 10 / 11 · 64-bit",
  latest="последняя", notes="Что нового",
  os_note="Light Browser работает только на Windows и Linux. Версий для macOS и телефонов пока нет.",
  b_k="Все сборки", b_h="Выберите файл",
  b_p="Все четыре файла взяты из одного выпуска на GitHub. Если не знаете, какой нужен, берите установщик для Windows.",
  rec="Рекомендуем", sum="Контрольная сумма (.sha256)",
  builds=[
    ("win", "Установщик для Windows", "LightBrowser-Setup.exe", "file-setup",
     "Устанавливается в вашу учётную запись без прав администратора, при необходимости добавляет WebView2 Runtime и дальше обновляется сам.",
     "download", SETUP, "Скачать установщик", "details", "64-bit", "checksum", GH + "/download/LightBrowser-Setup.exe.sha256", True),
    ("win", "Портативная версия для Windows", "LightBrowser.exe", "file-portable",
     "Один файл, ничего устанавливать не нужно. Запускайте из любой папки или с флешки. Нужен WebView2, который в Windows 10 и 11 обычно уже есть. Сама не обновляется.",
     "portable", PORT, "Скачать портативный .exe", "portable-meta", "64-bit · без установки", "sha-portable", GH + "/download/LightBrowser.exe.sha256", False),
    ("tux", "Linux .deb", "lightbrowser_&lt;версия&gt;_amd64.deb", "file-deb",
     "Для Ubuntu 24.04 и новее и других систем на базе Debian. GTK 4 и WebKitGTK apt поставит вместе с браузером.",
     "deb", GH, "Скачать .deb", "linux-details", "amd64", "sha-deb", GH, False),
    ("tux", "Архив для Linux", "lightbrowser-&lt;версия&gt;-Linux.tar.gz", "file-tgz",
     "Для других 64-битных дистрибутивов. Распакуйте и запустите. В системе должны быть GTK 4.10+, libadwaita 1.4+ и WebKitGTK 6.0.",
     "tgz", GH, "Скачать архив", "tgz-meta", "amd64", "sha-tgz", GH, False),
  ],
  fallback=f'Загрузка не началась? Скачайте файлы прямо с <a href="{GH}" target="_blank" rel="noopener">GitHub Releases</a>. Все старые версии есть на странице <a href="%REL%">версий</a>.',
  r_k="Требования", r_h="Системные требования",
  r_cols=("", "Windows", "Linux"),
  r_rows=[
    ("Операционная система", "Windows 10 версии 1809 или новее либо Windows 11",
     "Ubuntu 24.04 LTS или новее, Debian 13 или новее либо другой дистрибутив с библиотеками ниже"),
    ("Процессор", "64-битный x86 (x64)", "64-битный x86 (amd64)"),
    ("Память", "Рекомендуется 4 ГБ или больше. Одна вкладка занимает около 110 МБ, десять активных вкладок около 750 МБ.", "Рекомендуется 4 ГБ или больше"),
    ("Место на диске", "Около 10 МБ для браузера и до 256 МБ для кеша", "Меньше 10 МБ для браузера, плюс кеш"),
    ("Веб-движок", "Microsoft Edge WebView2 Runtime. Он встроен в Windows 11 и обновлённую Windows 10. Если его нет, установщик скачает его у Microsoft (нужен интернет). Портативный .exe этого не умеет.",
     "WebKitGTK 6.0, GTK 4.10+, libadwaita 1.4+, libcurl, OpenSSL 3 и libsecret. При установке .deb apt поставит их сам."),
    ("Не поддерживается", "macOS, 32-битная Windows, телефоны и планшеты", "Процессоры ARM (arm64)"),
  ],
  r_cap='Данные о памяти взяты из нашего замера на Windows 11 с включённым блокировщиком рекламы. <a href="%PERF%">Как мы измеряли</a>.',
  v_k="Проверка", v_h="Проверьте загруженный файл",
  v_p="У каждого файла в том же выпуске есть свой файл <code>.sha256</code>. Если вычисленная вами сумма с ним совпадает, у вас ровно тот файл, который мы опубликовали.",
  v_cols=("Файл", "Файл с суммой"),
  v_win="Windows (PowerShell)", v_lin="Linux (терминал)",
  v_win_code='cd $HOME\\Downloads\n(Get-FileHash .\\LightBrowser-Setup.exe -Algorithm SHA256).Hash -eq (Get-Content .\\LightBrowser-Setup.exe.sha256).Split(" ")[0]\n# True означает, что файл не изменён',
  v_lin_code="cd ~/Downloads\nsha256sum -c lightbrowser_*_amd64.deb.sha256\n# OK означает, что файл не изменён",
  v_win_note="Для портативной версии подставьте <code>LightBrowser.exe</code> в обоих местах.",
  v_lin_note="Для архива используйте <code>lightbrowser-*-Linux.tar.gz.sha256</code>. Файл и его <code>.sha256</code> должны лежать в одной папке.",
  v_notes=["Встроенное обновление делает ту же проверку при каждом обновлении и удаляет файл, если сумма не совпала.",
           "Контрольная сумма подтверждает, что файл не повредили и не подменили после публикации на GitHub. Цифровой подписью она не является."],
  i_k="Установка", i_h="Установка в три шага",
  steps=[("Скачайте", "Нажмите кнопку вверху страницы. Установщик для Windows весит около 5 МБ."),
         ("Запустите LightBrowser-Setup.exe", "Браузер ставится только в вашу учётную запись, поэтому Windows не просит прав администратора. Если WebView2 нет, установщик сначала скачает его у Microsoft."),
         ("Настройте под себя", "На приветственной странице можно выбрать тему, лимит памяти и поисковую систему, перенести данные из старого браузера и сделать Light Browser браузером по умолчанию.")],
  ss_h="Почему появляется окно «Windows protected your PC»",
  ss_p=["Выпуски Light Browser пока не подписаны цифровой подписью. Поэтому при первом запуске только что скачанного установщика Microsoft Defender SmartScreen может показать синее окно <b>Windows protected your PC</b> с пометкой <b>Unknown publisher</b>.",
        "Нажмите <b>More info</b>, убедитесь, что файл называется <code>LightBrowser-Setup.exe</code>, и выберите <b>Run anyway</b>. Чтобы сначала проверить файл, <a href=\"#verify\">сверьте контрольную сумму</a>."],
  lx_h="В Linux",
  lx_p="Откройте терминал в папке, куда скачался .deb, и выполните:",
  lx_code="sudo apt install ./lightbrowser_*_amd64.deb",
  lx_p2="После этого Light Browser появится в меню приложений. Его также можно запустить командой <code>lightbrowser</code>. Архив распакуйте (<code>tar -xzf</code>) и запустите программу <code>lightbrowser</code> внутри.",
  u_k="Обновления", u_h="Обновления ставятся сами",
  upd=[("Установщик для Windows", "Проверяет GitHub примерно через 15 секунд после запуска и затем каждый час. Новая версия скачивается в фоне и должна совпасть со своей суммой SHA-256. Она устанавливается, когда вы отходите от компьютера (но никогда во время воспроизведения медиа, загрузки или при несохранённом тексте в форме), когда вы закрываете браузер или выбираете <b>⋮ → Restart to update</b>. Если хотите, чтобы браузер сначала спрашивал, выключите автообновление в <b>Settings → Updates</b>."),
       ("Портативный .exe", "Никогда не заменяет сам себя. Скачайте здесь новый <code>LightBrowser.exe</code> и замените им старый."),
       ("Linux", "Показывает уведомление, когда выходит новая версия. Установите новый .deb той же командой <code>apt</code>."),
       ("Фильтры рекламы", "Обновляются отдельно, без новой версии браузера: каждые 6 часов в Windows и раз в день в Linux.")],
  u_more="Версии и подробности об обновлениях",
  s_k="Ещё", s_cards=[
    ("Исходный код", "В открытом репозитории на GitHub лежат выпуски, контрольные суммы и трекер ошибок. Сам код пока ведётся в закрытом репозитории, поэтому публичной инструкции по сборке из исходников ещё нет.", REPO_URL, "Репозиторий на GitHub"),
    ("Что-то не работает?", "Для большинства проблем есть быстрое решение в разделе помощи. Если вашей там нет, напишите нам на GitHub и укажите номер версии.", "help/", "Помощь и FAQ")],
),
}

# Fills what app.js leaves out. It runs when app.js writes the version badge, then reads the
# release that app.js cached; without storage it still derives the Linux checksum links.
SCRIPT = r'''    <script>
    (function () {
      var $ = function (id) { return document.getElementById(id); };
      var ua = navigator.userAgent || '';
      if (/Android|iPhone|iPad|iPod|Macintosh|CrOS/i.test(ua) && $('os-note')) $('os-note').hidden = false;
      function size(b) { if (!b) return ''; var mb = b / 1048576; return mb >= 1 ? mb.toFixed(1) + ' MB' : Math.round(b / 1024) + ' KB'; }
      function fill() {
        [['deb', 'sha-deb'], ['tgz', 'sha-tgz']].forEach(function (p) {
          var a = $(p[0]), s = $(p[1]);
          if (a && s && /\/releases\/download\//.test(a.href)) s.href = a.href + '.sha256';
        });
        var rel = null;
        try { rel = (JSON.parse(localStorage.getItem('lb-latest-release') || 'null') || {}).rel; } catch (e) {}
        if (!rel || !rel.assets) return;
        rel.assets.forEach(function (a) {
          if (a.name === 'LightBrowser.exe' && $('portable-meta')) $('portable-meta').textContent = $('portable-meta').dataset.base + ' · ' + size(a.size);
          if (/^lightbrowser_.*\.deb$/.test(a.name)) { if ($('file-deb')) $('file-deb').textContent = a.name; if ($('vf-deb')) $('vf-deb').textContent = a.name; }
          if (/^lightbrowser-.*\.tar\.gz$/.test(a.name)) {
            if ($('file-tgz')) $('file-tgz').textContent = a.name; if ($('vf-tgz')) $('vf-tgz').textContent = a.name;
            if ($('tgz-meta')) $('tgz-meta').textContent = 'amd64 · ' + size(a.size);
          }
        });
      }
      var v = $('version');
      if (v && 'MutationObserver' in window) new MutationObserver(fill).observe(v, { childList: true, characterData: true, subtree: true });
    })();
    </script>'''


def page(lang):
    s = C[lang]
    rel_href = href("releases/", lang)

    cards = []
    for os_, name, fname, fid, text, bid, url, btn, mid, meta, sid, surl, rec in s["builds"]:
        badge = f'<span class="badge">{s["rec"]}</span>' if rec else ""
        dl_attr = ' download' if url.endswith(".exe") else ""
        meta_attr = f' data-base="{meta}"' if mid == "portable-meta" else ""
        cards.append(f'''        <article class="dl-build{" rec" if rec else ""}">
          <div class="dl-build-h">{ICON[os_]}<h3>{name}</h3>{badge}</div>
          <p class="dl-file" id="{fid}">{fname}</p>
          <p class="dl-text">{text}</p>
          <a id="{bid}" class="btn {"primary" if rec else "ghost"}" href="{url}"{dl_attr}>{ICON["dl"]}<span>{btn}</span></a>
          <p class="dl-meta"><span id="{mid}"{meta_attr}>{meta}</span></p>
          <p class="dl-sum"{' id="checksum-wrap"' if sid == "checksum" else ""}><a id="{sid}" href="{surl}" target="_blank" rel="noopener">{s["sum"]}</a></p>
        </article>''')
    cards = "\n".join(cards)

    req_head = "".join(f'<th scope="col">{c}</th>' for c in s["r_cols"])
    req_rows = "\n".join(f'            <tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in s["r_rows"])

    vrows = [("LightBrowser-Setup.exe", "vf-setup", GH + "/download/LightBrowser-Setup.exe.sha256", "LightBrowser-Setup.exe.sha256"),
             ("LightBrowser.exe", "vf-portable", GH + "/download/LightBrowser.exe.sha256", "LightBrowser.exe.sha256"),
             ("lightbrowser_&lt;version&gt;_amd64.deb", "vf-deb", GH, "….deb.sha256"),
             ("lightbrowser-&lt;version&gt;-Linux.tar.gz", "vf-tgz", GH, "….tar.gz.sha256")]
    word = {"en": "version", "ka": "ვერსია", "ru": "версия"}[lang]
    vrows = [(a.replace("version", word), b, c, d) for a, b, c, d in vrows]
    vlinks = {"vf-deb": "sha-deb", "vf-tgz": "sha-tgz"}
    vtable = "\n".join(
        f'            <tr><td><code id="{vid}">{f}</code></td><td><a href="{u}" target="_blank" rel="noopener"'
        f'{" data-mirror=\"" + vlinks[vid] + "\"" if vid in vlinks else ""}>{lbl}</a></td></tr>'
        for f, vid, u, lbl in vrows)

    steps = "\n".join(f'        <li><span class="dl-n">{i + 1}</span><h3>{h}</h3><p>{p}</p></li>' for i, (h, p) in enumerate(s["steps"]))
    upd = "\n".join(f'        <div class="dl-upd"><h3>{h}</h3><p>{p}</p></div>' for h, p in s["upd"])
    more = "\n".join(f'''        <div class="card">
          <h3>{h}</h3><p>{p}</p>
          <a class="more-link" href="{u if u.startswith("http") else href(u, lang)}"{' target="_blank" rel="noopener"' if u.startswith("http") else ""}>{l} {ICON["arrow"]}</a>
        </div>''' for h, p, u, l in s["s_cards"])
    ss = "".join(f"<p>{p}</p>" for p in s["ss_p"])
    vnotes = "".join(f"<li>{ICON['check']}<span>{n}</span></li>" for n in s["v_notes"])
    fallback = s["fallback"].replace("%REL%", rel_href)

    head_extra = f'''      <div class="hero-cta">
        <a id="hero-dl" class="btn primary big" href="{SETUP}" data-linux="{s["cta_linux"]}" download>{ICON["dl"]}<span>{s["cta"]}</span></a>
        <a class="btn ghost big" href="#builds">{s["cta2"]}</a>
      </div>
      <p class="hero-meta dl-hero-meta" id="hero-meta">{s["meta"]}</p>
      <p class="dl-rel"><span id="version" class="badge">{s["latest"]}</span> <a href="{rel_href}">{s["notes"]} {ICON["arrow"]}</a></p>
      <p class="dl-os-note" id="os-note" hidden>{s["os_note"]}</p>'''

    main = page_head(s["kicker"], s["h1"], s["lead"], head_extra) + f'''
    <section class="block" id="builds">
      <header class="sec-h"><p class="kicker">{s["b_k"]}</p><h2>{s["b_h"]}</h2><p class="intro">{s["b_p"]}</p></header>
      <div class="dl-builds">
{cards}
      </div>
      <p class="dl-fallback">{fallback}</p>
    </section>

    <section class="block" id="requirements">
      <header class="sec-h"><p class="kicker">{s["r_k"]}</p><h2>{s["r_h"]}</h2></header>
      <div class="tbl-wrap">
        <table class="data dl-req">
          <thead><tr>{req_head}</tr></thead>
          <tbody>
{req_rows}
          </tbody>
        </table>
      </div>
      <p class="tbl-cap">{s["r_cap"].replace("%PERF%", href("performance/", lang))}</p>
    </section>

    <section class="block" id="install">
      <header class="sec-h"><p class="kicker">{s["i_k"]}</p><h2>{s["i_h"]}</h2></header>
      <ol class="dl-steps">
{steps}
      </ol>
      <div class="dl-notes">
        <div class="dl-box dl-warn" id="smartscreen">
          <h3>{s["ss_h"]}</h3>
          {ss}
        </div>
        <div class="dl-box">
          <h3>{ICON["tux"]} {s["lx_h"]}</h3>
          <p>{s["lx_p"]}</p>
          <pre><code>{s["lx_code"]}</code></pre>
          <p>{s["lx_p2"]}</p>
        </div>
      </div>
    </section>

    <section class="block" id="verify">
      <header class="sec-h"><p class="kicker">{s["v_k"]}</p><h2>{s["v_h"]}</h2><p class="intro">{s["v_p"]}</p></header>
      <div class="tbl-wrap">
        <table class="data dl-sums">
          <thead><tr><th scope="col">{s["v_cols"][0]}</th><th scope="col">{s["v_cols"][1]}</th></tr></thead>
          <tbody>
{vtable}
          </tbody>
        </table>
      </div>
      <div class="dl-codes">
        <div><h3>{s["v_win"]}</h3><pre><code>{s["v_win_code"]}</code></pre><p class="dl-small">{s["v_win_note"]}</p></div>
        <div><h3>{s["v_lin"]}</h3><pre><code>{s["v_lin_code"]}</code></pre><p class="dl-small">{s["v_lin_note"]}</p></div>
      </div>
      <ul class="facts">{vnotes}</ul>
    </section>

    <section class="block" id="updates">
      <header class="sec-h"><p class="kicker">{s["u_k"]}</p><h2>{s["u_h"]}</h2></header>
      <div class="dl-upds">
{upd}
      </div>
      <p class="dl-fallback"><a href="{rel_href}">{s["u_more"]} {ICON["arrow"]}</a></p>
    </section>

    <section class="block" id="more">
      <div class="cards two">
{more}
      </div>
    </section>
{SCRIPT}
    <script>
    (function () {{
      // the checksum table mirrors the Linux links in the build cards once app.js has them
      var t = document.querySelectorAll('[data-mirror]');
      function sync() {{ t.forEach(function (a) {{ var src = document.getElementById(a.getAttribute('data-mirror')); if (src && src.href !== a.href) {{ a.href = src.href; if (/\\.sha256$/.test(src.href)) a.textContent = src.href.split('/').pop(); }} }}); }}
      var v = document.getElementById('version');
      if (v && 'MutationObserver' in window) new MutationObserver(function () {{ setTimeout(sync, 0); }}).observe(v, {{ childList: true, characterData: true, subtree: true }});
    }})();
    </script>'''
    return dict(title=s["title"], desc=s["desc"], main=main, cls="sub dl-page")


SECURITY_TXT = """Contact: mailto:contact@404friends.ge
Contact: https://github.com/ddatunashvili/light_browser/security/advisories/new
Expires: 2027-11-30T00:00:00Z
Preferred-Languages: en, ka
Canonical: https://lightbrowser.net/.well-known/security.txt
Policy: https://lightbrowser.net/security/
"""


def extra_files(lang):
    return [(".well-known/security.txt", SECURITY_TXT)] if lang == "en" else []
