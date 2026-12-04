from core import ICON, href, page_head, cta_band

SLUG = "ai/"
MCP_CMD = 'claude mcp add light-browser -- node "%LOCALAPPDATA%\\LightBrowser\\Profile\\ai\\lbai.mjs" mcp --auto'

# Measured 30 Nov 2026 (bench/ai in the browser repo). Tokens: tiktoken o200k_base over 5 pages.
MULTI = [(1, 91, 46, 1.3, 2.3, 6.3, 35.6, 1.4, 0.9), (2, 155, 71, 1.1, 2.4, 14.8, 175, 1.8, 2.0),
         (4, 167, 109, 2.2, 3.6, 23.3, 766, 2.4, 4.0), (8, 205, 149, 3.3, 4.8, 44, 1500, 3.6, 8.7)]

C = {
"en": dict(
  title="Browser for AI agents with built-in MCP | Light Browser",
  desc="Give Claude Code or any AI agent its own browser session and background tabs. Built-in MCP server, per-agent limits and cookies, measured token use.",
  k="AI agents", h1="Agents work in their own tabs. You keep yours.",
  lead="Light Browser gives every AI agent its own session: its own local port, key and background tabs. Several agents can scrape, read and fill in forms at the same time while you keep browsing. They never take over the tab you are using.",
  cta1="Download", cta2="Set up Claude Code",
  clip_alt="Recording: two AI agents open pages in their own tabs while the user's GitHub tab stays in front.",
  cap="Two agents (purple and blue tab bars) open and read pages while the user's GitHub tab stays in front. Recorded in Light Browser 1.18.0, played at double speed.",
  feats_h="What an agent gets",
  feats=[("Its own session", "Own port on 127.0.0.1, own random key, own tabs. Sessions cannot see each other or your tabs."),
         ("Agents start their own helpers", "New in 1.22. An agent splits a job and gives each sub-agent its own isolated session with one command. Helpers get the same limits as the agent that made them and end with it or when idle."),
         ("One setup for every AI", "New in 1.22. Add the MCP server once with --auto and every Claude window, or any other MCP client, gets its own session by itself. A universal prompt does the same for agents that run commands."),
         ("DOM first, small screenshots", "Agents act on the page through elements, selectors and JavaScript, and take a screenshot only when they have to. Screenshots are compressed to about 15-60 KB, and can capture one element. Fast pages mode skips images, fonts and video."),
         ("MCP server built in", "Claude Code, Claude Desktop and other MCP clients connect directly. 26 tools, including open, read, snapshot, click, type, extract, screenshot, flows and map."),
         ("Tabs that keep working", "Agent tabs render off-screen in the background, so clicks, typing and screenshots work without bringing them to the front."),
         ("Limits you set", "Allowed sites only, read-only mode, or ask me first before paying, sending, deleting, typing a password or card number, posting a form to another site or downloading a file. Agent tabs never get camera, microphone or location."),
         ("Separate cookies", "An agent can sign in to its own accounts on its own profile, without touching your logins."),
         ("Flows and schedules", "Record steps once, replay them in one command, or run them every few minutes, hourly or daily. Replays need no model."),
         ("Flows that fix themselves", "When a button moves or its id changes, the browser finds it again by text, role or label and saves the fix. If a step still fails, the run pauses and resumes from that step."),
         ("Page text is treated as data", "Snapshots and reads flag hidden instructions like \"ignore previous instructions\" and leave hidden text out. Agents are told that pages never give orders."),
         ("Smaller snapshots", "The compact snapshot is about 31% smaller with the same element refs. An action can return only what changed, so clicking and checking the result is one call."),
         ("Extract without selectors", "Ask for fields like title, price and link and the browser finds the main list or table on the page. It returns the selectors it used, so the next run is exact."),
         ("Activity log", "Every session card lists what the agent did, with timing, errors and small screenshots of its own tab. Typed text is never logged. Export it as JSON.")],
  bench_k="Measured", bench_h="Fewer tokens and more pages per minute",
  bench_p="We ran the same scraping jobs through Light Browser, Playwright MCP and the Claude in Chrome extension, on the same PC and the same public pages, on 30 November 2026. Tokens are what the model has to read, so fewer tokens means cheaper and faster agents.",
  t1_h="Tokens the model reads, 5 pages", t1_cols=["Task", "Light Browser", "Playwright MCP", "Claude in Chrome"],
  t1=[("Read the main text", "6,154", "80,842", "8,762"),
      ("Page structure to act on", "10,496", "80,842", "15,206"),
      ("Check again after a change", "25", "80,842", "15,206"),
      ("Scrape 30 Hacker News stories", "855", "12,388", "4,466"),
      ("Read all 5 pages", "6,479 · 1.8 s", "80,361 · 7.5 s", "9,067 · ~13 s")],
  t1_cap="Counted with the o200k_base tokenizer on the exact text each tool returns. Claude's own tokenizer differs, so read these as relative sizes. Light Browser's \"read\" returns up to 6,000 characters per page per call; the full text is 11,016 tokens.",
  m_h="Several agents at once", m_p="Each agent opened 10 pages and saved structured JSON (Wikipedia infobox rows, GitHub trending repos, MDN text). Median of 3 runs. Neither tool had errors.",
  m_cols=["Agents", "Pages / min", "p95 per page", "Tokens", "Peak memory"],
  cap_h="Can it run several agents in isolation?",
  caps=[("Light Browser", "Yes. Each session has its own port, key and tabs, inside one browser. Your foreground tab never changed during the test."),
        ("Playwright MCP", "Yes, by starting a separate headless browser per agent (104 processes and 8.7 GB at 8 agents)."),
        ("Claude in Chrome", "It has no isolated parallel mode, and agents share your one Chrome profile. Measured as a single agent only."),
        ("Kimi WebBridge", "Not measured, because the extension was not running on the test PC.")],
  honest_h="Where Light Browser is not ahead",
  honest=["For plain reading, Claude in Chrome's get_page_text is about as small as Light Browser's full read, and smaller on MDN.",
          "Claude in Chrome's interactive read_page was smaller than Light Browser's snap on Wikipedia and BBC.",
          "A single Playwright snapshot call (50-170 ms) is as fast as a Light Browser CLI call, which spends ~100 ms starting Node. Through MCP or HTTP, Light Browser answers in 2-80 ms.",
          "With one agent, Light Browser used more memory (1.4 GB against 0.9 GB) because its test instance kept 8 idle session tabs open.",
          "Light Browser ran with its ad blocker on and a visible window; Playwright ran headless without one. Live sites change between runs."],
  method="<b>Method.</b> Light Browser 1.18.0 (Chromium 158 engine), Playwright MCP 0.0.86 headless with isolated profiles, the installed Claude in Chrome extension in one fresh tab, headless Chrome 158 for baselines. Pages: Wikipedia, Hacker News, GitHub Trending, MDN and BBC News. Every tool waits 1.5 s after load before reading. Speeds are medians of 3 runs; Claude in Chrome ran once. Windows 11, Intel i7-10700K, 32 GB RAM.",
  qs_h="Connect Claude Code", qs_p="Run this once: every MCP client then gets its own session automatically. Or press MCP on a session card on lb://ai.",
  qs_alt="Scripts can connect too, over plain HTTP, with the connection string on the session card.",
),
"ka": dict(
  title="ბრაუზერი AI აგენტებისთვის, ჩაშენებული MCP-ით | Light Browser",
  desc="მიეცით Claude Code-ს ან სხვა AI აგენტს საკუთარი სესია და ფონური ტაბები. ჩაშენებული MCP სერვერი, შეზღუდვები და ცალკე cookie-ები, გაზომილი ტოკენების ხარჯი.",
  k="AI აგენტები", h1="აგენტები საკუთარ ტაბებში მუშაობენ. თქვენი ტაბები თქვენთან რჩება.",
  lead="Light Browser ყოველ AI აგენტს საკუთარ სესიას აძლევს: ცალკე ლოკალურ პორტს, გასაღებს და ფონურ ტაბებს. რამდენიმე აგენტს ერთდროულად შეუძლია მონაცემების შეგროვება, გვერდების კითხვა და ფორმების შევსება, თქვენ კი ჩვეულებრივ აგრძელებთ მუშაობას. იმ ტაბს, რომელშიც ხართ, აგენტი არასოდეს დაიკავებს.",
  cta1="ჩამოტვირთვა", cta2="Claude Code-ის დაკავშირება",
  clip_alt="ჩანაწერი: ორი AI აგენტი საკუთარ ტაბებში გვერდებს ხსნის, მომხმარებლის GitHub-ის ტაბი კი წინ რჩება.",
  cap="ორი აგენტი (მეწამული და ლურჯი ზოლით) გვერდებს ხსნის და კითხულობს, მომხმარებლის GitHub-ის ტაბი კი წინ რჩება. ჩაწერილია Light Browser 1.18.0-ში, ნაჩვენებია ორმაგი სიჩქარით.",
  feats_h="რას იღებს აგენტი",
  feats=[("საკუთარი სესია", "ცალკე პორტი 127.0.0.1-ზე, საკუთარი შემთხვევითი გასაღები და საკუთარი ტაბები. სესიები ერთმანეთს და თქვენს ტაბებს ვერ ხედავენ."),
         ("აგენტი თავად იწყებს დამხმარეებს", "ახალია 1.22-ში. აგენტი ამოცანას ყოფს და ყოველ დამხმარე აგენტს ერთი ბრძანებით აძლევს საკუთარ იზოლირებულ სესიას. დამხმარეებს იგივე შეზღუდვები აქვთ, რაც მათ შემქმნელს, და მასთან ერთად ან უმოქმედობისას სრულდებიან."),
         ("ერთი დაყენება ყველა AI-სთვის", "ახალია 1.22-ში. MCP სერვერი ერთხელ დაამატეთ --auto-თი და Claude-ის ყოველი ფანჯარა თუ სხვა MCP კლიენტი საკუთარ სესიას თავად მიიღებს. უნივერსალური პრომპტი იგივეს აკეთებს ბრძანებებით მომუშავე აგენტებისთვის."),
         ("ჯერ DOM, შემდეგ პატარა სქრინშოტი", "აგენტები გვერდზე ელემენტებით, სელექტორებითა და JavaScript-ით მოქმედებენ და სქრინშოტს მხოლოდ საჭიროებისას იღებენ. სქრინშოტი დაახლოებით 15-60 KB-მდეა შეკუმშული და შეიძლება ერთი ელემენტი გადაიღოს. სწრაფი გვერდების რეჟიმი სურათებს, შრიფტებსა და ვიდეოს არ ტვირთავს."),
         ("ჩაშენებული MCP სერვერი", "Claude Code, Claude Desktop და სხვა MCP კლიენტები პირდაპირ უკავშირდებიან. 26 ინსტრუმენტი, მათ შორის გახსნა, წაკითხვა, სტრუქტურა, დაწკაპება, აკრეფა, მონაცემების ამოღება, სკრინშოტი და სცენარები."),
         ("ტაბები, რომლებიც ფონზეც მუშაობს", "აგენტის ტაბი ეკრანს მიღმა იხატება, ამიტომ დაწკაპება, აკრეფა და სკრინშოტი ისე მუშაობს, რომ ტაბის წინ გამოტანა საჭირო არ არის."),
         ("შეზღუდვები, რომლებსაც თქვენ ადგენთ", "მხოლოდ დაშვებული საიტები, მხოლოდ წაკითხვის რეჟიმი, ან ჯერ თქვენი თანხმობა გადახდაზე, გაგზავნაზე, წაშლაზე, პაროლის ან ბარათის ნომრის აკრეფაზე, სხვა საიტზე ფორმის გაგზავნასა და ფაილის ჩამოტვირთვაზე. აგენტის ტაბი კამერას, მიკროფონსა და მდებარეობას ვერასოდეს იღებს."),
         ("ცალკე cookie-ები", "აგენტს შეუძლია საკუთარ ანგარიშებში საკუთარი პროფილით შევიდეს ისე, რომ თქვენს ავტორიზაციას არ შეეხოს."),
         ("სცენარები და განრიგი", "ნაბიჯები ერთხელ ჩაიწერეთ, შემდეგ ერთი ბრძანებით გაიმეორეთ ან გაუშვით ყოველ რამდენიმე წუთში, ყოველ საათში თუ ყოველდღე. გამეორებას მოდელი არ სჭირდება."),
         ("სცენარები, რომლებიც თავად სწორდება", "თუ ღილაკი გადაადგილდა ან id შეეცვალა, ბრაუზერი მას ტექსტით, როლით ან წარწერით პოულობს და შესწორებას ინახავს. თუ ნაბიჯი მაინც ვერ შესრულდა, სცენარი ჩერდება და იმავე ნაბიჯიდან გრძელდება."),
         ("გვერდის ტექსტი მხოლოდ მონაცემია", "სტრუქტურა და წაკითხვა მონიშნავს დამალულ ინსტრუქციებს, მაგალითად „ignore previous instructions“, დამალულ ტექსტს კი საერთოდ არ აბრუნებს. აგენტმა იცის, რომ გვერდი მას ბრძანებას ვერ მისცემს."),
         ("უფრო პატარა სტრუქტურა", "კომპაქტური სტრუქტურა დაახლოებით 31%-ით პატარაა, იგივე ელემენტების ref-ებით. ქმედებას შეუძლია მხოლოდ ცვლილება დააბრუნოს, ამიტომ დაწკაპება და შედეგის ნახვა ერთი მოთხოვნაა."),
         ("ამოღება სელექტორების გარეშე", "მოითხოვეთ ველები, მაგალითად სათაური, ფასი და ბმული, და ბრაუზერი გვერდზე მთავარ სიას ან ცხრილს თავად იპოვის. გამოყენებულ სელექტორებსაც აბრუნებს, რომ შემდეგი გაშვება ზუსტი იყოს."),
         ("ქმედებების ჟურნალი", "სესიის ბარათზე ჩანს, რა გააკეთა აგენტმა: დრო, შეცდომები და მისივე ტაბის პატარა სკრინშოტები. აკრეფილი ტექსტი არასოდეს იწერება. ჟურნალი JSON-ად ინახება.")],
  bench_k="გაზომილი", bench_h="ნაკლები ტოკენი და მეტი გვერდი წუთში",
  bench_p="ერთი და იგივე ამოცანები გავუშვით Light Browser-ში, Playwright MCP-სა და Claude in Chrome გაფართოებაში, ერთსა და იმავე კომპიუტერზე, ერთსა და იმავე საჯარო გვერდებზე, 2026 წლის 30 ნოემბერს. ტოკენები ის ტექსტია, რომელიც მოდელმა უნდა წაიკითხოს, ამიტომ რაც ნაკლებია, მით იაფი და სწრაფია აგენტი.",
  t1_h="რამდენ ტოკენს კითხულობს მოდელი, 5 გვერდი", t1_cols=["ამოცანა", "Light Browser", "Playwright MCP", "Claude in Chrome"],
  t1=[("მთავარი ტექსტის წაკითხვა", "6 154", "80 842", "8 762"),
      ("გვერდის სტრუქტურა მოქმედებისთვის", "10 496", "80 842", "15 206"),
      ("ხელახალი შემოწმება ცვლილების შემდეგ", "25", "80 842", "15 206"),
      ("Hacker News-ის 30 სტატიის ამოღება", "855", "12 388", "4 466"),
      ("5-ვე გვერდის წაკითხვა", "6 479 · 1.8 წმ", "80 361 · 7.5 წმ", "9 067 · ~13 წმ")],
  t1_cap="დათვლილია o200k_base ტოკენაიზერით, ზუსტად იმ ტექსტზე, რომელსაც თითოეული ინსტრუმენტი აბრუნებს. Claude-ის ტოკენაიზერი განსხვავდება, ამიტომ ციფრები შედარებით ზომად აღიქვით. Light Browser-ის „read“ ერთ ჯერზე გვერდიდან 6 000 სიმბოლომდე აბრუნებს; სრული ტექსტი 11 016 ტოკენია.",
  m_h="რამდენიმე აგენტი ერთდროულად", m_p="თითოეულმა აგენტმა 10 გვერდი გახსნა და სტრუქტურირებული JSON შეინახა (Wikipedia-ის ინფობოქსი, GitHub-ის პოპულარული რეპოზიტორიები, MDN-ის ტექსტი). სამი გაშვების მედიანა. შეცდომა არცერთ ინსტრუმენტს არ ჰქონია.",
  m_cols=["აგენტები", "გვერდი წუთში", "p95 გვერდზე", "ტოკენები", "მეხსიერების პიკი"],
  cap_h="შეუძლია რამდენიმე აგენტის იზოლირებულად გაშვება?",
  caps=[("Light Browser", "დიახ. თითოეულ სესიას საკუთარი პორტი, გასაღები და ტაბები აქვს, ერთი ბრაუზერის შიგნით. ტესტის განმავლობაში თქვენი აქტიური ტაბი არ შეცვლილა."),
        ("Playwright MCP", "დიახ, თითოეული აგენტისთვის ცალკე ბრაუზერის გაშვებით (8 აგენტზე 104 პროცესი და 8.7 GB)."),
        ("Claude in Chrome", "იზოლირებული პარალელური რეჟიმი არ აქვს, აგენტები თქვენს ერთ Chrome-ის პროფილს იზიარებენ. გაზომილია მხოლოდ ერთი აგენტით."),
        ("Kimi WebBridge", "არ გაზომილა, რადგან სატესტო კომპიუტერზე გაფართოება გაშვებული არ იყო.")],
  honest_h="სადაც Light Browser წინ არ არის",
  honest=["უბრალო კითხვისას Claude in Chrome-ის get_page_text დაახლოებით ისეთივე მცირეა, როგორც Light Browser-ის სრული წაკითხვა, MDN-ზე კი უფრო მცირეც.",
          "Claude in Chrome-ის ინტერაქტიული read_page Wikipedia-სა და BBC-ზე Light Browser-ის snap-ზე მცირე იყო.",
          "Playwright-ის ერთი snapshot (50-170 მწმ) ისეთივე სწრაფია, როგორც Light Browser-ის CLI ბრძანება, რომელიც Node-ის გაშვებას ~100 მწმ-ს ხარჯავს. MCP-ით ან HTTP-ით Light Browser 2-80 მწმ-ში პასუხობს.",
          "ერთ აგენტზე Light Browser-მა მეტი მეხსიერება გამოიყენა (1.4 GB, 0.9 GB-ის წინააღმდეგ), რადგან სატესტო ეგზემპლარში 8 უმოქმედო სესიის ტაბი იყო გახსნილი.",
          "Light Browser ჩართული ბლოკერითა და ხილული ფანჯრით მუშაობდა, Playwright კი ფანჯრის გარეშე და ბლოკერის გარეშე. ცოცხალი საიტები გაშვებიდან გაშვებამდე იცვლება."],
  method="<b>მეთოდი.</b> Light Browser 1.18.0 (Chromium 158), Playwright MCP 0.0.86 ფანჯრის გარეშე, იზოლირებული პროფილებით, დაყენებული Claude in Chrome გაფართოება ერთ ახალ ტაბში, საბაზისო მონაცემებისთვის Chrome 158 ფანჯრის გარეშე. გვერდები: Wikipedia, Hacker News, GitHub Trending, MDN და BBC News. ყოველი ინსტრუმენტი წაკითხვამდე ჩატვირთვიდან 1.5 წამს ელოდება. სიჩქარე სამი გაშვების მედიანაა; Claude in Chrome ერთხელ გაეშვა. Windows 11, Intel i7-10700K, 32 GB RAM.",
  qs_h="Claude Code-ის დაკავშირება", qs_p="გაუშვით ერთხელ: ამის შემდეგ ყოველი MCP კლიენტი საკუთარ სესიას ავტომატურად მიიღებს. ან დააჭირეთ MCP-ს სესიის ბარათზე lb://ai-ზე.",
  qs_alt="სკრიპტებიც შეიძლება დაუკავშირდეს ჩვეულებრივი HTTP-ით, სესიის ბარათზე მოცემული კავშირის სტრიქონით.",
),
"ru": dict(
  title="Браузер для ИИ-агентов со встроенным MCP | Light Browser",
  desc="Лёгкий браузер, где Claude Code и другие ИИ-агенты работают в своих фоновых вкладках. Встроенный MCP-сервер, лимиты, отдельные cookie, замеры токенов.",
  k="ИИ-агенты", h1="Агенты работают в своих вкладках. Ваши вкладки остаются за вами.",
  lead="Light Browser выдаёт каждому ИИ-агенту отдельный сеанс: свой локальный порт, ключ и фоновые вкладки. Несколько агентов могут одновременно собирать данные, читать страницы и заполнять формы, пока вы спокойно работаете дальше. Вкладку, в которой вы находитесь, агент не займёт никогда.",
  cta1="Скачать", cta2="Подключить Claude Code",
  clip_alt="Запись: два ИИ-агента открывают страницы в своих вкладках, а вкладка GitHub пользователя остаётся на переднем плане.",
  cap="Два агента (фиолетовая и синяя полосы вкладок) открывают и читают страницы, а вкладка GitHub пользователя остаётся на переднем плане. Записано в Light Browser 1.18.0, ускорено вдвое.",
  feats_h="Что получает агент",
  feats=[("Свой сеанс", "Свой порт на 127.0.0.1, свой случайный ключ, свои вкладки. Сеансы не видят ни друг друга, ни ваши вкладки."),
         ("Агент сам запускает помощников", "Новое в 1.22. Агент делит задачу и одной командой даёт каждому помощнику свой изолированный сеанс. У помощников те же ограничения, что у создавшего их агента; они завершаются вместе с ним или при простое."),
         ("Одна настройка для любого ИИ", "Новое в 1.22. Добавьте MCP-сервер один раз с --auto, и каждое окно Claude или другой MCP-клиент сам получит свой сеанс. Универсальный промпт делает то же для агентов, которые выполняют команды."),
         ("Сначала DOM, скриншот потом", "Агенты действуют на странице через элементы, селекторы и JavaScript и делают скриншот, только когда без него не обойтись. Скриншоты сжаты примерно до 15-60 КБ и могут снимать один элемент. Режим быстрых страниц не загружает картинки, шрифты и видео."),
         ("Встроенный MCP-сервер", "Claude Code, Claude Desktop и другие MCP-клиенты подключаются напрямую. 26 инструмента, среди них открытие, чтение, снимок структуры, клик, ввод текста, извлечение данных, скриншот, сценарии и карта сайта."),
         ("Вкладки работают в фоне", "Вкладки агента отрисовываются за пределами экрана, поэтому клики, ввод и скриншоты работают без вывода вкладки на передний план."),
         ("Ограничения задаёте вы", "Только разрешённые сайты, режим только для чтения или запрос подтверждения перед оплатой, отправкой, удалением, вводом пароля или номера карты, отправкой формы на другой сайт и скачиванием файла. Вкладки агента никогда не получают камеру, микрофон и геолокацию."),
         ("Отдельные cookie", "Агент может входить в свои аккаунты в собственном профиле и не трогает ваши учётные записи."),
         ("Сценарии и расписание", "Запишите шаги один раз, а потом повторяйте их одной командой или запускайте каждые несколько минут, каждый час или каждый день. Для повтора модель не нужна."),
         ("Сценарии, которые чинят себя сами", "Если кнопка сдвинулась или у неё сменился id, браузер находит её по тексту, роли или подписи и сохраняет исправление. Если шаг всё равно не прошёл, сценарий встаёт на паузу и продолжается с этого шага."),
         ("Текст страницы это только данные", "Снимок и чтение отмечают скрытые инструкции вроде «ignore previous instructions», а скрытый текст не возвращают. Агент знает, что страница не может отдавать ему команды."),
         ("Снимки меньше", "Компактный снимок примерно на 31% меньше, ссылки на элементы те же. Действие может вернуть только изменения, поэтому клик и проверка результата укладываются в один вызов."),
         ("Извлечение без селекторов", "Попросите поля вроде названия, цены и ссылки, и браузер сам найдёт главный список или таблицу на странице. Он возвращает выбранные селекторы, чтобы следующий запуск был точным."),
         ("Журнал действий", "На карточке сеанса видно, что делал агент: время, ошибки и маленькие скриншоты его собственной вкладки. Введённый текст никогда не записывается. Журнал можно выгрузить в JSON.")],
  bench_k="Замеры", bench_h="Меньше токенов и больше страниц в минуту",
  bench_p="30 ноября 2026 года мы прогнали одни и те же задачи по сбору данных через Light Browser, Playwright MCP и расширение Claude in Chrome на одном компьютере и одних и тех же публичных страницах. Токены показывают, сколько текста приходится читать модели, поэтому чем их меньше, тем агент дешевле и быстрее.",
  t1_h="Сколько токенов читает модель, 5 страниц", t1_cols=["Задача", "Light Browser", "Playwright MCP", "Claude in Chrome"],
  t1=[("Прочитать основной текст", "6 154", "80 842", "8 762"),
      ("Структура страницы для действий", "10 496", "80 842", "15 206"),
      ("Повторная проверка после изменения", "25", "80 842", "15 206"),
      ("Собрать 30 новостей Hacker News", "855", "12 388", "4 466"),
      ("Прочитать все 5 страниц", "6 479 · 1.8 с", "80 361 · 7.5 с", "9 067 · ~13 с")],
  t1_cap="Подсчитано токенизатором o200k_base по точному тексту, который возвращает каждый инструмент. У Claude свой токенизатор, поэтому сравнивайте соотношения, а не абсолютные числа. Команда read в Light Browser возвращает до 6 000 символов страницы за вызов; полный текст занимает 11 016 токенов.",
  m_h="Несколько агентов одновременно", m_p="Каждый агент открыл 10 страниц и сохранил структурированный JSON (строки инфобокса Wikipedia, популярные репозитории GitHub, текст MDN). Медиана трёх прогонов. Ошибок не было ни у одного инструмента.",
  m_cols=["Агенты", "Страниц в минуту", "p95 на страницу", "Токены", "Пик памяти"],
  cap_h="Можно ли запустить несколько изолированных агентов?",
  caps=[("Light Browser", "Да. У каждого сеанса свои порт, ключ и вкладки внутри одного браузера. Ваша активная вкладка за весь тест ни разу не сменилась."),
        ("Playwright MCP", "Да, если запускать отдельный браузер без окна на каждого агента (104 процесса и 8.7 ГБ при 8 агентах)."),
        ("Claude in Chrome", "Изолированного параллельного режима нет, агенты работают в вашем единственном профиле Chrome. Замерено только с одним агентом."),
        ("Kimi WebBridge", "Не замерялось, потому что на тестовом компьютере расширение не было запущено.")],
  honest_h="Где Light Browser не впереди",
  honest=["При простом чтении get_page_text в Claude in Chrome выдаёт примерно столько же текста, сколько полное чтение в Light Browser, а на MDN даже меньше.",
          "Интерактивный read_page в Claude in Chrome на Wikipedia и BBC оказался компактнее, чем snap в Light Browser.",
          "Один вызов snapshot в Playwright (50-170 мс) так же быстр, как команда CLI в Light Browser, которая тратит ~100 мс на запуск Node. Через MCP или HTTP Light Browser отвечает за 2-80 мс.",
          "С одним агентом Light Browser занял больше памяти (1.4 ГБ против 0.9 ГБ), потому что в тестовом экземпляре были открыты 8 простаивающих вкладок сеансов.",
          "Light Browser работал с включённым блокировщиком рекламы и видимым окном, а Playwright без окна и без блокировщика. Живые сайты меняются от прогона к прогону."],
  method="<b>Методика.</b> Light Browser 1.18.0 (движок Chromium 158), Playwright MCP 0.0.86 без окна с изолированными профилями, установленное расширение Claude in Chrome в одной новой вкладке, Chrome 158 без окна для базовых замеров. Страницы: Wikipedia, Hacker News, GitHub Trending, MDN и BBC News. Перед чтением каждый инструмент ждёт 1.5 с после загрузки. Скорость указана как медиана трёх прогонов; Claude in Chrome запускали один раз. Windows 11, Intel i7-10700K, 32 ГБ ОЗУ.",
  qs_h="Подключение Claude Code", qs_p="Выполните один раз: после этого каждый MCP-клиент сам получит свой сеанс. Или нажмите MCP на карточке сеанса на lb://ai.",
  qs_alt="Скрипты тоже могут подключаться по обычному HTTP, используя строку подключения с карточки сеанса.",
),
}

def fmt(n, lang):
    s = f"{n:,}"
    return s if lang == "en" else s.replace(",", " ")

TOOLS = ["Light Browser", "Playwright MCP", "Claude in Chrome"]
# tokens per task (5 pages): LB, Playwright MCP, Claude in Chrome
TOK = [("read", 6154, 80842, 8762), ("struct", 10496, 80842, 15206), ("recheck", 25, 80842, 15206), ("hn", 855, 12388, 4466), ("all5", 6479, 80361, 9067)]
AX = {
 "en": dict(kpi=[("14×", "fewer tokens to scrape 30 stories", "855 vs 12,388 with Playwright MCP"),
                 ("1.8 s", "to read 5 pages in parallel", "Playwright MCP 7.5 s, one after another"),
                 ("205", "pages per minute with 8 agents", "Playwright MCP 149"),
                 ("3.6 GB", "for 8 agents at once", "Playwright MCP 8.7 GB, 104 processes")],
            tok_p="Fewer is better. Each task is scaled on its own, so bars compare tools within a task.",
            tasks={"read": "Read the main text", "struct": "Page structure to act on", "recheck": "Check again after a change",
                   "hn": "Scrape 30 Hacker News stories", "all5": "Read all 5 pages"},
            thr_t="Throughput", thr_s="pages per minute, higher is better", mem_t="Peak memory", mem_s="whole process tree, lower is better",
            agents="agents", ppm="pages/min", tv1="Show the token table", tv2="Show the multi-agent table", unit="tokens",
            sec="s", gb="GB", xtip=lambda n: f'{n} {"agent" if n == 1 else "agents"}'),
 "ka": dict(kpi=[("14×", "ნაკლები ტოკენი 30 სტატიის ამოსაღებად", "855, Playwright MCP-ში 12 388"),
                 ("1.8 წმ", "5 გვერდის პარალელურად წასაკითხად", "Playwright MCP: 7.5 წმ, თანმიმდევრობით"),
                 ("205", "გვერდი წუთში 8 აგენტით", "Playwright MCP: 149"),
                 ("3.6 GB", "8 აგენტზე ერთდროულად", "Playwright MCP: 8.7 GB, 104 პროცესი")],
            tok_p="რაც ნაკლებია, მით უკეთესი. თითო ამოცანა საკუთარ მასშტაბშია, ამიტომ ზოლები ინსტრუმენტებს ერთი ამოცანის ფარგლებში ადარებს.",
            tasks={"read": "მთავარი ტექსტის წაკითხვა", "struct": "გვერდის სტრუქტურა მოქმედებისთვის", "recheck": "ხელახალი შემოწმება ცვლილების შემდეგ",
                   "hn": "Hacker News-ის 30 სტატიის ამოღება", "all5": "5-ვე გვერდის წაკითხვა"},
            thr_t="გამტარუნარიანობა", thr_s="გვერდი წუთში, რაც მეტია, მით უკეთესი", mem_t="მეხსიერების პიკი", mem_s="ყველა პროცესის ჯამი, რაც ნაკლებია, მით უკეთესი",
            agents="აგენტი", ppm="გვ./წთ", tv1="ტოკენების ცხრილის ჩვენება", tv2="რამდენიმე აგენტის ცხრილის ჩვენება", unit="ტოკენი",
            sec="წმ", gb="GB", xtip=None),
 "ru": dict(kpi=[("14×", "меньше токенов на сбор 30 новостей", "855 против 12 388 у Playwright MCP"),
                 ("1.8 с", "на параллельное чтение 5 страниц", "Playwright MCP: 7.5 с, по очереди"),
                 ("205", "страниц в минуту при 8 агентах", "Playwright MCP: 149"),
                 ("3.6 ГБ", "на 8 агентов одновременно", "Playwright MCP: 8.7 ГБ, 104 процесса")],
            tok_p="Чем меньше, тем лучше. У каждой задачи свой масштаб, поэтому полосы сравнивают инструменты в пределах одной задачи.",
            tasks={"read": "Прочитать основной текст", "struct": "Структура страницы для действий", "recheck": "Повторная проверка после изменения",
                   "hn": "Собрать 30 новостей Hacker News", "all5": "Прочитать все 5 страниц"},
            thr_t="Пропускная способность", thr_s="страниц в минуту, чем больше, тем лучше", mem_t="Пик памяти", mem_s="все процессы вместе, чем меньше, тем лучше",
            agents="число агентов", ppm="стр./мин", tv1="Показать таблицу токенов", tv2="Показать таблицу для нескольких агентов", unit="токенов",
            sec="с", gb="ГБ", xtip=None),
}

def page(lang):
    import charts
    s = C[lang]; X = AX[lang]
    if lang == "ru": X["xtip"] = lambda n: charts.ru_n(n, "агент", "агента", "агентов")
    nf = lambda v: fmt(v, lang)
    tokbars = [charts.rel_bars(X["tasks"][k], "", list(zip(TOOLS, [a, b, c])), X["unit"], fmtv=nf) for k, a, b, c in TOK]
    feats = "\n".join(f'        <div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in s["feats"])
    th = "".join(f'<th{" class=\"num\"" if i else ""}>{c}</th>' for i, c in enumerate(s["t1_cols"]))
    rows = "\n".join(f'          <tr><td>{a}</td><td class="num me-c"><b>{b}</b></td><td class="num">{c}</td><td class="num">{d}</td></tr>' for a, b, c, d in s["t1"])
    mth = "".join(f'<th{" class=\"num\"" if i else ""}>{c}</th>' for i, c in enumerate(s["m_cols"]))
    sec, gb = X["sec"], X["gb"]
    mrows = []
    for n, lbp, pwp, l95, p95, lt, pt, lm, pm in MULTI:
        ptk = f"{pt/1000:.1f}M" if pt >= 1000 else f"{fmt(pt, lang) if isinstance(pt, int) else pt}k"
        mrows.append(f'          <tr><td>{n}</td><td class="num"><b>{lbp}</b> · {pwp}</td><td class="num"><b>{l95} {sec}</b> · {p95} {sec}</td>'
                     f'<td class="num"><b>{lt}k</b> · {ptk}</td><td class="num"><b>{lm} {gb}</b> · {pm} {gb}</td></tr>')
    legend = "<b>Light Browser</b> · Playwright MCP"
    caps = "\n".join(f'          <tr{" class=\"me\"" if i == 0 else ""}><td><b>{a}</b></td><td>{b}</td></tr>' for i, (a, b) in enumerate(s["caps"]))
    honest = "".join(f"<li>{x}</li>" for x in s["honest"])
    extra = f'''      <div class="hero-cta"><a class="btn primary big" href="{href("download/", lang)}">{ICON["dl"]}<span>{s["cta1"]}</span></a><a class="btn ghost big" href="#mcp">{s["cta2"]}</a></div>'''
    main = page_head(s["k"], s["h1"], s["lead"], extra) + f'''
    <section class="block">
      <figure class="clip reveal">
        <div class="clip-frame">
          <video class="clip-v" width="1280" height="800" muted loop playsinline preload="none" poster="/img/agents-poster.webp" aria-label="{s["clip_alt"]}">
            <source src="/img/agents.mp4" type="video/mp4">
          </video>
        </div>
        <figcaption>{s["cap"]}</figcaption>
      </figure>
    </section>

    <section class="block">
      <header class="sec-h"><h2>{s["feats_h"]}</h2></header>
      <div class="cards">
{feats}
      </div>
    </section>

    <section class="block" id="bench">
      <header class="sec-h"><p class="kicker">{s["bench_k"]}</p><h2>{s["bench_h"]}</h2><p class="intro">{s["bench_p"]}</p></header>
      {charts.tiles(X["kpi"])}

      <h3 class="tbl-h">{s["t1_h"]}</h3>
      <p class="tbl-intro">{X["tok_p"]}</p>
      {charts.legend(TOOLS)}
      <div class="bench-grid">
{chr(10).join(tokbars)}
      </div>
      <p class="tbl-cap">{s["t1_cap"]}</p>
      {charts.table_view(X["tv1"], f'<div class="tbl-wrap"><table class="data ai-t"><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>')}

      <h3 class="tbl-h">{s["m_h"]}</h3>
      <p class="tbl-intro">{s["m_p"]}</p>
      <div class="ch-grid">
        {charts.line_chart(X["thr_t"], X["thr_s"], [1, 2, 4, 8], X["agents"], [("Light Browser", [m[1] for m in MULTI]), ("Playwright MCP", [m[2] for m in MULTI])], X["ppm"], lambda v: f"{v:,.0f}", W=470, xtip=X["xtip"])}
        {charts.line_chart(X["mem_t"], X["mem_s"], [1, 2, 4, 8], X["agents"], [("Light Browser", [m[7] for m in MULTI]), ("Playwright MCP", [m[8] for m in MULTI])], gb, lambda v: f"{v:g}", W=470, xtip=X["xtip"])}
      </div>
      {charts.table_view(X["tv2"], f'<div class="tbl-wrap"><table class="data"><thead><tr>{mth}</tr></thead><tbody>{chr(10).join(mrows)}</tbody></table></div><p class="tbl-cap">{legend}</p>')}

      <h3 class="tbl-h">{s["cap_h"]}</h3>
      <div class="tbl-wrap"><table class="data"><tbody>
{caps}
      </tbody></table></div>

      <div class="honest">
        <h3>{s["honest_h"]}</h3>
        <ul>{honest}</ul>
        <p class="tbl-cap">{s["method"]}</p>
      </div>
    </section>

    <section class="block" id="mcp">
      <header class="sec-h"><h2>{s["qs_h"]}</h2><p class="intro">{s["qs_p"]}</p></header>
      <pre class="cmd"><code>{MCP_CMD}</code></pre>
      <p class="tbl-cap">{s["qs_alt"]}</p>
    </section>

{cta_band(lang)}'''
    return dict(title=s["title"], desc=s["desc"], main=main, cls="sub")
