# /security/ — how to report a vulnerability, response targets, scope, safe harbour and
# the security design as it is today. Source: SECURITY.md in the product repo.
from core import ICON, MAIL, href, page_head, cta_band

SLUG = "security/"
ADV = "https://github.com/ddatunashvili/light_browser/security/advisories/new"
MAILTO = f"mailto:{MAIL}?subject=Light%20Browser%20security"

C = {
"en": dict(
  title="Security — Light Browser",
  desc="How to report a security problem in Light Browser privately, how fast we respond, what is in scope, and how the AI connection, sync and updates are protected.",
  kicker="Security", h1="Security",
  lead="Found a security problem in Light Browser? Please tell us privately first, so we can fix it before anyone can misuse it.",
  ways=[("GitHub private report", "Preferred", "Open “Report a vulnerability” on the Security tab of ddatunashvili/light_browser. Only the maintainers can see it.", ADV, "Report on GitHub"),
        ("Email", None, f"Write to {MAIL}. Please do not report security problems in a public issue, discussion or pull request.", MAILTO, MAIL)],
  txt='Machine-readable contacts: <a href="/.well-known/security.txt">/.well-known/security.txt</a>',
  t_k="Response times", t_h="How fast we respond",
  t_p="Our targets, in working days, from the moment your report arrives. Fix times count from when we confirm the problem.",
  t_cols=("Step", "Target"),
  t_rows=[("Acknowledgement", "Within 3 working days"),
          ("First assessment: confirmed or not, and how serious", "Within 7 working days"),
          ("Fix for a critical problem: remote code execution, reaching the AI endpoints or sync data from a web page, or getting past update verification", "As soon as possible, aiming for 7 days"),
          ("Fix for a high-severity problem", "Within 30 days"),
          ("Fix for a medium-severity problem", "Within 60 days"),
          ("Fix for a low-severity problem", "In a regular release")],
  r_k="Reporting", r_h="What to include, and what happens next",
  include_h="What to include",
  include=["Your Light Browser version (<b>⋮ → About</b>) and your Windows version, or your Linux distribution for the GTK build.",
           "The part of the browser that is affected (see the scope below).",
           "Clear steps to reproduce, or a proof of concept: a small page, script or command line.",
           "What an attacker needs to start with, such as a page you visit, a local program or a network position, and what they can do in the end.",
           "Logs, screenshots or crash details that help. Please remove your own personal data first.",
           "Whether you would like to be credited, and under what name."],
  next_h="What happens next",
  next=["We confirm that your report arrived, check it and tell you how serious we think it is.",
        "We keep you posted while we work on a fix and agree on a disclosure date with you. Please give us a fair chance to ship the fix before you publish details.",
        "Only the latest release is supported. The browser updates itself, so fixes go out as a new release rather than as patches for old versions. If you are on an older version, update first and check that the problem is still there."],
  s_k="Scope", s_h="What is in scope",
  in_h="In scope",
  inscope=["<b>The browser</b> on Windows (WebView2) and Linux (WebKitGTK), including internal <code>lb://</code> pages, privacy modes, downloads, and saved passwords and forms.",
           "<b>AI Connection</b>: the local endpoints, per-session keys, isolation between sessions, the <code>lb://ai</code> page and the <code>lbai</code> command-line tool.",
           "<b>Sync</b>: the end-to-end encryption and the client side of the sync protocol.",
           "<b>Updater</b>: finding, downloading and verifying releases.",
           "<b>Import helper</b> (<code>lbimport.exe</code>): how it is downloaded and verified, and how it reads other browsers’ profiles.",
           "<b>Filter lists</b>: hostile list content that causes crashes, code execution or a bypass that affects safety."],
  out_h="Out of scope",
  outscope=["Bugs in the engine itself. Report those to Microsoft (MSRC) for WebView2, to Chromium, or to WebKit. If Light Browser makes an engine bug worse, for example by turning off a protection, that part is in scope.",
            "Third-party websites and services, including the sites behind the filter lists.",
            "Attacks that need someone who already runs code as your Windows user or has admin rights.",
            "Missing hardening with no shown impact, self-XSS and social engineering."],
  h_k="Safe harbour", h_h="We will not come after good-faith research",
  harbour=["We will not take legal action against people who research and report security problems in good faith under this policy, and we will not ask anyone else to.",
           "Good faith means you test only your own installation, accounts and data; you do not access, change or keep other people’s data, and stop as soon as you see any; you do not degrade our services, such as the sync server; and you report privately and give us reasonable time before disclosure.",
           f"Not sure whether something is allowed? Ask us first at <a href=\"mailto:{MAIL}\">{MAIL}</a>."],
  d_k="Security design", d_h="How it is protected today",
  d_p="A short description of the protections that exist now, so reports can target them.",
  design=[
    ("AI Connection", ["Every agent session runs its own server on 127.0.0.1 only, with its own random key. The server keeps only a SHA-256 of the key and compares it in constant time.",
                       "Requests that carry an Origin header are refused, so web pages cannot reach it, and the Host header must name 127.0.0.1 or localhost, which blocks DNS rebinding.",
                       "A session only sees the tabs it opened. Private tabs, internal pages and the account page are never reachable."]),
    ("Sync", ["Everything is sealed on your device with AES-256-GCM. The key comes from your passphrase through PBKDF2-HMAC-SHA256 with 210,000 iterations and a per-account salt.",
              "The server stores ciphertext and never sees the passphrase or the keys. Traffic uses TLS 1.2 or 1.3 only."]),
    ("Updates", ["Releases come from GitHub over HTTPS. Every installer must match its published SHA-256 checksum or it is deleted; a release without a checksum is refused.",
                 "Releases are currently not Authenticode-signed. The build signs them automatically once a certificate is set up, but the updater relies on the SHA-256 check either way."]),
    ("Import helper", ["Reading other browsers’ profiles lives in a separate <code>lbimport.exe</code>. It is downloaded only when you click Import and refused unless its SHA-256 matches. The browser itself contains none of that code."]),
    ("Filter lists", ["Lists are downloaded over HTTPS and parsed only as data. Only parts of a page are ever blocked, never the page itself."]),
  ],
  o_k="Being honest", o_h="What we have not done yet",
  honest=[("Not audited yet", f"Light Browser has not had an independent security audit. If you are a researcher and would like to take a look, we would welcome it. Write to <a href=\"mailto:{MAIL}\">{MAIL}</a>."),
          ("Not code-signed yet", "Windows may warn about an unknown publisher the first time you run the installer. Until releases are signed, the published checksums are how you confirm a file is ours."),
          ("Verify a download", 'Every file in every release has a <code>.sha256</code> file next to it. The download page shows how to check it in PowerShell or a Linux terminal. <a href="{verify}">Verify a download</a>.')],
),
"ka": dict(
  title="უსაფრთხოება — Light Browser",
  desc="როგორ შეგვატყობინოთ Light Browser-ის უსაფრთხოების პრობლემის შესახებ კონფიდენციალურად, რა ვადებში ვპასუხობთ, რა შედის ფარგლებში და როგორ არის დაცული AI კავშირი, სინქრონიზაცია და განახლებები.",
  kicker="უსაფრთხოება", h1="უსაფრთხოება",
  lead="იპოვეთ უსაფრთხოების პრობლემა Light Browser-ში? გთხოვთ, ჯერ კონფიდენციალურად შეგვატყობინოთ, რომ გამოვასწოროთ მანამ, სანამ ვინმე ბოროტად გამოიყენებს.",
  ways=[("კონფიდენციალური შეტყობინება GitHub-ზე", "სასურველია", "ddatunashvili/light_browser-ის Security ჩანართზე აირჩიეთ „Report a vulnerability“. შეტყობინებას მხოლოდ პროექტის შემქმნელები ნახავენ.", ADV, "შეტყობინება GitHub-ზე"),
        ("ელფოსტა", None, f"მოგვწერეთ მისამართზე {MAIL}. გთხოვთ, უსაფრთხოების პრობლემებზე საჯარო issue-ს, დისკუსიას ან pull request-ს ნუ გახსნით.", MAILTO, MAIL)],
  txt='საკონტაქტო ინფორმაცია მანქანისთვის წაკითხვად ფორმატში: <a href="/.well-known/security.txt">/.well-known/security.txt</a>',
  t_k="პასუხის ვადები", t_h="რამდენ ხანში გიპასუხებთ",
  t_p="ეს ჩვენი მიზნებია სამუშაო დღეებში, შეტყობინების მიღების მომენტიდან. გამოსწორების ვადა იმ დღიდან ითვლება, როცა პრობლემას დავადასტურებთ.",
  t_cols=("ეტაპი", "ვადა"),
  t_rows=[("შეტყობინების მიღების დადასტურება", "3 სამუშაო დღეში"),
          ("პირველადი შეფასება: დადასტურდა თუ არა და რამდენად სერიოზულია", "7 სამუშაო დღეში"),
          ("კრიტიკული პრობლემის გამოსწორება: კოდის დისტანციური გაშვება, ვებგვერდიდან AI წერტილებთან ან სინქრონიზაციის მონაცემებთან წვდომა, განახლების შემოწმების გვერდის ავლა", "რაც შეიძლება მალე, მიზანი — 7 დღე"),
          ("მაღალი სიმძიმის პრობლემის გამოსწორება", "30 დღეში"),
          ("საშუალო სიმძიმის პრობლემის გამოსწორება", "60 დღეში"),
          ("დაბალი სიმძიმის პრობლემის გამოსწორება", "მორიგ ვერსიაში")],
  r_k="შეტყობინება", r_h="რა უნდა მიუთითოთ და რა ხდება შემდეგ",
  include_h="რა უნდა მიუთითოთ",
  include=["Light Browser-ის ვერსია (<b>⋮ → About</b>) და Windows-ის ვერსია, GTK-ის ვერსიის შემთხვევაში კი Linux-ის დისტრიბუტივი.",
           "ბრაუზერის რომელ ნაწილს ეხება პრობლემა (იხილეთ ფარგლები ქვემოთ).",
           "პრობლემის გამეორების მკაფიო ნაბიჯები ან მაგალითი: პატარა გვერდი, სკრიპტი ან ბრძანება.",
           "რა სჭირდება თავდამსხმელს დასაწყებად — მაგალითად, გვერდი, რომელსაც სტუმრობთ, ლოკალური პროგრამა ან ქსელში პოზიცია — და რისი გაკეთება შეუძლია ბოლოს.",
           "ლოგები, სკრინშოტები ან ავარიის დეტალები, თუ დაგვეხმარება. წინასწარ ამოიღეთ საკუთარი პერსონალური მონაცემები.",
           "გსურთ თუ არა, რომ აღმოჩენა თქვენ მოგეწეროთ, და რა სახელით."],
  next_h="რა ხდება შემდეგ",
  next=["დაგიდასტურებთ, რომ შეტყობინება მივიღეთ, შევამოწმებთ და გეტყვით, რამდენად სერიოზულად მიგვაჩნია.",
        "გამოსწორებაზე მუშაობისას საქმის კურსში გამყოფებთ, გამოქვეყნების თარიღზე კი ერთად შევთანხმდებით. გთხოვთ, დეტალების გასაჯაროებამდე მოგვეცით გონივრული დრო, რომ გამოსწორება გამოვუშვათ.",
        "მხარდაჭერილია მხოლოდ უახლესი ვერსია. ბრაუზერი თავად ახლდება, ამიტომ გამოსწორება ახალ ვერსიაში გამოდის და ძველ ვერსიებს ცალკე არ ვასწორებთ. თუ ძველი ვერსია გაქვთ, ჯერ განაახლეთ და შეამოწმეთ, ისევ მეორდება თუ არა პრობლემა."],
  s_k="ფარგლები", s_h="რა შედის ფარგლებში",
  in_h="შედის",
  inscope=["<b>თავად ბრაუზერი</b> Windows-ზე (WebView2) და Linux-ზე (WebKitGTK), მათ შორის შიდა <code>lb://</code> გვერდები, დაცვის რეჟიმები, ჩამოტვირთვები, შენახული პაროლები და ფორმები.",
           "<b>AI კავშირი</b>: ლოკალური წერტილები, სესიების გასაღებები, სესიების ერთმანეთისგან იზოლაცია, <code>lb://ai</code> გვერდი და <code>lbai</code> ბრძანების ხაზის ხელსაწყო.",
           "<b>სინქრონიზაცია</b>: ბოლომდე დაშიფვრა და სინქრონიზაციის პროტოკოლის კლიენტის მხარე.",
           "<b>განახლებები</b>: ახალი ვერსიის პოვნა, ჩამოტვირთვა და შემოწმება.",
           "<b>იმპორტის დამხმარე</b> (<code>lbimport.exe</code>): როგორ ჩამოიტვირთება და მოწმდება, და როგორ კითხულობს სხვა ბრაუზერების პროფილებს.",
           "<b>ფილტრების სიები</b>: მავნე შიგთავსი, რომელიც ავარიას, კოდის გაშვებას ან უსაფრთხოებისთვის საშიშ გვერდის ავლას იწვევს."],
  out_h="არ შედის",
  outscope=["თავად ძრავის ხარვეზები. მათ შესახებ შეატყობინეთ Microsoft-ს (MSRC) WebView2-ისთვის, Chromium-ს ან WebKit-ს. თუ Light Browser ძრავის ხარვეზს ამძიმებს, მაგალითად, რომელიმე დაცვის გათიშვით, ეს ნაწილი ფარგლებში შედის.",
            "სხვა საიტები და სერვისები, მათ შორის ფილტრების სიების საიტები.",
            "შეტევები, რომლებსაც სჭირდება, რომ თავდამსხმელი უკვე თქვენი Windows-ის მომხმარებლის სახელით ან ადმინისტრატორის უფლებებით უშვებდეს კოდს.",
            "დამატებითი დაცვის ნაკლებობა დადასტურებული ზიანის გარეშე, self-XSS და სოციალური ინჟინერია."],
  h_k="სამართლებრივი გარანტია", h_h="კეთილსინდისიერ კვლევას არ დავსჯით",
  harbour=["იმ ადამიანების წინააღმდეგ, ვინც ამ წესების მიხედვით, კეთილსინდისიერად იკვლევს და გვატყობინებს უსაფრთხოების პრობლემებს, სამართლებრივ ზომებს არ მივიღებთ და არც სხვას ვთხოვთ ამას.",
           "კეთილსინდისიერება ნიშნავს, რომ ამოწმებთ მხოლოდ საკუთარ ინსტალაციას, ანგარიშებსა და მონაცემებს; სხვის მონაცემებს არ ხსნით, არ ცვლით და არ ინახავთ, ხოლო თუ შემთხვევით დაინახავთ, მაშინვე ჩერდებით; ჩვენს სერვისებს, მაგალითად სინქრონიზაციის სერვერს, ხელს არ უშლით; და გვატყობინებთ კონფიდენციალურად, გამოქვეყნებამდე კი გონივრულ დროს გვაძლევთ.",
           f"არ ხართ დარწმუნებული, დასაშვებია თუ არა რამე? ჯერ გვკითხეთ: <a href=\"mailto:{MAIL}\">{MAIL}</a>."],
  d_k="დაცვის მექანიზმები", d_h="როგორ არის დაცული ახლა",
  d_p="მოკლედ იმ მექანიზმებზე, რომლებიც დღეს მუშაობს, რომ შეტყობინებები სწორედ მათ შეეხოს.",
  design=[
    ("AI კავშირი", ["ყოველ აგენტის სესიას საკუთარი სერვერი აქვს, მხოლოდ 127.0.0.1-ზე, და საკუთარი შემთხვევითი გასაღები. სერვერი თავად გასაღებს კი არა, მის SHA-256-ს ინახავს და მუდმივ დროში ადარებს.",
                    "Origin სათაურიანი მოთხოვნები უარყოფილია, ამიტომ ვებგვერდები მას ვერ მიწვდება. Host სათაურში კი მხოლოდ 127.0.0.1 ან localhost უნდა ეწეროს — ეს DNS rebinding-ისგან იცავს.",
                    "სესია მხოლოდ საკუთარ ტაბებს ხედავს. პირადი ტაბები, შიდა გვერდები და ანგარიშის გვერდი მისთვის ყოველთვის მიუწვდომელია."]),
    ("სინქრონიზაცია", ["ყველაფერი თქვენსავე მოწყობილობაზე იშიფრება AES-256-GCM-ით. გასაღები თქვენი ფრაზიდან მიიღება PBKDF2-HMAC-SHA256-ით, 210 000 იტერაციით და ანგარიშის საკუთარი მარილით (salt).",
                       "სერვერზე მხოლოდ დაშიფრული მონაცემები ინახება — ფრაზას და გასაღებებს ის ვერასოდეს ხედავს. კავშირი მხოლოდ TLS 1.2-ით ან 1.3-ით მყარდება."]),
    ("განახლებები", ["ახალი ვერსიები GitHub-იდან HTTPS-ით მოდის. ყოველი ინსტალერი გამოქვეყნებულ SHA-256 საკონტროლო ჯამს უნდა ემთხვეოდეს, თორემ წაიშლება; ვერსია საკონტროლო ჯამის გარეშე საერთოდ არ მიიღება.",
                     "ამჟამად ვერსიებს Authenticode ხელმოწერა არ აქვს. აწყობის სისტემა მათ ავტომატურად მოაწერს, როგორც კი სერტიფიკატი დაყენდება, თუმცა განახლების სისტემა ნებისმიერ შემთხვევაში SHA-256 შემოწმებას ეყრდნობა."]),
    ("იმპორტის დამხმარე", ["სხვა ბრაუზერების პროფილების წაკითხვა ცალკე <code>lbimport.exe</code>-ში ხდება. ის მხოლოდ იმპორტზე დაწკაპებისას ჩამოიტვირთება და უარყოფილია, თუ მისი SHA-256 არ ემთხვევა. თავად ბრაუზერში ეს კოდი საერთოდ არ არის."]),
    ("ფილტრების სიები", ["სიები HTTPS-ით ჩამოიტვირთება და მხოლოდ მონაცემებად მუშავდება. იბლოკება მხოლოდ გვერდის ნაწილები, თავად გვერდი — არასოდეს."]),
  ],
  o_k="გულწრფელად", o_h="რა ჯერ არ გაგვიკეთებია",
  honest=[("აუდიტი ჯერ არ ჩატარებულა", f"Light Browser-ს დამოუკიდებელი უსაფრთხოების აუდიტი ჯერ არ გაუვლია. თუ მკვლევარი ხართ და გსურთ შეამოწმოთ, სიამოვნებით დაგეხმარებით. მოგვწერეთ: <a href=\"mailto:{MAIL}\">{MAIL}</a>."),
          ("ციფრული ხელმოწერა ჯერ არ არის", "ინსტალერის პირველად გაშვებისას Windows-მა შეიძლება უცნობი გამომცემლის შესახებ გაგაფრთხილოთ. სანამ ვერსიებს ხელმოწერა არ ექნება, ფაილის ნამდვილობას გამოქვეყნებული საკონტროლო ჯამებით ადასტურებთ."),
          ("ჩამოტვირთვის შემოწმება", 'ყოველი ვერსიის ყოველ ფაილს გვერდით <code>.sha256</code> ფაილი ახლავს. ჩამოტვირთვის გვერდზე ნაჩვენებია, როგორ შეამოწმოთ ის PowerShell-ში ან Linux-ის ტერმინალში. <a href="{verify}">შეამოწმეთ ფაილი</a>.')],
),
}


def page(lang):
    s = C[lang]
    ways = "\n".join(f'''        <div class="plat sec-way sc-way">
          <div class="plat-h"><span>{t}</span>{f'<span class="badge">{tag}</span>' if tag else ""}</div>
          <p>{p}</p>
          <a class="btn {"primary" if i == 0 else "ghost"}" href="{u}"{' target="_blank" rel="noopener"' if u.startswith("http") else ""}>{b}</a>
        </div>''' for i, (t, tag, p, u, b) in enumerate(s["ways"]))
    extra = f'''      <div class="sec-ways">
{ways}
      </div>
      <p class="tbl-cap">{s["txt"]}</p>'''
    trows = "\n".join(f'            <tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in s["t_rows"])
    ul = lambda items: "".join(f"<li>{x}</li>" for x in items)
    design = "\n".join(f'''        <div class="card">
          <h3>{h}</h3>{"".join(f"<p>{p}</p>" for p in ps)}
        </div>''' for h, ps in s["design"])
    honest = "\n".join(f'''        <div class="tcard">
          <h3>{h}</h3><p>{p.replace("{verify}", href("download/", lang) + "#verify")}</p>
        </div>''' for h, p in s["honest"])
    harbour = "".join(f"<p>{p}</p>" for p in s["harbour"])

    main = page_head(s["kicker"], s["h1"], s["lead"], extra) + f'''
    <section class="block" id="response">
      <header class="sec-h"><p class="kicker">{s["t_k"]}</p><h2>{s["t_h"]}</h2><p class="intro">{s["t_p"]}</p></header>
      <div class="tbl-wrap">
        <table class="data sc-table">
          <thead><tr><th scope="col">{s["t_cols"][0]}</th><th scope="col">{s["t_cols"][1]}</th></tr></thead>
          <tbody>
{trows}
          </tbody>
        </table>
      </div>
    </section>

    <section class="block" id="report">
      <header class="sec-h"><p class="kicker">{s["r_k"]}</p><h2>{s["r_h"]}</h2></header>
      <div class="sc-lists">
        <div class="sc-list"><h3>{s["include_h"]}</h3><ul>{ul(s["include"])}</ul></div>
        <div class="sc-list"><h3>{s["next_h"]}</h3><ul>{ul(s["next"])}</ul></div>
      </div>
    </section>

    <section class="block" id="scope">
      <header class="sec-h"><p class="kicker">{s["s_k"]}</p><h2>{s["s_h"]}</h2></header>
      <div class="sc-lists">
        <div class="sc-list"><h3>{s["in_h"]}</h3><ul>{ul(s["inscope"])}</ul></div>
        <div class="sc-list out"><h3>{s["out_h"]}</h3><ul>{ul(s["outscope"])}</ul></div>
      </div>
    </section>

    <section class="block" id="safe-harbour">
      <header class="sec-h"><p class="kicker">{s["h_k"]}</p><h2>{s["h_h"]}</h2></header>
      <div class="prose sc-harbour">{harbour}</div>
    </section>

    <section class="block sc-design" id="design">
      <header class="sec-h"><p class="kicker">{s["d_k"]}</p><h2>{s["d_h"]}</h2><p class="intro">{s["d_p"]}</p></header>
      <div class="cards">
{design}
      </div>
    </section>

    <section class="block" id="honest">
      <header class="sec-h"><p class="kicker">{s["o_k"]}</p><h2>{s["o_h"]}</h2></header>
      <div class="sc-honest">
{honest}
      </div>
    </section>

{cta_band(lang)}'''
    return dict(title=s["title"], desc=s["desc"], main=main, cls="sub sc-page")
