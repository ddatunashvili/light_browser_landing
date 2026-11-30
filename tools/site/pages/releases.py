# /releases/ — every GitHub release, rendered client-side by /releases.js into #releases.
# app.js fills the download buttons (download, portable, deb, tgz) and version/details.
import core
from core import ICON, GH, REPO_URL, href, page_head

SLUG = "releases/"

C = {
"en": dict(
  title="Release notes and updates — Light Browser",
  desc="Every Light Browser release: version history, what changed, and installer, portable and Linux downloads with SHA-256 checksums. The browser updates itself; download any version here.",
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
  title="ვერსიები და განახლებები — Light Browser",
  desc="Light Browser-ის ყველა ვერსია: ისტორია, რა შეიცვალა, ინსტალერის, პორტატული და Linux-ის ფაილები SHA-256 საკონტროლო ჯამებით. ბრაუზერი თავად ახლდება; ნებისმიერი ვერსია აქედან ჩამოტვირთეთ.",
  kicker="ვერსიები", h1="ვერსიები და განახლებები",
  lead="Light Browser განახლებებს თავად ეძებს, ყოველ ჩამოტვირთვას SHA-256 საკონტროლო ჯამით ამოწმებს და ჩუმად აყენებს. აქ ნახავთ ყველა ვერსიას, მის ცვლილებებსა და ფაილებს.",
  dl="უახლესი ვერსიის ჩამოტვირთვა", portable="პორტატული .exe", deb="Linux .deb", tgz="Linux-ის არქივი", latest="უახლესი",
  how_h="როგორ ახლდება ბრაუზერი",
  how=[
    "<b>ავტომატურად.</b> Windows-ის ბრაუზერი GitHub-ს გაშვებიდან დაახლოებით 15 წამში, შემდეგ კი ყოველ საათში ამოწმებს. ახალი ვერსია ფონურად ჩამოიტვირთება, საკონტროლო ჯამით მოწმდება და მაშინ დგება, როცა კომპიუტერს მოშორდებით ან ბრაუზერს დახურავთ. ამის შემდეგ ბრაუზერი თქვენივე ტაბებით ბრუნდება.",
    "<b>ხელით.</b> გახსენით <code>⋮</code> მენიუ → <b>Check for updates</b> (ეს ღილაკი <b>About</b> გვერდზეცაა), ან ქვემოთ ჩამოტვირთეთ სასურველი ვერსია და ძველზე დააყენეთ.",
    "<b>რეკლამის ფილტრები</b> ცალკე, ყოველ 6 საათში ახლდება — ახალი ვერსია ამისთვის საჭირო არ არის. დაუყოვნებლივ განსაახლებლად: <code>⋮</code> → <b>Update ad filters now</b>.",
    "<b>პორტატული ვერსია</b> საკუთარ თავს არასოდეს ანაცვლებს: ჩამოტვირთეთ ახალი <code>LightBrowser.exe</code> და ძველი ჩაანაცვლეთ.",
    "<b>Linux.</b> ყოველ ვერსიას აქვს <code>.deb</code> და არქივი. ახალი ვერსიის გამოსვლისას აპი შეგატყობინებთ. დასაყენებლად: <code>sudo apt install ./lightbrowser_*.deb</code>.",
  ],
  more='საკონტროლო ჯამები, სისტემური მოთხოვნები და დაყენების ინსტრუქცია <a href="{dl}">ჩამოტვირთვის გვერდზეა</a>.',
  loading="ვერსიების სია იტვირთება…",
  noscript=f'JavaScript გამორთულია. ვერსიები ნახეთ <a href="{REPO_URL}/releases">GitHub-ზე</a>.',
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
