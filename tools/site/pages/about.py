# /about/ and /ka/about/: who makes Light Browser, why, what we commit to, how we work.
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
  title="About Light Browser — made by 404 Friends in Tbilisi",
  desc="Light Browser is made by 404 Friends, a small independent studio in Tbilisi, Georgia. Why we build a light browser on the system engine, what we will never do, and how to reach us.",
  kicker="About", h1="A small studio building a lighter browser.",
  lead="Light Browser is made by 404 Friends, an independent software studio in Tbilisi, Georgia. We build it because we wanted a browser that stays out of the way: small, quick to start, private by default and honest about what it does.",
  why_k="Why we build it", why_h="Most browsers ship a whole engine. Your computer already has one.",
  why_p="Windows comes with Microsoft Edge WebView2, a Chromium engine that Windows keeps up to date. Linux distributions ship WebKitGTK. Light Browser is a small native shell on top of that engine, so the download is a few megabytes and the heavy part is shared with your system.",
  why=[("5.2 MB", "Use the engine you already have", "No bundled Chromium, no Electron. The Windows installer is 5.2 MB, and engine security fixes reach you through WebView2 and your Linux distribution."),
       ("30 s", "Respect the machine", "Background tabs pause after 30 seconds and free their memory after about 10 minutes. We publish how we measure it on the Performance page."),
       ("0", "Say what we do", "The browser sends no usage statistics. Every request it makes on its own is listed in the privacy policy, with the reason.")],
  fund_k="Money and commitments", fund_h="Free, with no catch built in.",
  fund_p="Light Browser is free to download and use, and the browser has no paid features. It is not paid for by advertising, by search deals or by your data. These are our commitments; each one describes how the code already works, and we will not change that quietly.",
  commits=[("We will not sell or rent your data.", "The browser has no telemetry, so there is no usage data to sell in the first place. Synced data reaches our server only as ciphertext we cannot read."),
           ("We will not take search deals that track you.", "Searches go straight to the engine you choose (Google, Bing, DuckDuckGo, Brave, Ecosia, Yandex or your own) with no partner or referral codes added."),
           ("We will not show ads of our own.", "No sponsored tiles on the new-tab page, no sponsored suggestions, no promotions in the browser."),
           ("Nobody can pay to get through the ad blocker.", "There is no paid allowlist. The blocker treats every advertiser the same way."),
           ("Your passphrase stays yours.", "Sync is end-to-end encrypted with a passphrase that never leaves your device. If we change anything about what leaves your device, we will say so in the release notes and update the privacy policy first.")],
  oss_k="Public and accountable", oss_h="A public release history and issue tracker.",
  oss_p="Light Browser is free. Every release, with its SHA-256 checksums and release notes, is published on GitHub, and you can report bugs and request features in GitHub issues.",
  oss=[("Report a bug or ask for a feature", "Open an issue on GitHub. Steps to reproduce, the browser version from its About page and your Windows version or Linux distribution help most.", ISSUES, "Open an issue"),
       ("Report a security problem", "Please do not use public issues. Use GitHub's private vulnerability reporting or email us; our security policy explains what happens next.", "security/", "Security policy"),
       ("Check what you install", "Every installer has a .sha256 file next to it, and the built-in updater refuses any file whose checksum does not match.", RELEASES, "All releases")],
  work_k="How we work", work_h="Small releases, often, and tested before they ship.",
  work=[("8 Sep 2026", "first public release, version 1.0.0"),
        ("55", "public releases on GitHub so far"),
        ("6", "releases in November 2026, versions 1.13.0 to 1.18.0"),
        ("1 hour", "how often the browser checks for an update")],
  work_p=[
    "We ship a change when it is ready rather than on a fixed calendar; some days that means several small releases. Each one is built by an automated release workflow for Windows and Linux, published on GitHub with checksums, and installed by the updater only after the checksum matches.",
    "Automated tests cover the parts where a mistake would hurt most: the sync encryption format (the Windows and Linux builds must open each other's data), the ad blocker, the updater's checksum check, the import helper, and the isolation between AI agent sessions, which checks that an agent cannot see or touch your tabs or another agent's tabs.",
    "Only the latest release is supported. Fixes go out as a new release, not as backports, and the browser updates itself."],
  contact_k="Contact", contact_h="Write to the right place.",
  contact_cols=("What it is about", "Where to write"),
  contact=[("General questions, partnerships, press", f'<a href="mailto:{MAIL}">{MAIL}</a>'),
           ("Bugs and feature requests", f'<a href="{ISSUES}" target="_blank" rel="noopener">GitHub issues</a>'),
           ("Security vulnerabilities", f'<a href="{SEC_ADV}" target="_blank" rel="noopener">Private report on GitHub</a> or <a href="mailto:{MAIL}">{MAIL}</a>'),
           ("Your data: sync account deletion, access requests", f'<a href="mailto:{MAIL}?subject=Privacy%20request">{MAIL}</a>, subject “Privacy request”, from the email address of the account'),
           ("Accessibility barriers", f'<a href="mailto:{MAIL}?subject=Accessibility">{MAIL}</a>, subject “Accessibility”')],
  contact_note="We are a small team and answer in English or Georgian, usually within a few working days.",
  ind_k="Independence", ind_h="Not affiliated with anyone whose technology we use.",
  ind_p=f"Light Browser is an independent product of 404 Friends. We are not affiliated with, sponsored by or endorsed by Microsoft, Google, Brave, the Tor Project, the EasyList authors or any other project whose open technology the browser builds on; their names appear on this site only to describe what Light Browser uses. Learn more about the studio at <a href=\"{STUDIO}\" target=\"_blank\" rel=\"noopener\">404friends.ge</a>.",
  studio_cta="Visit 404friends.ge",
),
"ka": dict(
  title="Light Browser-ის შესახებ — ქმნის 404 Friends, თბილისი",
  desc="Light Browser-ს ქმნის 404 Friends — პატარა დამოუკიდებელი სტუდია თბილისში. რატომ ვაკეთებთ მსუბუქ ბრაუზერს სისტემურ ძრავზე, რას არასოდეს გავაკეთებთ და როგორ დაგვიკავშირდეთ.",
  kicker="ჩვენ შესახებ", h1="პატარა სტუდია, რომელიც უფრო მსუბუქ ბრაუზერს ქმნის.",
  lead="Light Browser-ს ქმნის 404 Friends — დამოუკიდებელი პროგრამული სტუდია თბილისში. ეს ბრაუზერი იმიტომ შევქმენით, რომ თავად გვინდოდა ისეთი, რომელიც ხელს არ შეგიშლით: პატარა, სწრაფი, თავიდანვე დაცული და გულწრფელი იმაში, რასაც აკეთებს.",
  why_k="რატომ ვქმნით", why_h="ბრაუზერების უმეტესობას საკუთარი ძრავი მოაქვს. თქვენს კომპიუტერს კი ის უკვე აქვს.",
  why_p="Windows-ს თან ახლავს Microsoft Edge WebView2 — Chromium-ის ძრავი, რომელსაც თავად Windows აახლებს. Linux-ის დისტრიბუტივებში კი WebKitGTK-ია. Light Browser ამ ძრავზე აგებული პატარა ნატიური გარსია, ამიტომ ჩამოსატვირთი ფაილი რამდენიმე მეგაბაიტია, მძიმე ნაწილს კი სისტემა იზიარებს.",
  why=[("5.2 MB", "ძრავი, რომელიც უკვე გაქვთ", "არც ჩაშენებული Chromium, არც Electron. Windows-ის ინსტალერი 5.2 მეგაბაიტია, ძრავის უსაფრთხოების განახლებებს კი WebView2 და თქვენი Linux-ის დისტრიბუტივი გაწვდით."),
       ("30 წმ", "კომპიუტერის რესურსის დაზოგვა", "ფონური ტაბი 30 წამში ჩერდება, დაახლოებით 10 წუთში კი მეხსიერებას ათავისუფლებს. როგორ ვზომავთ, ამას „წარმადობის“ გვერდზე ვაქვეყნებთ."),
       ("0", "ვამბობთ, რასაც ვაკეთებთ", "ბრაუზერი გამოყენების სტატისტიკას არ აგზავნის. ყველა მოთხოვნა, რომელსაც ის საკუთარი ინიციატივით აგზავნის, მიზეზთან ერთად ჩამოთვლილია კონფიდენციალურობის პოლიტიკაში.")],
  fund_k="ფინანსები და ვალდებულებები", fund_h="უფასოა — ფარული პირობების გარეშე.",
  fund_p="Light Browser-ის ჩამოტვირთვა და გამოყენება უფასოა, ბრაუზერში ფასიანი ფუნქციები არ არის. მას არ აფინანსებს რეკლამა, საძიებო სისტემებთან გარიგება ან თქვენი მონაცემები. ქვემოთ ჩვენი ვალდებულებებია: თითოეული აღწერს, როგორ მუშაობს კოდი უკვე დღეს, და ამას ჩუმად არ შევცვლით.",
  commits=[("თქვენს მონაცემებს არ გავყიდით და არ გავაქირავებთ.", "ბრაუზერს ტელემეტრია არ აქვს, ამიტომ გასაყიდი სტატისტიკა საერთოდ არ არსებობს. სინქრონიზებული მონაცემები ჩვენს სერვერამდე მხოლოდ დაშიფრული სახით აღწევს და მათ წაკითხვას ვერ ვახერხებთ."),
           ("არ დავდებთ საძიებო გარიგებებს, რომლებიც თქვენ გითვალთვალებთ.", "ძიება პირდაპირ თქვენ მიერ არჩეულ სისტემაში მიდის (Google, Bing, DuckDuckGo, Brave, Ecosia, Yandex ან საკუთარი) — პარტნიორული ან სარეფერალო კოდების გარეშე."),
           ("საკუთარ რეკლამას არ ვაჩვენებთ.", "ახალ ტაბზე სპონსორებული ფილები არ არის, არც სპონსორებული შეთავაზებები და არც სარეკლამო შეტყობინებები ბრაუზერში."),
           ("რეკლამის ბლოკერს ფულით ვერავინ გაივლის.", "ფასიანი „თეთრი სია“ არ არსებობს. ბლოკერი ყველა რეკლამის განმთავსებელს ერთნაირად ეპყრობა."),
           ("თქვენი საიდუმლო ფრაზა მხოლოდ თქვენია.", "სინქრონიზაცია ბოლომდე დაშიფრულია ფრაზით, რომელიც თქვენს მოწყობილობას არ ტოვებს. თუ ოდესმე შეიცვლება ის, თუ რა გადის თქვენი მოწყობილობიდან, ჯერ ვერსიის აღწერაში ვიტყვით და კონფიდენციალურობის პოლიტიკას განვაახლებთ.")],
  oss_k="საჯარო და ანგარიშვალდებული", oss_h="ვერსიების საჯარო ისტორია და ხარვეზების სია.",
  oss_p="Light Browser უფასოა. ყოველი ვერსია SHA-256 საკონტროლო ჯამებითა და ცვლილებების აღწერით GitHub-ზე ქვეყნდება, იქვე, GitHub issues-ში, შეგიძლიათ შეგვატყობინოთ ხარვეზი ან მოითხოვოთ ახალი ფუნქცია.",
  oss=[("შეგვატყობინეთ ხარვეზი ან მოგვწერეთ იდეა", "გახსენით issue GitHub-ზე. ყველაზე მეტად გვეხმარება ხარვეზის გამეორების ნაბიჯები, ბრაუზერის ვერსია (იხ. გვერდი „შესახებ“) და Windows-ის ვერსია ან Linux-ის დისტრიბუტივი.", ISSUES, "Issue-ს გახსნა"),
       ("შეგვატყობინეთ უსაფრთხოების პრობლემა", "გთხოვთ, ამისთვის საჯარო issue არ გამოიყენოთ. მოგვწერეთ GitHub-ის კონფიდენციალური შეტყობინებით ან ელფოსტით — რა ხდება შემდეგ, უსაფრთხოების პოლიტიკაში წერია.", "security/", "უსაფრთხოების პოლიტიკა"),
       ("შეამოწმეთ, რას აყენებთ", "ყოველ ინსტალერს გვერდით .sha256 ფაილი ახლავს, ჩაშენებული განახლების სისტემა კი არ დააყენებს ფაილს, რომლის საკონტროლო ჯამიც არ ემთხვევა.", RELEASES, "ყველა ვერსია")],
  work_k="როგორ ვმუშაობთ", work_h="ხშირი, პატარა ვერსიები — გამოშვებამდე შემოწმებული.",
  work=[("8 სექტ. 2026", "პირველი საჯარო ვერსია, 1.0.0"),
        ("55", "საჯარო ვერსია GitHub-ზე დღემდე"),
        ("6", "ვერსია 2026 წლის ნოემბერში, 1.13.0-დან 1.18.0-მდე"),
        ("1 საათი", "რა სიხშირით ამოწმებს ბრაუზერი განახლებას")],
  work_p=[
    "ცვლილებას მაშინ ვუშვებთ, როცა მზადაა, და არა წინასწარ დადგენილი გრაფიკით — ზოგ დღეს ეს რამდენიმე პატარა ვერსიას ნიშნავს. თითოეულს ავტომატური პროცესი აწყობს Windows-ისა და Linux-ისთვის, GitHub-ზე საკონტროლო ჯამებთან ერთად ქვეყნდება, განახლების სისტემა კი მას მხოლოდ მაშინ აყენებს, როცა ჯამი ემთხვევა.",
    "ავტომატური ტესტები ფარავს იმ ნაწილებს, სადაც შეცდომა ყველაზე ძვირი დაჯდებოდა: სინქრონიზაციის დაშიფვრის ფორმატს (Windows-ისა და Linux-ის ვერსიები ერთმანეთის მონაცემებს უნდა ხსნიდნენ), რეკლამის ბლოკერს, განახლების საკონტროლო ჯამის შემოწმებას, იმპორტის დამხმარე პროგრამას და AI აგენტების სესიების იზოლაციას — ტესტი ამოწმებს, რომ აგენტი ვერც თქვენს ტაბებს ხედავს და ვერც სხვა აგენტისას.",
    "მხარდაჭერილია მხოლოდ უახლესი ვერსია. გასწორებები ახალი ვერსიით გამოდის და არა ძველ ვერსიებზე დამატებით; ბრაუზერი თავად ახლდება."],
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
