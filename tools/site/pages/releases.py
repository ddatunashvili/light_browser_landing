# /releases/: every GitHub release, rendered client-side by /releases.js into #releases.
# app.js fills the download buttons (download, portable, deb, tgz) and version/details.
import core
from core import ICON, GH, REPO_URL, href, page_head

SLUG = "releases/"

C = {
"en": dict(
  title="Light Browser release notes | Version history and downloads",
  desc="Every Light Browser version with its changes, plus the Windows installer, portable .exe and Linux downloads, each with a SHA-256 checksum.",
  kicker="Release notes", h1="Releases and updates",
  lead="Light Browser looks for updates by itself, checks every download against its SHA-256 checksum and installs it quietly. This page lists every version with its notes and files.",
  dl="Download latest", portable="Portable .exe", deb="Linux .deb", tgz="Linux tarball", latest="latest",
  how_h="How updating works",
  how=[
    "<b>Automatic.</b> The Windows browser checks GitHub about 15 seconds after launch and then every hour. A newer version downloads in the background, its checksum is verified, and it installs when you step away from the PC or close the browser, then comes back with your tabs.",
    "<b>Manual.</b> Open the <code>⋮</code> menu → <b>Check for updates</b> (also on the <b>About</b> page), or download any version below and run it over the existing install.",
    "<b>Ad filters</b> update separately, every 6 hours, without a new browser version. <code>⋮</code> → <b>Update ad filters now</b> forces a refresh.",
    "<b>Portable</b> builds never replace themselves. Download the new <code>LightBrowser.exe</code> and swap it for the old one.",
    "<b>Linux.</b> Each release ships a <code>.deb</code> and a tarball. The app shows a notice when a newer version exists; install the new <code>.deb</code> with <code>sudo apt install ./lightbrowser_*.deb</code>.",
  ],
  more='Checksums, system requirements and install help are on the <a href="{dl}">download page</a>.',
  loading="Loading releases from GitHub…",
  noscript=f'JavaScript is off. See the releases on <a href="{REPO_URL}/releases">GitHub</a>.',
),
"ka": dict(
  title="Light Browser-ის ვერსიები | ცვლილებები და ჩამოტვირთვა",
  desc="Light Browser-ის ყველა ვერსია და მისი ცვლილებები: Windows-ის ინსტალერი, პორტატული .exe და Linux-ის ფაილები SHA-256 საკონტროლო ჯამებით.",
  kicker="ვერსიები", h1="ვერსიები და განახლებები",
  lead="Light Browser განახლებებს თავად ეძებს, ყოველ ჩამოტვირთვას SHA-256 საკონტროლო ჯამით ამოწმებს და ჩუმად აყენებს. აქ ნახავთ ყველა ვერსიას, მის ცვლილებებსა და ფაილებს.",
  dl="უახლესი ვერსიის ჩამოტვირთვა", portable="პორტატული .exe", deb="Linux .deb", tgz="Linux-ის არქივი", latest="უახლესი",
  how_h="როგორ ახლდება ბრაუზერი",
  how=[
    "<b>ავტომატურად.</b> Windows-ის ბრაუზერი GitHub-ს გაშვებიდან დაახლოებით 15 წამში, შემდეგ კი ყოველ საათში ამოწმებს. ახალი ვერსია ფონურად ჩამოიტვირთება, საკონტროლო ჯამით მოწმდება და მაშინ დგება, როცა კომპიუტერს მოშორდებით ან ბრაუზერს დახურავთ. ამის შემდეგ ბრაუზერი თქვენივე ტაბებით ბრუნდება.",
    "<b>ხელით.</b> გახსენით <code>⋮</code> მენიუ → <b>Check for updates</b> (ეს ღილაკი <b>About</b> გვერდზეცაა), ან ქვემოთ ჩამოტვირთეთ სასურველი ვერსია და ძველზე დააყენეთ.",
    "<b>რეკლამის ფილტრები</b> ცალკე, ყოველ 6 საათში ახლდება. ახალი ვერსია ამისთვის საჭირო არ არის. დაუყოვნებლივ განსაახლებლად: <code>⋮</code> → <b>Update ad filters now</b>.",
    "<b>პორტატული ვერსია</b> საკუთარ თავს არასოდეს ანაცვლებს: ჩამოტვირთეთ ახალი <code>LightBrowser.exe</code> და ძველი ჩაანაცვლეთ.",
    "<b>Linux.</b> ყოველ ვერსიას აქვს <code>.deb</code> და არქივი. ახალი ვერსიის გამოსვლისას აპი შეგატყობინებთ. დასაყენებლად: <code>sudo apt install ./lightbrowser_*.deb</code>.",
  ],
  more='საკონტროლო ჯამები, სისტემური მოთხოვნები და დაყენების ინსტრუქცია <a href="{dl}">ჩამოტვირთვის გვერდზეა</a>.',
  loading="ვერსიების სია იტვირთება…",
  noscript=f'JavaScript გამორთულია. ვერსიები ნახეთ <a href="{REPO_URL}/releases">GitHub-ზე</a>.',
),
"ru": dict(
  title="Версии Light Browser | История изменений и загрузки",
  desc="Все версии браузера Light Browser и что в них изменилось: установщик и портативный .exe для Windows, пакеты для Linux и контрольные суммы SHA-256.",
  kicker="Версии", h1="Версии и обновления",
  lead="Light Browser сам ищет обновления, проверяет каждую загрузку по контрольной сумме SHA-256 и тихо её устанавливает. Здесь собраны все версии с описанием изменений и файлами.",
  dl="Скачать последнюю", portable="Портативный .exe", deb="Linux .deb", tgz="Архив для Linux", latest="последняя",
  how_h="Как работает обновление",
  how=[
    "<b>Автоматически.</b> Браузер для Windows проверяет GitHub примерно через 15 секунд после запуска и затем каждый час. Новая версия скачивается в фоне, проходит проверку контрольной суммы и устанавливается, когда вы отходите от компьютера или закрываете браузер. После этого браузер открывается с вашими вкладками.",
    "<b>Вручную.</b> Откройте меню <code>⋮</code> → <b>Check for updates</b> (эта кнопка есть и на странице <b>About</b>) или скачайте любую версию ниже и установите её поверх текущей.",
    "<b>Фильтры рекламы</b> обновляются отдельно, каждые 6 часов, без новой версии браузера. Обновить их сразу можно через <code>⋮</code> → <b>Update ad filters now</b>.",
    "<b>Портативная версия</b> никогда не заменяет сама себя. Скачайте новый <code>LightBrowser.exe</code> и замените им старый.",
    "<b>Linux.</b> В каждом выпуске есть <code>.deb</code> и архив. Когда выходит новая версия, приложение показывает уведомление. Новый <code>.deb</code> ставится командой <code>sudo apt install ./lightbrowser_*.deb</code>.",
  ],
  more='Контрольные суммы, системные требования и помощь с установкой есть на <a href="{dl}">странице загрузки</a>.',
  loading="Загружаем список версий с GitHub…",
  noscript=f'JavaScript выключен. Версии можно посмотреть на <a href="{REPO_URL}/releases">GitHub</a>.',
),
}


def page(lang):
    s = C[lang]
    extra = f'''      <div class="hero-cta">
        <a id="download" class="btn primary" href="{GH}/download/LightBrowser-Setup.exe">{ICON["dl"]}<span>{s["dl"]}</span></a>
        <a id="portable" class="btn ghost" href="{GH}/download/LightBrowser.exe">{s["portable"]}</a>
        <a id="deb" class="btn ghost" href="{GH}">{s["deb"]}</a>
        <a id="tgz" class="btn ghost" href="{GH}">{s["tgz"]}</a>
      </div>
      <p class="rl-meta"><span id="version" class="badge">{s["latest"]}</span> <span id="details">Windows 64-bit</span> <span id="linux-details">Linux amd64</span></p>'''
    how = "\n".join(f"        <li>{x}</li>" for x in s["how"])
    main = page_head(s["kicker"], s["h1"], s["lead"], extra) + f'''
    <section class="howto">
      <h2>{s["how_h"]}</h2>
      <ul>
{how}
      </ul>
      <p class="tbl-cap">{s["more"].format(dl=href("download/", lang))}</p>
    </section>

    <section id="releases" class="releases" aria-live="polite">
      <p class="muted">{s["loading"]}</p>
      <noscript><p>{s["noscript"]}</p></noscript>
    </section>
    <script src="/releases.js?v={core.V}"></script>'''
    ld = [{"@type": "CollectionPage", "@id": "https://lightbrowser.net" + href(SLUG, lang) + "#list", "name": s["h1"],
           "about": {"@id": "https://lightbrowser.net/#app"}, "inLanguage": lang}]
    return dict(title=s["title"], desc=s["desc"], main=main, cls="sub rl-page", ld=ld)
