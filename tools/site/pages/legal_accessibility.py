# /legal/accessibility/, /ka/legal/accessibility/ and /ru/legal/accessibility/: accessibility statement for the website
# and the browser. Gaps are taken from the code: style.css colour tokens, app.js video
# behaviour, src/window.cpp + src/chrome_ui.cpp (custom-drawn tab strip, Win32 controls).
from core import MAIL, href, page_head

SLUG = "legal/accessibility/"
MA = f'<a href="mailto:{MAIL}?subject=Accessibility">{MAIL}</a>'
WCAG = "https://www.w3.org/TR/WCAG22/"

TODO = """<!-- TODO owner: this statement is a self-assessment from the code, not an audit. Before claiming more:
     - test the website with NVDA / Narrator and keyboard only, and the browser with Narrator (Windows) and Orca (Linux)
     - site fixes to consider: raise --faint (#868a91 light ≈3.2:1, #6f747d dark ≈3.8-4.0:1) to ≥4.5:1; add a pause control to the
       home-page agent video (.clip-v loops while in view, no controls)
     - browser fixes to consider: UI Automation / MSAA names for the custom-drawn tab strip and toolbar icon buttons
       (window text is a glyph such as "←"), Windows High Contrast support for custom-drawn parts -->"""

# (keys, EN, KA, RU)
SHORTCUTS = [("Ctrl+T / Ctrl+W", "New tab / close tab", "ახალი ტაბი / ტაბის დახურვა", "Новая вкладка / закрыть вкладку"),
             ("Ctrl+Tab, Ctrl+1…9", "Switch tabs", "ტაბებს შორის გადართვა", "Переключение вкладок"),
             ("Ctrl+Shift+T", "Reopen the last closed tab", "ბოლოს დახურული ტაბის აღდგენა", "Вернуть последнюю закрытую вкладку"),
             ("Ctrl+L, Alt+D, F6", "Go to the address bar", "მისამართების ზოლზე გადასვლა", "Перейти в адресную строку"),
             ("Alt+Left / Alt+Right", "Back / forward", "უკან / წინ", "Назад / вперёд"),
             ("F5, Ctrl+R / Esc", "Reload / stop", "განახლება / შეჩერება", "Обновить / остановить"),
             ("Ctrl+F, F3, Shift+F3", "Find in page", "გვერდზე ძიება", "Поиск на странице"),
             ("Ctrl+Plus / Ctrl+Minus / Ctrl+0", "Zoom in / out / reset", "გადიდება / დაპატარავება / საწყისი ზომა", "Увеличить / уменьшить / сбросить масштаб"),
             ("Ctrl+D", "Bookmark the page", "გვერდის სანიშნეებში დამატება", "Добавить страницу в закладки"),
             ("Ctrl+H, Ctrl+J, Ctrl+,", "History, downloads, settings", "ისტორია, ჩამოტვირთვები, პარამეტრები", "История, загрузки, настройки"),
             ("Ctrl+Shift+P", "Password manager", "პაროლების მმართველი", "Менеджер паролей"),
             ("F11 / F12", "Full screen / developer tools", "სრული ეკრანი / დეველოპერის ხელსაწყოები", "Полный экран / инструменты разработчика")]

S = {
"en": dict(
  title="Accessibility statement | Light Browser",
  desc="How accessible the Light Browser website and browser are: our WCAG 2.2 AA target, what works, the known gaps and how to report a barrier.",
  kicker="Legal", h1="Accessibility statement",
  lead="We want Light Browser and this website to work for everyone, including people who use a keyboard, a screen reader or zoom. Here is where we stand, including what does not work yet.",
  updated="Last updated 30 November 2026 · applies to lightbrowser.net and Light Browser 1.18.0",
  side="On this page",
  sum_h="In short",
  summary=["<b>Website:</b> we aim for <b>WCAG 2.2 level AA</b>. It partly meets it today; the known gaps are listed below.",
           "<b>Browser:</b> the main actions have keyboard shortcuts and web pages get the engine's full accessibility support, but the custom-drawn tab strip is not yet available to screen readers.",
           f"<b>Found a barrier?</b> Write to {MA}. We will help you get the information you need and fix what we can."],
  kbd=("Keys", "Action"),
  sections=[
("goal", "Our goal", f"""
<p>For <b>lightbrowser.net</b> our target is level AA of the <a href="{WCAG}" target="_blank" rel="noopener">Web Content Accessibility Guidelines (WCAG) 2.2</a>. For the <b>browser</b>, WCAG applies to the web pages it shows; for its own window and controls we follow the same principles and the conventions of Windows and GTK.</p>
<p>This statement is our own assessment, based on how the site and the browser are built. It has not been checked by an independent auditor.</p>
"""),
("site-ok", "The website: what works", """
<ul>
<li>Every page has a “Skip to content” link, landmarks (header, navigation, main, footer) and a logical heading order.</li>
<li>Everything can be used with a keyboard, with a visible focus outline.</li>
<li>Each page declares its language (English, Georgian or Russian) and links to the same page in the other two languages.</li>
<li>Images and screenshots have text alternatives; decorative images are hidden from screen readers.</li>
<li>Light and dark themes follow your system setting and can be switched by hand.</li>
<li>Text can be zoomed to 200% and the layout reflows down to a 320-pixel-wide screen without horizontal scrolling of the page.</li>
<li>With “reduce motion” turned on in your system, animations and the demo video do not play.</li>
<li>The site works without cookies and loads no third-party scripts.</li>
</ul>
"""),
("site-gaps", "The website: known gaps", """
<ul>
<li><b>Contrast of secondary text.</b> Some small text, such as dates, captions and footer notes, uses a lighter grey with a contrast ratio of about 3.2:1 in the light theme and 3.8:1 to 4:1 in the dark theme. WCAG AA asks for 4.5:1.</li>
<li><b>Demo video.</b> On the home page, the short silent recording of AI agents starts playing when it scrolls into view and loops, without a pause button. It is described in text next to it, but there is no step-by-step transcript.</li>
<li><b>Release notes</b> are loaded from GitHub with JavaScript. Without JavaScript, please use the release list on GitHub, which the page links to.</li>
<li><b>Georgian text</b> uses the fonts installed on your device, so its appearance depends on your system.</li>
</ul>
"""),
("browser-ok", "The browser: what works", f"""
<ul>
<li><b>Web pages</b> and the browser's own <code>lb://</code> pages (settings, history, downloads, privacy, AI) are rendered by the system engine, Microsoft Edge WebView2 on Windows or WebKitGTK on Linux, and get that engine's support for screen readers, zoom and keyboard navigation.</li>
<li>The address bar, the find bar and the Discover box are standard text fields; address-bar suggestions are a standard list you can move through with the arrow keys.</li>
<li>The ⋮ menu and the right-click menus are standard menus, usable with the keyboard.</li>
<li>Toolbar buttons are standard buttons with a tooltip on each one.</li>
<li>The window scales with your display settings, including per-monitor scaling, and follows the Windows light or dark theme.</li>
<li>The main actions have keyboard shortcuts:</li>
</ul>
"""),
("browser-gaps", "The browser: known gaps", """
<ul>
<li><b>Tab strip.</b> The tabs are drawn by the browser itself and are not exposed to screen readers or UI Automation. Screen-reader users can switch tabs with Ctrl+Tab and Ctrl+1…9, and the window title announces the current page, but cannot read the list of tabs.</li>
<li><b>Toolbar names.</b> Some toolbar icon buttons give screen readers a symbol (such as an arrow) instead of a descriptive name.</li>
<li><b>High contrast.</b> The custom-drawn parts of the window (tabs and toolbar icons) do not follow Windows contrast themes.</li>
<li><b>Linux build.</b> It uses standard GTK 4 widgets, but we have not yet tested it with the Orca screen reader.</li>
</ul>
<p>These are the gaps we know about. We are working through them; this page will say when each one is fixed.</p>
"""),
("feedback", "Report a barrier", f"""
<p>If something on this site or in the browser is hard or impossible for you to use, please tell us at {MA}. Describe what you tried, where (a page address, or the part of the browser) and what assistive technology you use, if any. We answer in English or Georgian, usually within a few working days, and can send you the information you need in another format.</p>
<p>You can also open an issue on <a href="https://github.com/ddatunashvili/light_browser/issues" target="_blank" rel="noopener">GitHub</a>.</p>
"""),
("about", "About this statement", f"""
<p>Prepared on 30 November 2026 as a self-assessment. We review it when the site or the browser changes in a way that affects accessibility. Related: <a href="{href('help/', 'en')}">help and FAQ</a>.</p>
"""),
  ],
),
"ka": dict(
  title="ხელმისაწვდომობის განცხადება | Light Browser",
  desc="რამდენად ხელმისაწვდომია Light Browser-ის საიტი და ბრაუზერი: მიზანი WCAG 2.2 AA, რა მუშაობს, ცნობილი ხარვეზები და როგორ შეგვატყობინოთ ბარიერის შესახებ.",
  kicker="სამართლებრივი", h1="ხელმისაწვდომობის განცხადება",
  lead="გვინდა, რომ Light Browser-ითა და ამ ვებგვერდით ყველამ ისარგებლოს, მათ შორის ისინიც, ვინც კლავიატურას, ეკრანის წამკითხველს ან გადიდებას იყენებს. აქ აღწერილია, სად ვართ დღეს, მათ შორის ის, რაც ჯერ არ მუშაობს.",
  updated="ბოლო განახლება: 2026 წლის 30 ნოემბერი · ეხება lightbrowser.net-სა და Light Browser 1.18.0-ს",
  side="ამ გვერდზე",
  sum_h="მოკლედ",
  summary=["<b>ვებგვერდი:</b> ვისწრაფვით <b>WCAG 2.2-ის AA დონისკენ</b>. დღეს ის ამ მოთხოვნებს ნაწილობრივ აკმაყოფილებს; ცნობილი ხარვეზები ქვემოთაა ჩამოთვლილი.",
           "<b>ბრაუზერი:</b> მთავარ მოქმედებებს კლავიატურის მალსახმობები აქვს, ვებგვერდებს კი ძრავის სრული ხელმისაწვდომობა ახლავს, მაგრამ ტაბების ზოლი, რომელსაც ბრაუზერი თავად ხატავს, ეკრანის წამკითხველისთვის ჯერ მიუწვდომელია.",
           f"<b>წააწყდით ბარიერს?</b> მოგვწერეთ {MA}. დაგეხმარებით საჭირო ინფორმაციის მიღებაში და გამოვასწორებთ, რისი გამოსწორებაც შეგვიძლია."],
  kbd=("კლავიშები", "მოქმედება"),
  sections=[
("goal", "ჩვენი მიზანი", f"""
<p><b>lightbrowser.net</b>-ისთვის ჩვენი მიზანია <a href="{WCAG}" target="_blank" rel="noopener">ვებ-შინაარსის ხელმისაწვდომობის სახელმძღვანელო პრინციპების (WCAG) 2.2</a> AA დონე. <b>ბრაუზერის</b> შემთხვევაში WCAG ვრცელდება მასში ნაჩვენებ ვებგვერდებზე, ხოლო ბრაუზერის საკუთარი ფანჯრისა და მართვის ელემენტებისთვის იმავე პრინციპებსა და Windows-ისა და GTK-ის დადგენილ წესებს მივყვებით.</p>
<p>ეს განცხადება ჩვენი საკუთარი შეფასებაა, რომელიც ეფუძნება იმას, როგორ არის აგებული საიტი და ბრაუზერი. დამოუკიდებელ აუდიტორს ის არ შეუმოწმებია.</p>
"""),
("site-ok", "ვებგვერდი: რა მუშაობს", """
<ul>
<li>ყველა გვერდზე არის ბმული „მთავარ ნაწილზე გადასვლა“, ორიენტირები (სათაური, ნავიგაცია, მთავარი ნაწილი, ქვედა ნაწილი) და სათაურების ლოგიკური თანმიმდევრობა.</li>
<li>ყველაფრის გამოყენება კლავიატურით შეიძლება, ფოკუსის თვალსაჩინო ჩარჩოთი.</li>
<li>ყოველი გვერდი მიუთითებს თავის ენას (ქართული, ინგლისური ან რუსული) და აქვს ბმულები იმავე გვერდზე დანარჩენ ორ ენაზე.</li>
<li>სურათებსა და ეკრანის სურათებს ტექსტური აღწერა აქვს; დეკორატიული სურათები ეკრანის წამკითხველისგან დამალულია.</li>
<li>ღია და მუქი თემა თქვენი სისტემის პარამეტრს მისდევს და ხელითაც შეიძლება გადაირთოს.</li>
<li>ტექსტის 200%-მდე გადიდება შეიძლება, განლაგება კი 320 პიქსელის სიგანის ეკრანამდე ეწყობა ისე, რომ გვერდის ჰორიზონტალური გადაადგილება არ დაგჭირდეთ.</li>
<li>თუ სისტემაში ჩართულია „მოძრაობის შემცირება“, ანიმაციები და სადემონსტრაციო ვიდეო არ ირთვება.</li>
<li>საიტი cookie-ების გარეშე მუშაობს და მესამე მხარის სკრიპტებს არ ტვირთავს.</li>
</ul>
"""),
("site-gaps", "ვებგვერდი: ცნობილი ხარვეზები", """
<ul>
<li><b>დამხმარე ტექსტის კონტრასტი.</b> ზოგი პატარა ტექსტი (თარიღები, წარწერები, ქვედა ნაწილის შენიშვნები) ღია ნაცრისფერია: კონტრასტი ღია თემაში დაახლოებით 3.2:1-ია, მუქში კი 3.8:1-დან 4:1-მდე. WCAG AA 4.5:1-ს მოითხოვს.</li>
<li><b>სადემონსტრაციო ვიდეო.</b> მთავარ გვერდზე AI აგენტების მოკლე, უხმო ჩანაწერი ეკრანზე გამოჩენისას ირთვება და მეორდება, შეჩერების ღილაკის გარეშე. მის გვერდით ტექსტური აღწერაა, მაგრამ ნაბიჯ-ნაბიჯ ჩანაწერი (ტრანსკრიპტი) არ არის.</li>
<li><b>ვერსიების აღწერა</b> GitHub-იდან JavaScript-ით იტვირთება. JavaScript-ის გარეშე, გთხოვთ, ისარგებლოთ GitHub-ზე განთავსებული ვერსიების სიით.</li>
<li><b>ქართული ტექსტი</b> თქვენს მოწყობილობაზე დაყენებული შრიფტებით გამოჩნდება, ამიტომ მისი იერსახე სისტემაზეა დამოკიდებული.</li>
</ul>
"""),
("browser-ok", "ბრაუზერი: რა მუშაობს", """
<ul>
<li><b>ვებგვერდებსა</b> და ბრაუზერის საკუთარ <code>lb://</code> გვერდებს (პარამეტრები, ისტორია, ჩამოტვირთვები, დაცვა, AI) სისტემური ძრავი აჩვენებს (Windows-ზე Microsoft Edge WebView2, Linux-ზე WebKitGTK) და მათზე ამ ძრავის მხარდაჭერა ვრცელდება ეკრანის წამკითხველისთვის, გადიდებისა და კლავიატურით ნავიგაციისთვის.</li>
<li>მისამართების ზოლი, ძიების ზოლი და Discover-ის ველი სტანდარტული ტექსტური ველებია; მისამართების ზოლის შეთავაზებები სტანდარტული სიაა, რომელშიც ისრებით გადაადგილდებით.</li>
<li>⋮ მენიუ და კონტექსტური მენიუები სტანდარტული მენიუებია და კლავიატურით იმართება.</li>
<li>ხელსაწყოთა ზოლის ღილაკები სტანდარტული ღილაკებია და თითოეულს მინიშნება (tooltip) აქვს.</li>
<li>ფანჯარა ეკრანის მასშტაბირების პარამეტრებს მისდევს, თითოეული მონიტორისთვის ცალკეც, და Windows-ის ღია ან მუქ თემას იყენებს.</li>
<li>მთავარ მოქმედებებს კლავიატურის მალსახმობები აქვს:</li>
</ul>
"""),
("browser-gaps", "ბრაუზერი: ცნობილი ხარვეზები", """
<ul>
<li><b>ტაბების ზოლი.</b> ტაბებს ბრაუზერი თავად ხატავს და ისინი ეკრანის წამკითხველსა და UI Automation-ს არ მიეწოდება. ეკრანის წამკითხველის მომხმარებელს ტაბების გადართვა Ctrl+Tab-ითა და Ctrl+1…9-ით შეუძლია, ფანჯრის სათაური კი მიმდინარე გვერდს აცხადებს, მაგრამ ტაბების სიის წაკითხვა ვერ ხერხდება.</li>
<li><b>ხელსაწყოთა ზოლის სახელები.</b> ზოგი ღილაკი ეკრანის წამკითხველს აღწერითი სახელის ნაცვლად სიმბოლოს (მაგალითად, ისარს) აწვდის.</li>
<li><b>მაღალი კონტრასტი.</b> ფანჯრის ის ნაწილები, რომლებსაც ბრაუზერი თავად ხატავს (ტაბები და ხელსაწყოთა ზოლის ხატულები), Windows-ის კონტრასტულ თემებს არ მისდევს.</li>
<li><b>Linux-ის ვერსია.</b> ის GTK 4-ის სტანდარტულ ელემენტებს იყენებს, მაგრამ ეკრანის წამკითხველ Orca-სთან ჯერ არ შეგვიმოწმებია.</li>
</ul>
<p>ეს ის ხარვეზებია, რომლებიც ჩვენთვის ცნობილია. მათზე ვმუშაობთ; როცა რომელიმე გამოსწორდება, ამ გვერდზე მივუთითებთ.</p>
"""),
("feedback", "შეგვატყობინეთ ბარიერის შესახებ", f"""
<p>თუ საიტზე ან ბრაუზერში რამის გამოყენება გიჭირთ ან შეუძლებელია, გთხოვთ, მოგვწეროთ {MA}. აღწერეთ, რას ცდილობდით, სად (გვერდის მისამართი ან ბრაუზერის ნაწილი) და რა დამხმარე ტექნოლოგიას იყენებთ, თუ იყენებთ. გიპასუხებთ ქართულად ან ინგლისურად, ჩვეულებრივ რამდენიმე სამუშაო დღეში, და საჭირო ინფორმაციას სხვა ფორმატითაც მოგაწვდით.</p>
<p>შეგიძლიათ issue გახსნათ <a href="https://github.com/ddatunashvili/light_browser/issues" target="_blank" rel="noopener">GitHub-ზეც</a>.</p>
"""),
("about", "ამ განცხადების შესახებ", f"""
<p>მომზადდა 2026 წლის 30 ნოემბერს, როგორც თვითშეფასება. მას გადავხედავთ, როცა საიტი ან ბრაუზერი ხელმისაწვდომობაზე მოქმედი სახით შეიცვლება. იხილეთ ასევე: <a href="{href('help/', 'ka')}">დახმარება და ხშირი კითხვები</a>.</p>
"""),
  ],
),
"ru": dict(
  title="Заявление о доступности | Light Browser",
  desc="Насколько доступны сайт и браузер Light Browser сегодня: цель WCAG 2.2 AA для сайта, что уже работает, известные недостатки и как сообщить о барьере.",
  kicker="Правовая информация", h1="Заявление о доступности",
  lead="Мы хотим, чтобы Light Browser и этот сайт были удобны всем, в том числе тем, кто пользуется клавиатурой, программой экранного доступа или увеличением. Здесь описано текущее положение дел, включая то, что пока не работает.",
  updated="Последнее обновление: 30 ноября 2026 года · относится к lightbrowser.net и Light Browser 1.18.0",
  side="На этой странице",
  sum_h="Коротко",
  summary=["<b>Сайт:</b> мы стремимся к <b>уровню AA по WCAG 2.2</b>. Сейчас сайт соответствует ему частично; известные недостатки перечислены ниже.",
           "<b>Браузер:</b> для основных действий есть сочетания клавиш, а веб-страницы получают полную поддержку доступности движка, но панель вкладок, которую браузер рисует сам, пока недоступна программам экранного доступа.",
           f"<b>Столкнулись с барьером?</b> Напишите на {MA}. Мы поможем получить нужную информацию и исправим то, что сможем."],
  kbd=("Клавиши", "Действие"),
  sections=[
("goal", "Наша цель", f"""
<p>Для <b>lightbrowser.net</b> мы ориентируемся на уровень AA <a href="{WCAG}" target="_blank" rel="noopener">Руководства по обеспечению доступности веб-контента (WCAG) 2.2</a>. Для <b>браузера</b> WCAG применяется к веб-страницам, которые он показывает; для собственного окна и элементов управления браузера мы следуем тем же принципам и соглашениям Windows и GTK.</p>
<p>Это заявление основано на нашей собственной оценке того, как устроены сайт и браузер. Независимый аудитор его не проверял.</p>
"""),
("site-ok", "Сайт: что работает", """
<ul>
<li>На каждой странице есть ссылка «Перейти к содержанию», ориентиры (шапка, навигация, основное содержимое, подвал) и логичная иерархия заголовков.</li>
<li>Всем можно пользоваться с клавиатуры, фокус хорошо виден.</li>
<li>Каждая страница указывает свой язык (английский, грузинский или русский) и содержит ссылки на ту же страницу на двух других языках.</li>
<li>У изображений и скриншотов есть текстовые альтернативы; декоративные изображения скрыты от программ экранного доступа.</li>
<li>Светлая и тёмная темы следуют системной настройке, их можно переключить и вручную.</li>
<li>Текст можно увеличить до 200 %, а макет перестраивается вплоть до ширины экрана 320 пикселей без горизонтальной прокрутки страницы.</li>
<li>Если в системе включено «уменьшение движения», анимации и демонстрационное видео не воспроизводятся.</li>
<li>Сайт работает без cookie и не загружает сторонние скрипты.</li>
</ul>
"""),
("site-gaps", "Сайт: известные недостатки", """
<ul>
<li><b>Контраст второстепенного текста.</b> Часть мелкого текста, например даты, подписи и примечания в подвале, набрана светло-серым с коэффициентом контраста около 3,2:1 в светлой теме и от 3,8:1 до 4:1 в тёмной. WCAG AA требует 4,5:1.</li>
<li><b>Демонстрационное видео.</b> На главной странице короткая беззвучная запись работы ИИ-агентов начинает воспроизводиться, когда появляется на экране, и повторяется по кругу, без кнопки паузы. Рядом есть текстовое описание, но пошаговой расшифровки нет.</li>
<li><b>Описания версий</b> загружаются с GitHub с помощью JavaScript. Без JavaScript пользуйтесь, пожалуйста, списком версий на GitHub, ссылка на который есть на странице.</li>
<li><b>Грузинский текст</b> отображается шрифтами, установленными на вашем устройстве, поэтому его вид зависит от системы.</li>
</ul>
"""),
("browser-ok", "Браузер: что работает", f"""
<ul>
<li><b>Веб-страницы</b> и собственные страницы браузера <code>lb://</code> (настройки, история, загрузки, приватность, ИИ) отображает системный движок, Microsoft Edge WebView2 в Windows или WebKitGTK в Linux, и на них распространяется поддержка программ экранного доступа, масштабирования и клавиатурной навигации этого движка.</li>
<li>Адресная строка, панель поиска и поле Discover являются стандартными текстовыми полями; подсказки адресной строки представляют собой стандартный список, по которому можно перемещаться стрелками.</li>
<li>Меню ⋮ и контекстные меню являются стандартными меню и управляются с клавиатуры.</li>
<li>Кнопки панели инструментов являются стандартными кнопками, у каждой есть всплывающая подсказка.</li>
<li>Окно масштабируется в соответствии с настройками дисплея, в том числе отдельно для каждого монитора, и следует светлой или тёмной теме Windows.</li>
<li>Для основных действий есть сочетания клавиш:</li>
</ul>
"""),
("browser-gaps", "Браузер: известные недостатки", """
<ul>
<li><b>Панель вкладок.</b> Вкладки рисует сам браузер, и они не передаются программам экранного доступа и UI Automation. Пользователи программ экранного доступа могут переключать вкладки сочетаниями Ctrl+Tab и Ctrl+1…9, а заголовок окна сообщает текущую страницу, но прочитать список вкладок нельзя.</li>
<li><b>Названия кнопок панели инструментов.</b> Некоторые кнопки со значками передают программам экранного доступа символ (например, стрелку) вместо понятного названия.</li>
<li><b>Высокий контраст.</b> Части окна, которые браузер рисует сам (вкладки и значки панели инструментов), не следуют контрастным темам Windows.</li>
<li><b>Версия для Linux.</b> Она использует стандартные виджеты GTK 4, но с программой экранного доступа Orca мы её пока не тестировали.</li>
</ul>
<p>Это известные нам недостатки. Мы работаем над ними и отметим на этой странице, когда каждый из них будет исправлен.</p>
"""),
("feedback", "Сообщить о барьере", f"""
<p>Если чем-то на сайте или в браузере вам трудно или невозможно пользоваться, пожалуйста, сообщите нам на {MA}. Опишите, что вы пытались сделать, где именно (адрес страницы или часть браузера) и какими вспомогательными технологиями вы пользуетесь, если пользуетесь. Мы отвечаем на английском или грузинском, обычно в течение нескольких рабочих дней, и можем прислать нужную информацию в другом формате.</p>
<p>Также можно создать issue на <a href="https://github.com/ddatunashvili/light_browser/issues" target="_blank" rel="noopener">GitHub</a>.</p>
"""),
("about", "Об этом заявлении", f"""
<p>Подготовлено 30 ноября 2026 года как самооценка. Мы пересматриваем его, когда сайт или браузер меняются так, что это влияет на доступность. См. также: <a href="{href('help/', 'ru')}">помощь и FAQ</a>.</p>
"""),
  ],
),
}

def layout(s, top="", todo=""):
    side = "".join(f'<li><a href="#{i}">{h}</a></li>' for i, h, _ in s["sections"])
    body = "\n".join(f'<section id="{i}" aria-labelledby="{i}-h"><h2 id="{i}-h">{h}</h2>{b.strip()}</section>' for i, h, b in s["sections"])
    return f'''{page_head(s["kicker"], s["h1"], s["lead"], f'      <p class="updated">{s["updated"]}</p>')}
    {todo}
    <div class="lg-wrap">
      <nav class="lg-side" aria-label="{s["side"]}"><p class="lg-side-h">{s["side"]}</p><ol>{side}</ol></nav>
      <article class="prose lg-body">
{top}
{body}
      </article>
    </div>'''

def page(lang):
    s = S[lang]
    i = {"en": 0, "ka": 1, "ru": 2}[lang]
    rows = "".join(f'<tr><td><kbd>{k}</kbd></td><td>{r[i]}</td></tr>' for k, *r in SHORTCUTS)
    kbd = (f'<div class="tbl-wrap"><table class="data lg-kbd"><thead><tr><th scope="col">{s["kbd"][0]}</th>'
           f'<th scope="col">{s["kbd"][1]}</th></tr></thead><tbody>{rows}</tbody></table></div>')
    secs = [(sid, h, b + kbd if sid == "browser-ok" else b) for sid, h, b in s["sections"]]
    summary = "".join(f"<li>{x}</li>" for x in s["summary"])
    top = f'<div class="summary-box"><h2>{s["sum_h"]}</h2><ul>{summary}</ul></div>'
    return dict(title=s["title"], desc=s["desc"], main=layout(dict(s, sections=secs), top, TODO), cls="sub legal")
