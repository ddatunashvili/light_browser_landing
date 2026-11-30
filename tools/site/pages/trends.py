SLUG = "trends/"

# Community statistics. The page is a static shell; /trends.js fetches the numbers from
# the stats API (back.lightbrowser.net, contract: GET /v1/stats/overview, /sites, /country/:cc)
# and draws everything client side. /trends/?mock=1 uses data/trends-mock.json instead.
import hashlib, json, os
from core import ROOT, href, cta_band, page_head, esc

C = {
"en": dict(
  title="Top sites and browsing trends | Light Browser",
  desc="The sites Light Browser users open most, by day, category and country. Domain counts only, with no IP addresses, search terms or user IDs stored.",
  k="Community statistics", h1="Sites people open in Light Browser",
  lead="Daily report counts from shared site suggestions, by site, category and country. Search for a site to see how often it comes up.",
  note="Counts of domains only. No IP addresses, search terms or accounts are stored.", note_l="What is counted",
  about_h="What these numbers are",
  about=["Each report is one domain, such as youtube.com. The page address is not part of it.",
         "The country comes from the IP address at the moment of the report. The server keeps the two-letter country code and discards the IP address.",
         "Sites with fewer than 5 reports and countries with fewer than 10 reports in the chosen period are hidden.",
         "No search terms, accounts or device IDs are collected for these statistics.",
         "Reports come from shared site suggestions, which is on by default. You can turn it off in Settings."],
  about_l="Privacy: what Light Browser sends and when",
  cta_t="Add your browsing to the count", cta_p="Light Browser is free for Windows 10 / 11 and Linux. Shared site suggestions can be turned off at any time.",
),
"ka": dict(
  title="პოპულარული საიტები და ტენდენციები | Light Browser",
  desc="რომელ საიტებს ხსნიან Light Browser-ის მომხმარებლები ყველაზე ხშირად, დღეების, კატეგორიებისა და ქვეყნების მიხედვით. მხოლოდ დომენები, IP მისამართების გარეშე.",
  k="მომხმარებელთა სტატისტიკა", h1="საიტები, რომლებსაც Light Browser-ში ხსნიან",
  lead="საიტების საერთო შეთავაზებებიდან მიღებული ანგარიშების დღიური რაოდენობა საიტების, კატეგორიებისა და ქვეყნების მიხედვით. მოძებნეთ საიტი და ნახეთ, რამდენად ხშირად ჩნდება.",
  note="ითვლება მხოლოდ დომენები. IP მისამართები, საძიებო სიტყვები და მომხმარებლის ანგარიშები არ ინახება.", note_l="რა ითვლება",
  about_h="რას ნიშნავს ეს რიცხვები",
  about=["თითო ანგარიში ერთი დომენია, მაგალითად youtube.com. გვერდის მისამართი მასში არ შედის.",
         "ქვეყანა ანგარიშის მომენტში IP მისამართით დგინდება. სერვერი ინახავს ქვეყნის ორასოიან კოდს, IP მისამართს კი არ ინახავს.",
         "არჩეულ პერიოდში 5-ზე ნაკლები ანგარიშის მქონე საიტები და 10-ზე ნაკლები ანგარიშის მქონე ქვეყნები არ ჩანს.",
         "ამ სტატისტიკისთვის არ გროვდება საძიებო სიტყვები, მომხმარებლის ანგარიშები და მოწყობილობის იდენტიფიკატორები.",
         "ანგარიშები მოდის საიტების საერთო შეთავაზებებიდან, რომლებიც ნაგულისხმევად ჩართულია. მათი გამორთვა პარამეტრებში შეგიძლიათ."],
  about_l="კონფიდენციალურობა: რას აგზავნის Light Browser და როდის",
  cta_t="შეუერთდით სტატისტიკას", cta_p="Light Browser უფასოა Windows 10 / 11-ისა და Linux-ისთვის. საიტების საერთო შეთავაზებები ნებისმიერ დროს შეგიძლიათ გამორთოთ.",
),
"ru": dict(
  title="Популярные сайты и тренды пользователей | Light Browser",
  desc="Какие сайты чаще всего открывают в Light Browser: по дням, категориям и странам. Только домены, без IP-адресов, поисковых запросов и ID пользователей.",
  k="Статистика сообщества", h1="Какие сайты открывают в Light Browser",
  lead="Ежедневное число отчётов из общих подсказок сайтов по сайтам, категориям и странам. Найдите сайт и посмотрите, как часто он встречается.",
  note="Считаются только домены. IP-адреса, поисковые запросы и аккаунты не хранятся.", note_l="Что считается",
  about_h="Что означают эти цифры",
  about=["Каждый отчёт содержит один домен, например youtube.com. Адрес страницы в него не входит.",
         "Страна определяется по IP-адресу в момент отчёта. Сервер хранит только двухбуквенный код страны, а IP-адрес отбрасывает.",
         "Сайты, у которых меньше 5 отчётов за выбранный период, и страны, у которых меньше 10, не показываются.",
         "Для этой статистики не собираются поисковые запросы, аккаунты и идентификаторы устройств.",
         "Отчёты приходят из общих подсказок сайтов. Эта настройка включена по умолчанию, её можно отключить в настройках."],
  about_l="Приватность: что и когда отправляет Light Browser",
  cta_t="Добавьте свои сайты в статистику", cta_p="Light Browser бесплатен для Windows 10 / 11 и Linux. Общие подсказки сайтов можно отключить в любой момент.",
),
}

# Strings trends.js needs, handed over as JSON. {n}, {x}, {date}, {time}, {country} are filled in by the script.
# Plural lists: en [one, other], ka [all], ru [one, few, many].
UI = {
"en": dict(
  range="Period", ranges={"7d": "7 days", "30d": "30 days", "90d": "90 days", "365d": "1 year", "all": "All time"},
  search="Search sites", search_ph="Site name or domain, e.g. github", cat="Category", cat_all="All",
  country="Country", country_all="All countries",
  kpi=["Sites", "Reports", "New sites", "Countries"],
  kpi_sub=["seen in this period", "in this period", "seen for the first time", "with 10 or more reports"],
  rep_t="Reports per day", rep_s="All sites, by UTC day", new_t="New sites per day", new_s="Domains reported for the first time",
  top_t="Top sites", top_s="By reports in this period", res_t="Matching sites",
  cats_t="Categories", cats_s="By reports in this period",
  geo_t="Countries", geo_s="Where reports come from. Select a country to see its top sites.",
  map="Map of reports by country", less="Fewer", more="More", none="Hidden or no reports",
  close="Close", det_sites="Top sites", det_cats="Categories",
  trend_t="Growing fastest", trend_s="Compared with the previous period of the same length",
  newest_t="Newly seen", newest_s="First reported in this period",
  growth="{x} times the previous period", new_tag="new", first="First seen {date}", updated="Updated {time}",
  mock="Sample data for testing, not real statistics", table="Daily numbers as a table", day="Day",
  empty_t="Community statistics are being set up",
  empty_p="The statistics service at back.lightbrowser.net is not answering yet. Once it is online, this page will show top sites, categories and countries from shared site suggestions.",
  empty_404="The server answered 404: the statistics address does not exist yet.",
  empty_net="The server could not be reached.",
  search_err="Search is not available right now. Try again in a minute.",
  no_match="No sites match. Sites with fewer than 5 reports in this period are hidden.",
  no_data="Not enough reports in this period yet.", unknown="Unknown",
  n_reports=["{n} report", "{n} reports"], n_sites=["{n} site", "{n} sites"], n_new=["{n} new site", "{n} new sites"],
  cats={"video": "Video", "search": "Search", "dev": "Development", "reference": "Reference", "ai": "AI", "social": "Social",
        "shopping": "Shopping", "news": "News", "music": "Music", "tools": "Tools", "games": "Games", "education": "Education",
        "finance": "Finance", "sports": "Sports", "travel": "Travel", "entertainment": "Entertainment", "other": "Other"},
),
"ka": dict(
  range="პერიოდი", ranges={"7d": "7 დღე", "30d": "30 დღე", "90d": "90 დღე", "365d": "1 წელი", "all": "სულ"},
  search="საიტის ძებნა", search_ph="სახელი ან დომენი, მაგალითად github", cat="კატეგორია", cat_all="ყველა",
  country="ქვეყანა", country_all="ყველა ქვეყანა",
  kpi=["საიტები", "ანგარიშები", "ახალი საიტები", "ქვეყნები"],
  kpi_sub=["ამ პერიოდში ნანახი", "ამ პერიოდში", "პირველად ნანახი", "10 ან მეტი ანგარიშით"],
  rep_t="ანგარიშები დღეში", rep_s="ყველა საიტი, UTC დღეების მიხედვით", new_t="ახალი საიტები დღეში", new_s="პირველად გამოგზავნილი დომენები",
  top_t="ტოპ საიტები", top_s="ანგარიშების რაოდენობით ამ პერიოდში", res_t="ნაპოვნი საიტები",
  cats_t="კატეგორიები", cats_s="ანგარიშების რაოდენობით ამ პერიოდში",
  geo_t="ქვეყნები", geo_s="საიდან მოდის ანგარიშები. აირჩიეთ ქვეყანა და ნახავთ მის ტოპ საიტებს.",
  map="ანგარიშების რუკა ქვეყნების მიხედვით", less="ნაკლები", more="მეტი", none="დამალულია ან არ არის",
  close="დახურვა", det_sites="ტოპ საიტები", det_cats="კატეგორიები",
  trend_t="ყველაზე სწრაფად მზარდი", trend_s="იმავე ხანგრძლივობის წინა პერიოდთან შედარებით",
  newest_t="ახლად გამოჩენილი", newest_s="პირველად ამ პერიოდში",
  growth="{x}-ჯერ მეტი, ვიდრე წინა პერიოდში", new_tag="ახალი", first="პირველად: {date}", updated="განახლდა {time}",
  mock="სატესტო მონაცემები, ნამდვილი სტატისტიკა არ არის", table="დღიური რიცხვები ცხრილად", day="დღე",
  empty_t="მომხმარებელთა სტატისტიკა ჯერ მზადდება",
  empty_p="სტატისტიკის სერვისი back.lightbrowser.net-ზე ჯერ არ პასუხობს. როგორც კი ჩაირთვება, აქ გამოჩნდება ტოპ საიტები, კატეგორიები და ქვეყნები საიტების საერთო შეთავაზებებიდან.",
  empty_404="სერვერმა 404 დააბრუნა: სტატისტიკის მისამართი ჯერ არ არსებობს.",
  empty_net="სერვერთან დაკავშირება ვერ მოხერხდა.",
  search_err="ძებნა ახლა მიუწვდომელია. სცადეთ ერთ წუთში.",
  no_match="შესაბამისი საიტი ვერ მოიძებნა. საიტები, რომლებსაც ამ პერიოდში 5-ზე ნაკლები ანგარიში აქვთ, დამალულია.",
  no_data="ამ პერიოდში ანგარიშები ჯერ საკმარისი არ არის.", unknown="უცნობი",
  n_reports=["{n} ანგარიში"], n_sites=["{n} საიტი"], n_new=["{n} ახალი საიტი"],
  cats={"video": "ვიდეო", "search": "ძიება", "dev": "პროგრამირება", "reference": "ცნობარი", "ai": "AI", "social": "სოციალური",
        "shopping": "შოპინგი", "news": "სიახლეები", "music": "მუსიკა", "tools": "ხელსაწყოები", "games": "თამაშები", "education": "განათლება",
        "finance": "ფინანსები", "sports": "სპორტი", "travel": "მოგზაურობა", "entertainment": "გართობა", "other": "სხვა"},
  # Intl.DisplayNames often has no Georgian region names in Chrome: these come first, the rest fall back to it
  countries=dict(x.split(" ", 1) for x in """GE საქართველო|US აშშ|RU რუსეთი|UA უკრაინა|DE გერმანია|TR თურქეთი|GB დიდი ბრიტანეთი|PL პოლონეთი|AM სომხეთი|KZ ყაზახეთი|FR საფრანგეთი|IN ინდოეთი|BR ბრაზილია|JP იაპონია|AZ აზერბაიჯანი|IT იტალია|ES ესპანეთი|NL ნიდერლანდები|BE ბელგია|CH შვეიცარია|AT ავსტრია|CZ ჩეხეთი|SK სლოვაკეთი|HU უნგრეთი|RO რუმინეთი|BG ბულგარეთი|GR საბერძნეთი|CY კვიპროსი|IL ისრაელი|IR ირანი|IQ ერაყი|SY სირია|CN ჩინეთი|KR სამხრეთ კორეა|KP ჩრდილოეთ კორეა|CA კანადა|MX მექსიკა|AR არგენტინა|CL ჩილე|CO კოლუმბია|PE პერუ|VE ვენესუელა|AU ავსტრალია|NZ ახალი ზელანდია|EG ეგვიპტე|ZA სამხრეთ აფრიკა|NG ნიგერია|KE კენია|MA მაროკო|SA საუდის არაბეთი|AE არაბთა საამიროები|QA კატარი|IE ირლანდია|PT პორტუგალია|SE შვედეთი|NO ნორვეგია|FI ფინეთი|DK დანია|IS ისლანდია|EE ესტონეთი|LV ლატვია|LT ლიტვა|BY ბელარუსი|MD მოლდოვა|RS სერბეთი|HR ხორვატია|SI სლოვენია|BA ბოსნია და ჰერცეგოვინა|ME მონტენეგრო|AL ალბანეთი|MK ჩრდილოეთ მაკედონია|UZ უზბეკეთი|KG ყირგიზეთი|TJ ტაჯიკეთი|TM თურქმენეთი|MN მონღოლეთი|PK პაკისტანი|AF ავღანეთი|BD ბანგლადეში|TH ტაილანდი|VN ვიეტნამი|ID ინდონეზია|MY მალაიზია|SG სინგაპური|PH ფილიპინები|TW ტაივანი|LU ლუქსემბურგი|MT მალტა|JO იორდანია|LB ლიბანი|KW ქუვეითი|OM ომანი|YE იემენი|DZ ალჟირი|TN ტუნისი|LY ლიბია|ET ეთიოპია|NP ნეპალი|LK შრი-ლანკა""".split("|")),
),
"ru": dict(
  range="Период", ranges={"7d": "7 дней", "30d": "30 дней", "90d": "90 дней", "365d": "1 год", "all": "Всё время"},
  search="Поиск сайтов", search_ph="Название или домен, например github", cat="Категория", cat_all="Все",
  country="Страна", country_all="Все страны",
  kpi=["Сайты", "Отчёты", "Новые сайты", "Страны"],
  kpi_sub=["за этот период", "за этот период", "появились впервые", "с 10 и более отчётами"],
  rep_t="Отчёты по дням", rep_s="Все сайты, по дням UTC", new_t="Новые сайты по дням", new_s="Домены, о которых сообщили впервые",
  top_t="Топ сайтов", top_s="По числу отчётов за период", res_t="Найденные сайты",
  cats_t="Категории", cats_s="По числу отчётов за период",
  geo_t="Страны", geo_s="Откуда приходят отчёты. Выберите страну, чтобы увидеть её топ сайтов.",
  map="Карта отчётов по странам", less="Меньше", more="Больше", none="Скрыто или нет данных",
  close="Закрыть", det_sites="Топ сайтов", det_cats="Категории",
  trend_t="Быстрее всего растут", trend_s="По сравнению с предыдущим периодом той же длины",
  newest_t="Недавно появились", newest_s="Впервые за этот период",
  growth="В {x} раза больше, чем в прошлом периоде", new_tag="новый", first="Впервые: {date}", updated="Обновлено {time}",
  mock="Тестовые данные, не настоящая статистика", table="Данные по дням в таблице", day="День",
  empty_t="Статистика сообщества пока настраивается",
  empty_p="Сервис статистики на back.lightbrowser.net ещё не отвечает. Когда он заработает, здесь появятся топ сайтов, категории и страны из общих подсказок сайтов.",
  empty_404="Сервер ответил 404: адреса статистики пока нет.",
  empty_net="Не удалось связаться с сервером.",
  search_err="Поиск сейчас недоступен. Попробуйте через минуту.",
  no_match="Ничего не найдено. Сайты, у которых меньше 5 отчётов за период, скрыты.",
  no_data="За этот период пока мало отчётов.", unknown="Неизвестно",
  n_reports=["{n} отчёт", "{n} отчёта", "{n} отчётов"], n_sites=["{n} сайт", "{n} сайта", "{n} сайтов"],
  n_new=["{n} новый сайт", "{n} новых сайта", "{n} новых сайтов"],
  cats={"video": "Видео", "search": "Поиск", "dev": "Разработка", "reference": "Справочники", "ai": "ИИ", "social": "Соцсети",
        "shopping": "Покупки", "news": "Новости", "music": "Музыка", "tools": "Инструменты", "games": "Игры", "education": "Образование",
        "finance": "Финансы", "sports": "Спорт", "travel": "Путешествия", "entertainment": "Развлечения", "other": "Другое"},
),
}

NOSCRIPT = {"en": "This page needs JavaScript to load the statistics.",
            "ka": "სტატისტიკის ჩასატვირთად ამ გვერდს JavaScript სჭირდება.",
            "ru": "Для загрузки статистики нужен JavaScript."}

def _ver():
    p = os.path.join(ROOT, "trends.js")
    return hashlib.sha1(open(p, "rb").read()).hexdigest()[:10] if os.path.exists(p) else "0"

def _sk_card(h=220):
    return f'<figure class="ch-card tr-sk"><figcaption><span class="sk sk-t"></span><span class="sk sk-s"></span></figcaption><div class="sk sk-box" style="height:{h}px"></div></figure>'

def page(lang):
    s, u = C[lang], UI[lang]
    ranges = "".join(f'<button type="button" data-range="{k}" aria-pressed="{"true" if k == "30d" else "false"}">{v}</button>' for k, v in u["ranges"].items())
    kpis = "".join(f'<li><b class="sk sk-n"></b><span class="kl">{l}</span><span class="kc">{c}</span></li>' for l, c in zip(u["kpi"], u["kpi_sub"]))
    about = "".join(f"<li>{x}</li>" for x in s["about"])
    ui_json = json.dumps(u, ensure_ascii=False).replace("</", "<\\/")
    extra = (f'      <p class="tr-note">{s["note"]} <a href="#about-data">{s["note_l"]}</a></p>')
    main = page_head(s["k"], s["h1"], s["lead"], extra) + f'''
    <section class="block first tr" id="trends" data-api="https://back.lightbrowser.net" data-mock="/data/trends-mock.json" aria-busy="true">
      <div class="tr-controls">
        <div class="tr-seg" role="group" aria-label="{u["range"]}">{ranges}</div>
        <label class="tr-search"><span class="vh">{u["search"]}</span>
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
          <input id="tr-q" type="search" placeholder="{esc(u["search_ph"])}" autocomplete="off" spellcheck="false" maxlength="80"></label>
        <label class="tr-sel"><span class="vh">{u["country"]}</span><select id="tr-country"><option value="">{u["country_all"]}</option></select></label>
      </div>
      <div class="tr-chips" id="tr-chips" role="group" aria-label="{u["cat"]}"></div>
      <p class="tr-status" id="tr-status" aria-live="polite"></p>

      <div id="tr-dash">
        <ul class="kpis tr-kpis" id="tr-kpis">{kpis}</ul>
        <div class="ch-grid" id="tr-lines">{_sk_card()}{_sk_card()}</div>
        <div class="tr-grid2">
          <div id="tr-top">{_sk_card(420)}</div>
          <div id="tr-cats">{_sk_card(420)}</div>
        </div>
        <div class="tr-geo" id="tr-geo">{_sk_card(360)}{_sk_card(360)}</div>
        <div id="tr-detail" class="tr-detail" hidden tabindex="-1"></div>
        <div class="tr-grid2">
          <div id="tr-trend">{_sk_card(300)}</div>
          <div id="tr-new">{_sk_card(300)}</div>
        </div>
      </div>

      <div id="tr-empty" class="tr-empty" hidden>
        <h2>{u["empty_t"]}</h2>
        <p>{u["empty_p"]}</p>
        <p class="tr-why" id="tr-why"></p>
      </div>
      <noscript><p class="tr-empty">{NOSCRIPT[lang]}</p></noscript>
      <script type="application/json" id="trends-i18n">{ui_json}</script>
    </section>

    <section class="block" id="about-data">
      <div class="honest"><h3>{s["about_h"]}</h3><ul>{about}</ul>
        <a href="{href("privacy/", lang)}">{s["about_l"]} <span aria-hidden="true">→</span></a></div>
    </section>
{cta_band(lang, s["cta_t"], s["cta_p"])}
    <script src="/trends.js?v={_ver()}" defer></script>'''
    return dict(title=s["title"], desc=s["desc"], main=main, cls="sub")
