# /legal/privacy/, /ka/legal/privacy/ and /ru/legal/privacy/: the full privacy policy (website, browser, sync,
# shared site pool, AI connection, Tor/proxies, updates), Georgian law + GDPR rights.
# Every statement about the browser is taken from the 1.18.0 source (src/*, backend/*).
from core import MAIL, REPO_URL, href, page_head

SLUG = "legal/privacy/"
API = "back.lightbrowser.net"
GH_PRIV = "https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement"
CF_PRIV = "https://developers.cloudflare.com/1.1.1.1/privacy/public-dns-resolver/"
PDPS = "https://personaldata.ge/"
EDPB = "https://www.edpb.europa.eu/about-edpb/about-edpb/members_en"
M = f'<a href="mailto:{MAIL}">{MAIL}</a>'
MR = f'<a href="mailto:{MAIL}?subject=Privacy%20request">{MAIL}</a>'

TODO = """<!-- TODO owner: before relying on this policy, add or confirm:
     - legal name and legal form of 404 Friends, Georgian registry (identification) number, registered address (section "Who we are")
     - the hosting provider and the country where back.lightbrowser.net (sync + shared site pool) runs, and the transfer safeguard
       if it is outside Georgia / the EU (section "International transfers")
     - how long server request logs are kept (Fastify logs every request with IP address and URL, including /v1/sites/suggest?q=
       = address-bar text; nginx in front logs too) and whether database backups exist and for how long (section "How long we keep data")
     - whether you want a self-service "delete my account" in the browser; today there is no delete endpoint, so deletion is by email
     - note for the developer: in 1.18.0 suggestion lookups (/v1/sites/suggest) are sent from every tab, including Private-family tabs,
       and are NOT turned off by the shareSites switch; the policy says so. If that changes, update sections 5 and 7. -->"""

S = {
"en": dict(
  title="Privacy policy | Light Browser for Windows and Linux",
  desc="What Light Browser stores on your device, what it sends and where, what our sync server keeps, and your rights under Georgian law and the GDPR.",
  kicker="Legal", h1="Privacy policy",
  lead="How the Light Browser website, the browser and our sync service handle your data, in plain language.",
  updated="Last updated 30 November 2026 · applies to Light Browser 1.18.0",
  side="On this page",
  note="This policy describes how Light Browser works today. It is not legal advice to you; if anything here is unclear, write to us.",
  sum_h="The short version",
  summary=[
    "<b>The website</b> sets no cookies and runs no analytics or trackers. It is hosted on GitHub Pages, so GitHub sees your IP address like any web host would.",
    "<b>The browser</b> sends no usage statistics. Your history, open tabs, passwords and settings are stored on your device.",
    "<b>Some features contact servers on their own</b>: updates and filter lists, secure DNS through Cloudflare, and address-bar suggestions from our server. Every one is listed below.",
    "<b>Sync</b> is optional and end-to-end encrypted. Our server stores your email address and encrypted data it cannot read. If you forget your sync passphrase, nobody, including us, can recover that data.",
    "<b>AI agents</b> connect only through your own computer. We receive nothing; what an agent does with what it reads is up to the agent and its provider.",
    f"<b>You can ask</b> to see, correct or delete your data at {M}.",
  ],
  sections=[
("who", "1. Who we are", f"""
<p>Light Browser and lightbrowser.net are made by <b>404 Friends</b>, a software studio in Tbilisi, Georgia (<a href="https://404friends.ge" target="_blank" rel="noopener">404friends.ge</a>). For the personal data described here, 404 Friends is the data controller.</p>
<p>Contact for anything in this policy: {M}. We answer in English or Georgian.</p>
"""),
("scope", "2. What this policy covers", f"""
<p>It covers three things we are responsible for:</p>
<ul>
<li>the website <b>lightbrowser.net</b> (English, Georgian and Russian);</li>
<li>the <b>Light Browser</b> software for Windows and Linux;</li>
<li>the server we run for the browser at <b>{API}</b>, which provides sync accounts and address-bar suggestions.</li>
</ul>
<p>It does not cover the websites you visit, the search engine you choose, extensions you install, proxies or the Tor network, or AI agents you connect. They have their own policies; section 9 explains where they meet the browser.</p>
"""),
("website", "3. The website", f"""
<p><b>Hosting.</b> lightbrowser.net is a static site served by GitHub Pages. When you open a page, GitHub receives your IP address, the page requested and the headers your browser sends, as every web server does, and may log them for security and operations. GitHub handles that data under the <a href="{GH_PRIV}" target="_blank" rel="noopener">GitHub General Privacy Statement</a>. We do not receive those logs.</p>
<p><b>No cookies, no analytics.</b> The site sets no cookies and loads no analytics, advertising or tracking scripts. Fonts and images are served from lightbrowser.net itself.</p>
<p><b>Local storage.</b> The site's script stores two things in your browser's local storage: your light or dark theme choice, and a copy of the latest release details (version, file sizes) for 15 minutes so pages load faster. Both stay in your browser; you can clear them with your browser's site data.</p>
<p><b>Release information and downloads.</b> To show the current version and the release notes, your browser asks GitHub's public API (api.github.com) directly. Downloads come from GitHub Releases. GitHub sees these requests the same way as above.</p>
<p><b>Email.</b> If you write to us, we receive your address and whatever you send, and use it only to answer you.</p>
"""),
("device", "4. The browser: what stays on your device", f"""
<p>Light Browser keeps your data in your own profile folder: on Windows <code>%LOCALAPPDATA%\\LightBrowser\\Profile</code>, on Linux <code>~/.config/lightbrowser</code> and <code>~/.cache/lightbrowser</code>. This includes:</p>
<ul>
<li>browsing history (kept on this device only, never synced or shared);</li>
<li>bookmarks, saved passwords and autofill entries (passwords and the local vault are encrypted with Windows DPAPI, or on Linux with a key in your system keyring);</li>
<li>settings, the last session's tabs, the downloads list and site permissions;</li>
<li>cookies, cache and site storage, managed by the web engine;</li>
<li>AI session settings, saved flows and schedules.</li>
</ul>
<p>We have no access to any of it. Private, Shadow, Mask, Ghost, Disposable and Ghost Internet tabs record no history and keep their cookies and storage only for the session. To remove everything, uninstall the browser and delete the profile folder.</p>
<p><b>No telemetry.</b> The browser does not send usage statistics, crash reports or identifiers to us or anyone else.</p>
"""),
("requests", "5. Requests the browser makes on its own", f"""
<p>Apart from the pages you open, these are all the connections Light Browser 1.18.0 makes by itself. None of them carries an account or device identifier unless the row says so. Each one reveals your IP address to the server it goes to.</p>
<div class="tbl-wrap"><table class="data lg-req">
<thead><tr><th scope="col">Feature · goes to</th><th scope="col">What is sent</th><th scope="col">When</th></tr></thead>
<tbody>
<tr><td><b>Updates</b><br>api.github.com, github.com</td><td>A request for the latest release; then the installer and its checksum file.</td><td>15 seconds after start, then hourly (Windows). Linux shows a notice from the same source.</td></tr>
<tr><td><b>Ad and tracker filter lists</b><br>lightbrowser.net, easylist.to, pgl.yoyo.org, raw.githubusercontent.com, adaway.org</td><td>Ordinary download requests, with the date of the copy you already have.</td><td>Every 6 hours while the browser runs, or when you choose “Update ad filters now”.</td></tr>
<tr><td><b>Secure DNS</b> (Windows)<br>cloudflare-dns.com</td><td>The names of the sites your browser needs to reach, over encrypted DNS. Cloudflare's resolver policy: <a href="{CF_PRIV}" target="_blank" rel="noopener">1.1.1.1 privacy</a>.</td><td>Whenever a site name has to be resolved. Also used to check third-party hosts for hidden (CNAME) trackers.</td></tr>
<tr><td><b>Address-bar suggestions</b><br>{API} (our server)</td><td>The text in the address bar, lower-cased, from the second character on; or the keyword you enter in the Discover box.</td><td>While you type, after a short pause. In 1.18.0 this happens in every tab, including private ones.</td></tr>
<tr><td><b>Shared site pool</b><br>{API} (our server)</td><td>The domain of a site you visit, keywords from its page metadata, and the site's name only when you are on its home page. See section 7.</td><td>Once per domain per session, in normal tabs only. Can be turned off.</td></tr>
<tr><td><b>Sync</b><br>{API} (our server)</td><td>Your email, account password and encrypted data. See section 6.</td><td>Only if you create an account or sign in.</td></tr>
<tr><td><b>Import helper</b><br>github.com</td><td>Download of the import helper (lbimport.exe), checked against its SHA-256.</td><td>The first time you click “Detect browsers” to import.</td></tr>
<tr><td><b>Extensions</b><br>chromewebstore.google.com, clients2.google.com</td><td>Requests to Google to install a Chrome Web Store extension.</td><td>When you install one, or when sync installs your extensions on another device.</td></tr>
<tr><td><b>Extra blocking with AdGuard</b><br>github.com</td><td>Download of the AdGuard extension.</td><td>Only if you turn it on (off by default).</td></tr>
<tr><td><b>Tor</b><br>aus1.torproject.org, dist.torproject.org</td><td>Download of the Tor Expert Bundle.</td><td>The first time you choose Tor in “Hide my IP”.</td></tr>
<tr><td><b>Free proxy pool</b><br>raw.githubusercontent.com, api.proxyscrape.com</td><td>Downloads of public proxy lists.</td><td>Only if you choose the free proxy pool.</td></tr>
<tr><td><b>Check my IP</b><br>api.ipify.org</td><td>A request that returns the address websites see.</td><td>When you click “Check my IP”.</td></tr>
</tbody></table></div>
<p>Two more things happen as part of normal browsing: when you search, your query goes to the search engine you chose; and if “Preconnect” is on, the browser opens connections to sites you are likely to visit next (sites you hover or visit often) slightly early. Both reach only the sites concerned.</p>
<p>The web engine itself comes from Microsoft (WebView2 on Windows) or your Linux distribution (WebKitGTK). How Microsoft updates WebView2, and any diagnostic data Windows collects, is governed by Microsoft's privacy statement and your Windows settings, not by us.</p>
"""),
("sync", "6. Sync accounts", f"""
<p>Sync is optional. When you create an account, our server at {API} stores:</p>
<ul>
<li>your <b>email address</b>, used as your account name;</li>
<li>a <b>hash of your account password</b> (Argon2id), never the password itself;</li>
<li>a random <b>salt</b> your devices use to derive the encryption key;</li>
<li><b>sign-in tokens</b>, stored only as hashes, each with the label “LightBrowser” and an expiry date (60 days);</li>
<li>your <b>synced items</b>: bookmarks, saved passwords, autofill entries, settings and the IDs of Chrome Web Store extensions you installed. Each item is encrypted on your device with AES-256-GCM before it is sent, under a key derived from your <b>sync passphrase</b>. Item names are sent only as keyed hashes.</li>
</ul>
<p>What the server can see is limited to metadata: which kind of item it is (for example “bookmarks”), its size, when it changed, and a revision number. When you delete an item, an empty marker stays on the server so the deletion reaches your other devices.</p>
<p><b>What never leaves your device:</b> your sync passphrase, the keys derived from it, and the readable content of your items. Your browsing history is not synced. Because we never have the passphrase, <b>we cannot read your data and cannot recover it if you forget the passphrase</b>.</p>
<p><b>Request logs.</b> Like most web services, our server records requests (time, address requested, your IP address) to keep the service running and to stop abuse, and it counts requests per IP address in memory to limit sign-in attempts.</p>
<p><b>Deleting your account.</b> Signing out removes the account from that device but leaves your data on the server. To delete the account and every item stored with it, write to {MR} from the account's email address. We delete the account record, its tokens and all its items together.</p>
<p><b>Why we process it.</b> To provide the sync service you asked for (under the GDPR, performance of a contract, Article 6(1)(b)); request logs and rate limits for the security of the service (our legitimate interest, Article 6(1)(f)). Georgian law allows processing on the same grounds.</p>
"""),
("pool", "7. Shared site pool and suggestions", f"""
<p>Light Browser suggests sites in the address bar and on the Discover page from a pool that its users build together. The pool on our server holds <b>one row per domain</b>: the domain, a category, a short site name, topic tags and a visit count. It holds no page addresses, no search terms, no user or device IDs and nothing that links a domain to a person.</p>
<p><b>What a normal tab reports:</b> the domain, keywords from the page's meta tags, and the site's name when you are on its home page. One report per domain per session, sent in batches. Never the page path or query, the page title of inner pages, your history, your bookmarks or imported data. Private-family tabs report nothing. Our server also ignores mail, messaging, banking, cloud-document and sign-in hosts.</p>
<p><b>Suggestions:</b> to show suggestions, the browser sends what you type in the address bar to our server, as listed in section 5. The query is not stored in the pool, but it reaches our server with your IP address and can appear in request logs.</p>
<p><b>Turning it off:</b> switch off <i>Shared suggestions</i> in Settings (or the first-run wizard). In 1.18.0 this stops the visit reports; it does not yet stop the suggestion lookups while you type.</p>
<p><b>Why we process it:</b> to provide suggestions you can turn off (our legitimate interest in a useful address bar, GDPR Article 6(1)(f)). You may object at any time by switching it off or by writing to us.</p>
"""),
("ai", "8. AI connection", f"""
<p>The AI connection (<code>lb://ai</code>) lets an AI agent you choose, such as Claude, control browser tabs. It runs entirely on your computer: each session listens only on 127.0.0.1 (not reachable from other machines), needs a one-time key, and refuses requests from web pages. Session keys and settings stay in your profile folder. <b>Nothing from the AI connection is sent to us.</b></p>
<p>An agent you connect can read the pages and tabs you allow it to use and may send that content to its own provider (for example, Anthropic for Claude). That is governed by the agent's and provider's terms and privacy policy, not by ours. Private-family tabs, internal <code>lb://</code> pages and the Account &amp; Sync page are never available to an agent.</p>
"""),
("third", "9. Tor, proxies and other third parties", f"""
<p><b>Tor.</b> If you choose Tor under “Hide my IP”, your browsing travels through the volunteer-run Tor network. The exit relay can see traffic that is not encrypted with HTTPS. The Tor Project's software is downloaded from torproject.org.</p>
<p><b>Free proxy pool.</b> These are public proxies run by unknown third parties, and the browser marks them as untrusted. Whoever runs a proxy can see which sites you connect to and any traffic not encrypted with HTTPS. Do not use them for anything sensitive.</p>
<p><b>Custom proxy.</b> If you set your own proxy, its operator sees your traffic in the same way.</p>
<p><b>Websites, search engines and extensions</b> you use receive what any browser sends them and follow their own policies. Light Browser's blocker and privacy levels reduce what they learn, but cannot control what they do with what they receive.</p>
"""),
("recipients", "10. Who else receives data", f"""
<p>We do not sell, rent or share personal data for advertising. The only parties that handle data on our behalf or on the way to us are:</p>
<ul>
<li><b>GitHub, Inc.</b>: hosts the website, release downloads and the issue tracker;</li>
<li><b>our hosting provider</b>: runs the server at {API} for sync and suggestions;</li>
<li><b>our email provider</b>: delivers messages sent to {MAIL}.</li>
</ul>
<p>Cloudflare (DNS), Google (Web Store), the filter-list publishers, the Tor Project and ipify receive requests directly from your browser when you use the features in section 5; they are not our processors. We disclose data to authorities only when Georgian law requires it, and for synced items we could only ever hand over ciphertext.</p>
"""),
("transfers", "11. International transfers", f"""
<p>GitHub is based in the United States and processes website and download requests there and elsewhere, under the safeguards described in its privacy statement.</p>
<p>The server at {API} is run for us by a hosting provider. We will name the provider and the country here; until then, write to {M} and we will tell you. Wherever data leaves Georgia or the EU/EEA, we rely on the safeguards Georgian law and the GDPR provide, such as an adequacy decision or standard contractual clauses. Synced items leave your device already encrypted.</p>
"""),
("retention", "12. How long we keep data", """
<ul>
<li><b>Sync account and items:</b> until you ask us to delete the account. Deletion markers for removed items are kept with the account.</li>
<li><b>Sign-in tokens:</b> 60 days, or until you sign out.</li>
<li><b>Server request logs:</b> only as long as needed to run and secure the service.</li>
<li><b>Shared site pool:</b> domain rows are kept as long as the pool exists; they contain no personal data.</li>
<li><b>Emails to us:</b> as long as needed to handle your message and any follow-up.</li>
<li><b>Website logs at GitHub:</b> as set by GitHub.</li>
</ul>
"""),
("security", "13. Security", f"""
<p>All traffic to our server uses HTTPS with TLS 1.2 or 1.3. Account passwords are hashed with Argon2id, sign-in tokens are stored only as hashes, synced items are end-to-end encrypted, and updates are installed only after their SHA-256 checksum matches. The <a href="{href('security/', 'en')}">security page</a> describes these mechanisms and how to report a vulnerability.</p>
"""),
("rights", "14. Your rights", f"""
<p>Under Georgia's Law on Personal Data Protection and, if you are in the EU or EEA, the General Data Protection Regulation (GDPR), you have the right to:</p>
<ul>
<li><b>know</b> what data we hold about you and get a copy (access);</li>
<li>have it <b>corrected</b> or completed (rectification);</li>
<li>have it <b>deleted</b>, or its processing stopped or restricted;</li>
<li><b>object</b> to processing based on our legitimate interests, such as the shared site pool;</li>
<li>receive data you gave us in a portable form, where the law provides for it;</li>
<li>withdraw consent where processing is based on consent;</li>
<li><b>complain</b> to a supervisory authority: in Georgia, the <a href="{PDPS}" target="_blank" rel="noopener">Personal Data Protection Service of Georgia</a>; in the EU or EEA, the data protection authority of your country (<a href="{EDPB}" target="_blank" rel="noopener">list of EU authorities</a>).</li>
</ul>
<p>To use these rights, write to {MR}. For a sync account, please write from the account's email address so we can confirm it is yours. We answer within the time limits the law sets (under the GDPR, one month). We make no decisions about you by automated means.</p>
<p>Some limits come from the design itself: we cannot show you the content of your synced items, because we cannot decrypt them, and we cannot find your contributions in the shared site pool, because they are not linked to you.</p>
"""),
("children", "15. Children", f"""
<p>Light Browser is a general-purpose tool and is not directed at children. A child under 16 should create a sync account only with a parent's or guardian's consent. If you believe a child has created an account without it, write to {M} and we will delete it.</p>
"""),
("changes", "16. Changes to this policy", f"""
<p>When the browser starts sending something new, or this policy changes in a way that matters, we update this page and its date first and mention the change in the release notes. Earlier versions are available on request.</p>
"""),
("contact", "17. Contact", f"""
<p>404 Friends, Tbilisi, Georgia · {M} · <a href="https://404friends.ge" target="_blank" rel="noopener">404friends.ge</a></p>
"""),
  ],
),
"ka": dict(
  title="კონფიდენციალურობის პოლიტიკა | Light Browser",
  desc="რას ინახავს Light Browser თქვენს მოწყობილობაზე, რას აგზავნის და სად, რას ინახავს ჩვენი სერვერი და რა უფლებები გაქვთ საქართველოს კანონითა და GDPR-ით.",
  kicker="სამართლებრივი", h1="კონფიდენციალურობის პოლიტიკა",
  lead="როგორ ეპყრობა თქვენს მონაცემებს Light Browser-ის ვებგვერდი, ბრაუზერი და ჩვენი სინქრონიზაციის სერვისი, გასაგები ენით აღწერილი.",
  updated="ბოლო განახლება: 2026 წლის 30 ნოემბერი · ეხება Light Browser 1.18.0-ს",
  side="ამ გვერდზე",
  note="ეს პოლიტიკა აღწერს, როგორ მუშაობს Light Browser დღეს. ის თქვენთვის იურიდიული კონსულტაცია არ არის; თუ რამე გაუგებარია, მოგვწერეთ.",
  sum_h="მოკლედ",
  summary=[
    "<b>ვებგვერდი</b> არ იყენებს cookie-ებს, ანალიტიკასა და ტრეკერებს. ის GitHub Pages-ზეა განთავსებული, ამიტომ GitHub თქვენს IP მისამართს ხედავს, როგორც ნებისმიერი ჰოსტინგი.",
    "<b>ბრაუზერი</b> გამოყენების სტატისტიკას არ აგზავნის. ისტორია, ღია ტაბები, პაროლები და პარამეტრები თქვენს მოწყობილობაზე ინახება.",
    "<b>ზოგი ფუნქცია სერვერს თავად უკავშირდება</b>: განახლებები და ფილტრების სიები, დაცული DNS Cloudflare-ის მეშვეობით და მისამართების ზოლის შეთავაზებები ჩვენი სერვერიდან. ყველა მათგანი ქვემოთაა ჩამოთვლილი.",
    "<b>სინქრონიზაცია</b> ნებაყოფლობითია და ბოლომდე დაშიფრულია. ჩვენი სერვერი ინახავს თქვენს ელფოსტას და დაშიფრულ მონაცემებს, რომელთა წაკითხვაც არ შეუძლია. თუ სინქრონიზაციის ფრაზა დაგავიწყდათ, ამ მონაცემებს ვერავინ აღადგენს, მათ შორის ვერც ჩვენ.",
    "<b>AI აგენტები</b> მხოლოდ თქვენი კომპიუტერის შიგნით უკავშირდებიან ბრაუზერს. ჩვენ არაფერს ვიღებთ; რას გააკეთებს აგენტი წაკითხულით, ეს აგენტსა და მის მომწოდებელზეა დამოკიდებული.",
    f"<b>შეგიძლიათ მოითხოვოთ</b> თქვენი მონაცემების ნახვა, გასწორება ან წაშლა მისამართზე {M}.",
  ],
  sections=[
("who", "1. ვინ ვართ", f"""
<p>Light Browser-სა და lightbrowser.net-ს ქმნის <b>404 Friends</b>, პროგრამული სტუდია თბილისში (<a href="https://404friends.ge" target="_blank" rel="noopener">404friends.ge</a>). აქ აღწერილ პერსონალურ მონაცემებთან მიმართებით 404 Friends არის <b>დამმუშავებელი</b> „პერსონალურ მონაცემთა დაცვის შესახებ“ საქართველოს კანონის მნიშვნელობით (GDPR-ის ტერმინოლოგიით controller).</p>
<p>ამ პოლიტიკასთან დაკავშირებულ ნებისმიერ საკითხზე მოგვწერეთ: {M}. გიპასუხებთ ქართულად ან ინგლისურად.</p>
"""),
("scope", "2. რას მოიცავს ეს პოლიტიკა", f"""
<p>პოლიტიკა ეხება სამ რამეს, რაზეც ჩვენ ვაგებთ პასუხს:</p>
<ul>
<li>ვებგვერდს <b>lightbrowser.net</b> (ქართული, ინგლისური და რუსული ვერსიები);</li>
<li>პროგრამას <b>Light Browser</b> Windows-ისა და Linux-ისთვის;</li>
<li>ბრაუზერისთვის ჩვენ მიერ გაშვებულ სერვერს მისამართზე <b>{API}</b>, რომელიც სინქრონიზაციის ანგარიშებსა და მისამართების ზოლის შეთავაზებებს უზრუნველყოფს.</li>
</ul>
<p>პოლიტიკა არ ვრცელდება თქვენ მიერ მონახულებულ საიტებზე, არჩეულ საძიებო სისტემაზე, დაყენებულ გაფართოებებზე, პროქსიებსა და Tor-ის ქსელზე, ასევე იმ AI აგენტებზე, რომლებსაც დააკავშირებთ. მათ საკუთარი პოლიტიკა აქვთ; მე-9 ნაწილში ახსნილია, სად ეხებიან ისინი ბრაუზერს.</p>
"""),
("website", "3. ვებგვერდი", f"""
<p><b>ჰოსტინგი.</b> lightbrowser.net სტატიკური საიტია, რომელსაც GitHub Pages ემსახურება. გვერდის გახსნისას GitHub იღებს თქვენს IP მისამართს, მოთხოვნილ გვერდს და თქვენი ბრაუზერის მიერ გაგზავნილ სათაურებს (ისევე, როგორც ნებისმიერი ვებსერვერი) და შესაძლოა უსაფრთხოებისა და ტექნიკური მიზნებისთვის ჩაიწეროს ისინი. ამ მონაცემებს GitHub ამუშავებს საკუთარი პოლიტიკით: <a href="{GH_PRIV}" target="_blank" rel="noopener">GitHub General Privacy Statement</a>. ამ ჩანაწერებს ჩვენ არ ვიღებთ.</p>
<p><b>არც cookie, არც ანალიტიკა.</b> საიტი cookie-ებს არ ქმნის და არ ტვირთავს ანალიტიკის, სარეკლამო ან სათვალთვალო სკრიპტებს. შრიფტები და სურათები თავად lightbrowser.net-იდან იტვირთება.</p>
<p><b>ლოკალური მეხსიერება.</b> საიტის სკრიპტი თქვენი ბრაუზერის ლოკალურ მეხსიერებაში (localStorage) ორ რამეს ინახავს: არჩეულ ღია ან მუქ თემას და უახლესი ვერსიის მონაცემებს (ვერსია, ფაილების ზომა) 15 წუთით, რომ გვერდები უფრო სწრაფად ჩაიტვირთოს. ორივე თქვენს ბრაუზერში რჩება და მისი წაშლა საიტის მონაცემების გასუფთავებით შეგიძლიათ.</p>
<p><b>ვერსიების მონაცემები და ჩამოტვირთვა.</b> მიმდინარე ვერსიისა და ცვლილებების საჩვენებლად თქვენი ბრაუზერი პირდაპირ GitHub-ის საჯარო API-ს (api.github.com) მიმართავს. ფაილები GitHub Releases-იდან ჩამოიტვირთება. ამ მოთხოვნებს GitHub ზემოთ აღწერილი წესით ხედავს.</p>
<p><b>ელფოსტა.</b> თუ მოგვწერთ, მივიღებთ თქვენს მისამართს და იმას, რასაც გამოგვიგზავნით, და მას მხოლოდ პასუხისთვის გამოვიყენებთ.</p>
"""),
("device", "4. ბრაუზერი: რა რჩება თქვენს მოწყობილობაზე", f"""
<p>Light Browser თქვენს მონაცემებს თქვენსავე პროფილის საქაღალდეში ინახავს: Windows-ზე <code>%LOCALAPPDATA%\\LightBrowser\\Profile</code>, Linux-ზე <code>~/.config/lightbrowser</code> და <code>~/.cache/lightbrowser</code>. აქ ინახება:</p>
<ul>
<li>დათვალიერების ისტორია (მხოლოდ ამ მოწყობილობაზე; არასოდეს სინქრონიზდება და არავის ეგზავნება);</li>
<li>სანიშნეები, შენახული პაროლები და ავტომატური შევსების ჩანაწერები (პაროლები და ლოკალური საცავი დაშიფრულია Windows DPAPI-ით, Linux-ზე კი სისტემური გასაღებების საცავში შენახული გასაღებით);</li>
<li>პარამეტრები, ბოლო სესიის ტაბები, ჩამოტვირთვების სია და საიტების ნებართვები;</li>
<li>cookie-ები, ქეში და საიტების მეხსიერება, რომელსაც ვებ-ძრავი მართავს;</li>
<li>AI სესიების პარამეტრები, შენახული სცენარები (flows) და განრიგები.</li>
</ul>
<p>არცერთ მათგანზე წვდომა ჩვენ არ გვაქვს. Private, Shadow, Mask, Ghost, Disposable და Ghost Internet ტაბები ისტორიას არ ინახავენ, cookie-ებსა და საიტის მონაცემებს კი მხოლოდ სესიის განმავლობაში ტოვებენ. ყველაფრის წასაშლელად წაშალეთ ბრაუზერი და პროფილის საქაღალდე.</p>
<p><b>ტელემეტრია არ არის.</b> ბრაუზერი არც ჩვენ და არც სხვას არ უგზავნის გამოყენების სტატისტიკას, ავარიის ანგარიშებს ან იდენტიფიკატორებს.</p>
"""),
("requests", "5. მოთხოვნები, რომლებსაც ბრაუზერი თავად აგზავნის", f"""
<p>თქვენ მიერ გახსნილი გვერდების გარდა, ეს არის ყველა კავშირი, რომელსაც Light Browser 1.18.0 საკუთარი ინიციატივით ამყარებს. არცერთი მათგანი არ შეიცავს ანგარიშის ან მოწყობილობის იდენტიფიკატორს, თუ ცხრილში სხვა რამ არ წერია. თითოეული მათგანი თქვენს IP მისამართს იმ სერვერს უმჟღავნებს, რომელსაც მიმართავს.</p>
<div class="tbl-wrap"><table class="data lg-req">
<thead><tr><th scope="col">ფუნქცია · ადრესატი</th><th scope="col">რა იგზავნება</th><th scope="col">როდის</th></tr></thead>
<tbody>
<tr><td><b>განახლებები</b><br>api.github.com, github.com</td><td>უახლესი ვერსიის მოთხოვნა; შემდეგ ინსტალერი და მისი საკონტროლო ჯამის ფაილი.</td><td>ჩართვიდან 15 წამში, შემდეგ ყოველ საათში (Windows). Linux იმავე წყაროდან აჩვენებს შეტყობინებას.</td></tr>
<tr><td><b>რეკლამისა და ტრეკერების ფილტრები</b><br>lightbrowser.net, easylist.to, pgl.yoyo.org, raw.githubusercontent.com, adaway.org</td><td>ჩვეულებრივი ჩამოტვირთვის მოთხოვნები, უკვე არსებული ასლის თარიღით.</td><td>ყოველ 6 საათში, სანამ ბრაუზერი ჩართულია, ან როცა აირჩევთ „ფილტრების განახლებას“.</td></tr>
<tr><td><b>დაცული DNS</b> (Windows)<br>cloudflare-dns.com</td><td>იმ საიტების სახელები, რომლებთანაც ბრაუზერს დაკავშირება სჭირდება, დაშიფრული DNS-ით. Cloudflare-ის პოლიტიკა: <a href="{CF_PRIV}" target="_blank" rel="noopener">1.1.1.1 privacy</a>.</td><td>ყოველთვის, როცა საიტის სახელი უნდა გაირკვეს. ასევე გამოიყენება მესამე მხარის ჰოსტებში ფარული (CNAME) ტრეკერების შესამოწმებლად.</td></tr>
<tr><td><b>მისამართების ზოლის შეთავაზებები</b><br>{API} (ჩვენი სერვერი)</td><td>მისამართების ზოლში აკრეფილი ტექსტი, პატარა ასოებით, მეორე სიმბოლოდან; ან Discover-ის ველში შეყვანილი სიტყვა.</td><td>აკრეფისას, მოკლე პაუზის შემდეგ. 1.18.0-ში ეს ყველა ტაბში ხდება, პირად ტაბებშიც.</td></tr>
<tr><td><b>საიტების საერთო ბაზა</b><br>{API} (ჩვენი სერვერი)</td><td>მონახულებული საიტის დომენი, გვერდის მეტამონაცემების საკვანძო სიტყვები და საიტის სახელი (მხოლოდ მთავარ გვერდზე ყოფნისას). იხ. მე-7 ნაწილი.</td><td>თითო დომენზე ერთხელ სესიის განმავლობაში, მხოლოდ ჩვეულებრივ ტაბებში. შეიძლება გამოირთოს.</td></tr>
<tr><td><b>სინქრონიზაცია</b><br>{API} (ჩვენი სერვერი)</td><td>თქვენი ელფოსტა, ანგარიშის პაროლი და დაშიფრული მონაცემები. იხ. მე-6 ნაწილი.</td><td>მხოლოდ მაშინ, თუ ანგარიშს შექმნით ან შეხვალთ.</td></tr>
<tr><td><b>იმპორტის დამხმარე პროგრამა</b><br>github.com</td><td>lbimport.exe-ის ჩამოტვირთვა, SHA-256 ჯამით შემოწმებული.</td><td>როცა იმპორტისთვის პირველად დააჭერთ „ბრაუზერების მოძებნას“.</td></tr>
<tr><td><b>გაფართოებები</b><br>chromewebstore.google.com, clients2.google.com</td><td>Google-ისადმი მოთხოვნები Chrome Web Store-ის გაფართოების დასაყენებლად.</td><td>როცა გაფართოებას აყენებთ, ან როცა სინქრონიზაცია მას სხვა მოწყობილობაზე აყენებს.</td></tr>
<tr><td><b>დამატებითი ბლოკირება AdGuard-ით</b><br>github.com</td><td>AdGuard-ის გაფართოების ჩამოტვირთვა.</td><td>მხოლოდ თუ ჩართავთ (თავიდან გამორთულია).</td></tr>
<tr><td><b>Tor</b><br>aus1.torproject.org, dist.torproject.org</td><td>Tor Expert Bundle-ის ჩამოტვირთვა.</td><td>როცა „IP-ის დამალვაში“ პირველად აირჩევთ Tor-ს.</td></tr>
<tr><td><b>უფასო პროქსიების ნაკრები</b><br>raw.githubusercontent.com, api.proxyscrape.com</td><td>საჯარო პროქსი-სიების ჩამოტვირთვა.</td><td>მხოლოდ თუ ამ ნაკრებს აირჩევთ.</td></tr>
<tr><td><b>ჩემი IP-ის შემოწმება</b><br>api.ipify.org</td><td>მოთხოვნა, რომელიც აბრუნებს მისამართს, რომელსაც საიტები ხედავენ.</td><td>როცა დააჭერთ „ჩემი IP-ის შემოწმებას“.</td></tr>
</tbody></table></div>
<p>ჩვეულებრივი დათვალიერებისას კიდევ ორი რამ ხდება: ძიებისას თქვენი მოთხოვნა თქვენ მიერ არჩეულ საძიებო სისტემას ეგზავნება; ხოლო თუ „წინასწარი დაკავშირება“ (Preconnect) ჩართულია, ბრაუზერი ოდნავ ადრე უკავშირდება საიტებს, რომლებსაც, სავარაუდოდ, მალე გახსნით (რომლებზეც მაუსს აჩერებთ ან ხშირად სტუმრობთ). ორივე შემთხვევაში მონაცემი მხოლოდ შესაბამის საიტს აღწევს.</p>
<p>თავად ვებ-ძრავს Microsoft (Windows-ზე WebView2) ან თქვენი Linux-ის დისტრიბუტივი (WebKitGTK) გვაწვდის. როგორ აახლებს Microsoft WebView2-ს და რა დიაგნოსტიკურ მონაცემებს აგროვებს Windows, ამას Microsoft-ის პოლიტიკა და თქვენი Windows-ის პარამეტრები განსაზღვრავს და არა ჩვენ.</p>
"""),
("sync", "6. სინქრონიზაციის ანგარიშები", f"""
<p>სინქრონიზაცია ნებაყოფლობითია. ანგარიშის შექმნისას ჩვენი სერვერი ({API}) ინახავს:</p>
<ul>
<li>თქვენს <b>ელფოსტის მისამართს</b>, რომელიც ანგარიშის სახელად გამოიყენება;</li>
<li>ანგარიშის <b>პაროლის ჰეშს</b> (Argon2id), თავად პაროლს კი არასოდეს;</li>
<li>შემთხვევით <b>მარილს</b> (salt), რომლითაც თქვენი მოწყობილობები დაშიფვრის გასაღებს აწარმოებენ;</li>
<li><b>შესვლის ტოკენებს</b>, მხოლოდ ჰეშის სახით, თითოეულს წარწერით „LightBrowser“ და ვადით (60 დღე);</li>
<li><b>სინქრონიზებულ ჩანაწერებს</b>: სანიშნეებს, შენახულ პაროლებს, ავტომატური შევსების ჩანაწერებს, პარამეტრებს და თქვენ მიერ დაყენებული Chrome Web Store-ის გაფართოებების იდენტიფიკატორებს. თითოეული ჩანაწერი გაგზავნამდე თქვენსავე მოწყობილობაზე იშიფრება AES-256-GCM-ით, <b>სინქრონიზაციის ფრაზიდან</b> მიღებული გასაღებით. ჩანაწერების სახელები მხოლოდ გასაღებიანი ჰეშის სახით იგზავნება.</li>
</ul>
<p>სერვერი მხოლოდ მეტამონაცემებს ხედავს: ჩანაწერის სახეობას (მაგალითად, „სანიშნეები“), ზომას, ცვლილების დროსა და ვერსიის ნომერს. ჩანაწერის წაშლისას სერვერზე ცარიელი ნიშნული რჩება, რომ წაშლა თქვენს სხვა მოწყობილობებსაც მიაღწიოს.</p>
<p><b>რაც თქვენს მოწყობილობას არასოდეს ტოვებს:</b> სინქრონიზაციის ფრაზა, მისგან მიღებული გასაღებები და ჩანაწერების წაკითხვადი შინაარსი. დათვალიერების ისტორია არ სინქრონიზდება. რადგან ფრაზა ჩვენთან არასოდეს ხვდება, <b>თქვენს მონაცემებს ვერ წავიკითხავთ და ვერც აღვადგენთ, თუ ფრაზა დაგავიწყდათ</b>.</p>
<p><b>მოთხოვნების ჟურნალი.</b> როგორც ვებსერვისების უმეტესობა, ჩვენი სერვერიც იწერს მოთხოვნებს (დრო, მოთხოვნილი მისამართი, თქვენი IP მისამართი) სერვისის გამართული მუშაობისა და ბოროტად გამოყენების აღკვეთისთვის, ხოლო შესვლის მცდელობების შესაზღუდად მეხსიერებაში ითვლის მოთხოვნებს თითოეული IP მისამართიდან.</p>
<p><b>ანგარიშის წაშლა.</b> ანგარიშიდან გასვლა მას მხოლოდ ამ მოწყობილობიდან შლის, სერვერზე კი მონაცემები რჩება. ანგარიშისა და მასთან შენახული ყველა ჩანაწერის წასაშლელად მოგვწერეთ {MR} ანგარიშის ელფოსტიდან. ანგარიშს, მის ტოკენებსა და ყველა ჩანაწერს ერთად წავშლით.</p>
<p><b>დამუშავების საფუძველი.</b> თქვენ მიერ მოთხოვნილი სინქრონიზაციის სერვისის მიწოდება (GDPR-ით, ხელშეკრულების შესრულება, მუხლი 6(1)(b)); მოთხოვნების ჟურნალი და შეზღუდვები სერვისის უსაფრთხოებისთვის (ჩვენი კანონიერი ინტერესი, მუხლი 6(1)(f)). საქართველოს კანონი დამუშავებას იმავე საფუძვლებით უშვებს.</p>
"""),
("pool", "7. საიტების საერთო ბაზა და შეთავაზებები", f"""
<p>Light Browser მისამართების ზოლსა და Discover-ის გვერდზე საიტებს სთავაზობს ბაზიდან, რომელსაც მისი მომხმარებლები ერთად ქმნიან. ჩვენს სერვერზე ეს ბაზა <b>თითო დომენზე ერთ ჩანაწერს</b> შეიცავს: დომენს, კატეგორიას, საიტის მოკლე სახელს, თემატურ ჭდეებს და ვიზიტების რაოდენობას. მასში არ არის გვერდების მისამართები, საძიებო სიტყვები, მომხმარებლის ან მოწყობილობის იდენტიფიკატორები და არაფერი, რაც დომენს კონკრეტულ ადამიანს დაუკავშირებდა.</p>
<p><b>რას აგზავნის ჩვეულებრივი ტაბი:</b> დომენს, გვერდის მეტა-ჭდეების საკვანძო სიტყვებს და საიტის სახელს, როცა მის მთავარ გვერდზე ხართ. თითო დომენზე ერთხელ სესიის განმავლობაში, ჯგუფურად. ის არასოდეს აგზავნის გვერდის მისამართის ნაწილს ან მოთხოვნის პარამეტრებს, შიდა გვერდების სათაურებს, თქვენს ისტორიას, სანიშნეებს ან იმპორტირებულ მონაცემებს. პირადი რეჟიმის ტაბები არაფერს აგზავნიან. ჩვენი სერვერი ასევე უგულებელყოფს ელფოსტის, მესინჯერების, ბანკების, ღრუბლოვანი დოკუმენტებისა და ავტორიზაციის ჰოსტებს.</p>
<p><b>შეთავაზებები:</b> შეთავაზებების საჩვენებლად ბრაუზერი მისამართების ზოლში აკრეფილ ტექსტს ჩვენს სერვერს უგზავნის, როგორც ეს მე-5 ნაწილშია აღწერილი. მოთხოვნა ბაზაში არ ინახება, მაგრამ ჩვენს სერვერს თქვენს IP მისამართთან ერთად აღწევს და შეიძლება მოთხოვნების ჟურნალში მოხვდეს.</p>
<p><b>გამორთვა:</b> პარამეტრებში (ან პირველი გაშვების ოსტატში) გამორთეთ <i>საერთო შეთავაზებები</i>. 1.18.0-ში ეს წყვეტს ვიზიტების შესახებ შეტყობინებებს, მაგრამ აკრეფისას შეთავაზებების მოთხოვნებს ჯერ არ წყვეტს.</p>
<p><b>დამუშავების საფუძველი:</b> გამორთვადი შეთავაზებების მიწოდება (ჩვენი კანონიერი ინტერესი: გამოსადეგი მისამართების ზოლი, GDPR-ის მუხლი 6(1)(f)). შეგიძლიათ ნებისმიერ დროს გააპროტესტოთ ფუნქციის გამორთვით ან ჩვენთვის მოწერით.</p>
"""),
("ai", "8. AI კავშირი", f"""
<p>AI კავშირი (<code>lb://ai</code>) თქვენ მიერ არჩეულ AI აგენტს, მაგალითად Claude-ს, ბრაუზერის ტაბების მართვის საშუალებას აძლევს. ის მთლიანად თქვენს კომპიუტერზე მუშაობს: თითოეული სესია მხოლოდ 127.0.0.1-ზე უსმენს (სხვა კომპიუტერებიდან მიუწვდომელია), ერთჯერად გასაღებს ითხოვს და ვებგვერდებიდან მოსულ მოთხოვნებს უარყოფს. სესიის გასაღებები და პარამეტრები თქვენს პროფილის საქაღალდეში რჩება. <b>AI კავშირიდან ჩვენ არაფერი გვეგზავნება.</b></p>
<p>დაკავშირებულ აგენტს შეუძლია წაიკითხოს ის გვერდები და ტაბები, რომლებზეც წვდომას მისცემთ, და ეს შინაარსი საკუთარ მომწოდებელს გაუგზავნოს (მაგალითად, Claude-ის შემთხვევაში Anthropic-ს). ამას აგენტისა და მისი მომწოდებლის პირობები და პოლიტიკა არეგულირებს და არა ჩვენი. პირადი რეჟიმის ტაბები, შიდა <code>lb://</code> გვერდები და „ანგარიშისა და სინქრონიზაციის“ გვერდი აგენტისთვის არასოდეს არის ხელმისაწვდომი.</p>
"""),
("third", "9. Tor, პროქსიები და სხვა მესამე მხარეები", f"""
<p><b>Tor.</b> თუ „IP-ის დამალვაში“ Tor-ს აირჩევთ, თქვენი ტრაფიკი მოხალისეების მიერ მართულ Tor-ის ქსელში გაივლის. გასასვლელ კვანძს (exit relay) შეუძლია დაინახოს ტრაფიკი, რომელიც HTTPS-ით არ არის დაშიფრული. Tor Project-ის პროგრამა torproject.org-იდან ჩამოიტვირთება.</p>
<p><b>უფასო პროქსიების ნაკრები.</b> ეს საჯარო პროქსიებია, რომლებსაც უცნობი მესამე პირები მართავენ, და ბრაუზერი მათ არასანდოდ აღნიშნავს. პროქსის მფლობელს შეუძლია დაინახოს, რომელ საიტებს უკავშირდებით, და ნებისმიერი ტრაფიკი, რომელიც HTTPS-ით არ არის დაშიფრული. მგრძნობიარე საქმისთვის ისინი არ გამოიყენოთ.</p>
<p><b>საკუთარი პროქსი.</b> თუ საკუთარ პროქსის მიუთითებთ, მისი მფლობელი თქვენს ტრაფიკს ასევე ხედავს.</p>
<p><b>საიტები, საძიებო სისტემები და გაფართოებები</b>, რომლებსაც იყენებთ, იღებენ იმას, რასაც მათ ნებისმიერი ბრაუზერი უგზავნის, და საკუთარ პოლიტიკას მისდევენ. Light Browser-ის ბლოკერი და დაცვის დონეები ამცირებს იმას, რასაც ისინი იგებენ, მაგრამ ვერ აკონტროლებს, რას გააკეთებენ ისინი მიღებული ინფორმაციით.</p>
"""),
("recipients", "10. ვინ იღებს მონაცემებს კიდევ", f"""
<p>პერსონალურ მონაცემებს არ ვყიდით, არ ვაქირავებთ და სარეკლამო მიზნით არავის ვუზიარებთ. მონაცემებს ჩვენი სახელით ან ჩვენამდე მოსვლის გზაზე მხოლოდ ესენი ამუშავებენ:</p>
<ul>
<li><b>GitHub, Inc.</b>: ვებგვერდის, ჩამოსატვირთი ფაილებისა და ხარვეზების სიის ჰოსტინგი;</li>
<li><b>ჩვენი ჰოსტინგის მომწოდებელი</b>: {API} სერვერის მუშაობა სინქრონიზაციისა და შეთავაზებებისთვის;</li>
<li><b>ჩვენი ელფოსტის მომწოდებელი</b>: {MAIL}-ზე გამოგზავნილი წერილების მიწოდება.</li>
</ul>
<p>Cloudflare (DNS), Google (Web Store), ფილტრების სიების ავტორები, Tor Project და ipify მოთხოვნებს პირდაპირ თქვენი ბრაუზერიდან იღებენ, როცა მე-5 ნაწილში ჩამოთვლილ ფუნქციებს იყენებთ; ისინი ჩვენი უფლებამოსილი პირები არ არიან. მონაცემებს ხელისუფლების ორგანოებს მხოლოდ საქართველოს კანონმდებლობით გათვალისწინებულ შემთხვევაში გადავცემთ, სინქრონიზებული ჩანაწერებიდან კი მხოლოდ დაშიფრული სახით გადაცემა შეგვიძლია.</p>
"""),
("transfers", "11. მონაცემების საერთაშორისო გადაცემა", f"""
<p>GitHub აშშ-ში მდებარე კომპანიაა და ვებგვერდისა და ჩამოტვირთვის მოთხოვნებს ამუშავებს იქ და სხვა ქვეყნებში, საკუთარ პოლიტიკაში აღწერილი გარანტიებით.</p>
<p>{API} სერვერს ჩვენთვის ჰოსტინგის მომწოდებელი მართავს. მომწოდებლისა და ქვეყნის დასახელებას აქ დავამატებთ; მანამდე მოგვწერეთ {M} და გეტყვით. თუ მონაცემები საქართველოს ან ევროკავშირის/ევროპის ეკონომიკური ზონის ფარგლებს გარეთ გადის, ვეყრდნობით საქართველოს კანონმდებლობითა და GDPR-ით გათვალისწინებულ გარანტიებს, მაგალითად, ადეკვატურობის გადაწყვეტილებას ან სტანდარტულ სახელშეკრულებო პირობებს. სინქრონიზებული ჩანაწერები თქვენს მოწყობილობას უკვე დაშიფრული სახით ტოვებს.</p>
"""),
("retention", "12. რამდენ ხანს ვინახავთ მონაცემებს", """
<ul>
<li><b>სინქრონიზაციის ანგარიში და ჩანაწერები:</b> სანამ ანგარიშის წაშლას არ მოითხოვთ. წაშლილი ჩანაწერების ნიშნულები ანგარიშთან ერთად ინახება.</li>
<li><b>შესვლის ტოკენები:</b> 60 დღე, ან ანგარიშიდან გასვლამდე.</li>
<li><b>სერვერის მოთხოვნების ჟურნალი:</b> მხოლოდ იმდენ ხანს, რამდენიც სერვისის მუშაობასა და დაცვას სჭირდება.</li>
<li><b>საიტების საერთო ბაზა:</b> დომენების ჩანაწერები ბაზის არსებობის განმავლობაში ინახება; ისინი პერსონალურ მონაცემებს არ შეიცავს.</li>
<li><b>ჩვენთვის გამოგზავნილი წერილები:</b> იმდენ ხანს, რამდენიც თქვენი საკითხის განხილვასა და შემდგომ მიმოწერას სჭირდება.</li>
<li><b>ვებგვერდის ჟურნალები GitHub-ზე:</b> GitHub-ის მიერ დადგენილი ვადით.</li>
</ul>
"""),
("security", "13. უსაფრთხოება", f"""
<p>ჩვენს სერვერთან ყველა კავშირი HTTPS-ით, TLS 1.2-ით ან 1.3-ით მყარდება. ანგარიშის პაროლები Argon2id-ით ჰეშირდება, შესვლის ტოკენები მხოლოდ ჰეშის სახით ინახება, სინქრონიზებული ჩანაწერები ბოლომდე დაშიფრულია, განახლებები კი მხოლოდ SHA-256 საკონტროლო ჯამის დამთხვევის შემდეგ ყენდება. ეს მექანიზმები და სისუსტის შეტყობინების წესი აღწერილია <a href="{href('security/', 'ka')}">უსაფრთხოების გვერდზე</a>.</p>
"""),
("rights", "14. თქვენი უფლებები", f"""
<p>„პერსონალურ მონაცემთა დაცვის შესახებ“ საქართველოს კანონით და, თუ ევროკავშირში ან ევროპის ეკონომიკურ ზონაში იმყოფებით, მონაცემთა დაცვის ზოგადი რეგულაციით (GDPR) გაქვთ უფლება:</p>
<ul>
<li><b>მიიღოთ ინფორმაცია</b> იმის შესახებ, თქვენზე რა მონაცემებს ვინახავთ, და მიიღოთ მათი ასლი;</li>
<li>მოითხოვოთ მონაცემების <b>გასწორება</b>, განახლება ან შევსება;</li>
<li>მოითხოვოთ მონაცემების <b>წაშლა</b>, მათი დამუშავების შეწყვეტა ან დაბლოკვა;</li>
<li><b>გააპროტესტოთ</b> ჩვენს კანონიერ ინტერესზე დაფუძნებული დამუშავება, მაგალითად, საიტების საერთო ბაზა;</li>
<li>მიიღოთ ჩვენთვის მოწოდებული მონაცემები გადატანად ფორმატში, თუ ამას კანონი ითვალისწინებს;</li>
<li>გამოიხმოთ თანხმობა, თუ დამუშავება თანხმობას ეფუძნება;</li>
<li><b>მიმართოთ საზედამხედველო ორგანოს</b>: საქართველოში <a href="{PDPS}" target="_blank" rel="noopener">პერსონალურ მონაცემთა დაცვის სამსახურს</a>, ევროკავშირსა და ევროპის ეკონომიკურ ზონაში თქვენი ქვეყნის მონაცემთა დაცვის ორგანოს (<a href="{EDPB}" target="_blank" rel="noopener">ევროკავშირის ორგანოების სია</a>).</li>
</ul>
<p>ამ უფლებებით სარგებლობისთვის მოგვწერეთ {MR}. სინქრონიზაციის ანგარიშთან დაკავშირებით, გთხოვთ, ანგარიშის ელფოსტიდან მოგვწეროთ, რომ დავრწმუნდეთ, ანგარიში თქვენია. გიპასუხებთ კანონით დადგენილ ვადაში (GDPR-ით ერთი თვის განმავლობაში). თქვენ შესახებ გადაწყვეტილებებს ავტომატიზებულად არ ვიღებთ.</p>
<p>ზოგი შეზღუდვა თავად სისტემის აგებულებიდან მომდინარეობს: სინქრონიზებული ჩანაწერების შინაარსს ვერ გაჩვენებთ, რადგან მათ ვერ ვშიფრავთ, ხოლო საიტების საერთო ბაზაში თქვენს წვლილს ვერ ვიპოვით, რადგან ის თქვენთან დაკავშირებული არ არის.</p>
"""),
("children", "15. ბავშვები", f"""
<p>Light Browser ზოგადი დანიშნულების პროგრამაა და ბავშვებზე არ არის გათვლილი. 16 წლამდე ბავშვმა სინქრონიზაციის ანგარიში მხოლოდ მშობლის ან კანონიერი წარმომადგენლის თანხმობით უნდა შექმნას. თუ ფიქრობთ, რომ ბავშვმა ანგარიში ასეთი თანხმობის გარეშე შექმნა, მოგვწერეთ {M} და ანგარიშს წავშლით.</p>
"""),
("changes", "16. ცვლილებები პოლიტიკაში", f"""
<p>თუ ბრაუზერი ახალი სახის მონაცემის გაგზავნას დაიწყებს ან პოლიტიკა არსებითად შეიცვლება, ჯერ ამ გვერდსა და მის თარიღს განვაახლებთ და ცვლილებას ვერსიის აღწერაშიც მივუთითებთ. წინა ვერსიებს მოთხოვნისამებრ მოგაწვდით.</p>
"""),
("contact", "17. კონტაქტი", f"""
<p>404 Friends, თბილისი, საქართველო · {M} · <a href="https://404friends.ge" target="_blank" rel="noopener">404friends.ge</a></p>
"""),
  ],
),
"ru": dict(
  title="Политика конфиденциальности | Light Browser",
  desc="Что Light Browser хранит на вашем устройстве, какие запросы отправляет и куда, что хранит сервер синхронизации и какие у вас права по закону Грузии и GDPR.",
  kicker="Правовая информация", h1="Политика конфиденциальности",
  lead="Как сайт Light Browser, сам браузер и наш сервис синхронизации обращаются с вашими данными, изложенное простым языком.",
  updated="Последнее обновление: 30 ноября 2026 года · действует для Light Browser 1.18.0",
  side="На этой странице",
  note="Эта политика описывает, как Light Browser работает сегодня. Она не является юридической консультацией; если что-то в ней непонятно, напишите нам.",
  sum_h="Коротко",
  summary=[
    "<b>Сайт</b> не использует cookie, аналитику и трекеры. Он размещён на GitHub Pages, поэтому GitHub, как и любой хостинг, видит ваш IP-адрес.",
    "<b>Браузер</b> не отправляет статистику использования. История, открытые вкладки, пароли и настройки хранятся на вашем устройстве.",
    "<b>Некоторые функции сами обращаются к серверам</b>: обновления и списки фильтров, защищённый DNS через Cloudflare и подсказки в адресной строке с нашего сервера. Все такие обращения перечислены ниже.",
    "<b>Синхронизация</b> необязательна и защищена сквозным шифрованием. Наш сервер хранит ваш адрес электронной почты и зашифрованные данные, которые он не может прочитать. Если вы забудете парольную фразу синхронизации, восстановить эти данные не сможет никто, в том числе мы.",
    "<b>ИИ-агенты</b> подключаются только через ваш собственный компьютер. Мы ничего не получаем; что агент делает с прочитанным, определяют сам агент и его поставщик.",
    f"<b>Вы можете запросить</b> доступ к своим данным, их исправление или удаление по адресу {M}.",
  ],
  sections=[
("who", "1. Кто мы", f"""
<p>Light Browser и lightbrowser.net создаёт <b>404 Friends</b>, студия разработки программного обеспечения из Тбилиси, Грузия (<a href="https://404friends.ge" target="_blank" rel="noopener">404friends.ge</a>). В отношении персональных данных, описанных в этой политике, 404 Friends является контролёром (оператором) данных в значении Закона Грузии «О защите персональных данных» и GDPR.</p>
<p>По всем вопросам, связанным с этой политикой, пишите на {M}. Мы отвечаем на английском или грузинском языке.</p>
"""),
("scope", "2. Сфера действия политики", f"""
<p>Политика распространяется на три объекта, за которые мы отвечаем:</p>
<ul>
<li>сайт <b>lightbrowser.net</b> (на английском, грузинском и русском языках);</li>
<li>программу <b>Light Browser</b> для Windows и Linux;</li>
<li>сервер, который мы поддерживаем для браузера по адресу <b>{API}</b> и который обеспечивает аккаунты синхронизации и подсказки в адресной строке.</li>
</ul>
<p>Политика не распространяется на посещаемые вами сайты, выбранную вами поисковую систему, установленные расширения, прокси-серверы и сеть Tor, а также на подключаемых вами ИИ-агентов. У них собственные политики; в разделе 9 описано, где они соприкасаются с браузером.</p>
"""),
("website", "3. Сайт", f"""
<p><b>Хостинг.</b> lightbrowser.net представляет собой статический сайт, который обслуживает GitHub Pages. Когда вы открываете страницу, GitHub, как и любой веб-сервер, получает ваш IP-адрес, адрес запрошенной страницы и заголовки, которые отправляет ваш браузер, и может записывать их в журналы в целях безопасности и эксплуатации. GitHub обрабатывает эти данные в соответствии с <a href="{GH_PRIV}" target="_blank" rel="noopener">GitHub General Privacy Statement</a>. Мы эти журналы не получаем.</p>
<p><b>Без cookie и аналитики.</b> Сайт не устанавливает cookie и не загружает скрипты аналитики, рекламы или отслеживания. Шрифты и изображения загружаются с самого lightbrowser.net.</p>
<p><b>Локальное хранилище.</b> Скрипт сайта сохраняет в локальном хранилище вашего браузера (localStorage) две вещи: выбранную светлую или тёмную тему и сведения о последней версии (номер версии, размеры файлов) на 15 минут, чтобы страницы загружались быстрее. Обе записи остаются в вашем браузере, и вы можете удалить их, очистив данные сайта.</p>
<p><b>Сведения о версиях и загрузки.</b> Чтобы показать текущую версию и описание изменений, ваш браузер напрямую обращается к публичному API GitHub (api.github.com). Файлы загружаются с GitHub Releases. GitHub видит эти запросы так же, как описано выше.</p>
<p><b>Электронная почта.</b> Если вы нам пишете, мы получаем ваш адрес и всё, что вы отправили, и используем это только для ответа вам.</p>
"""),
("device", "4. Браузер: что хранится на вашем устройстве", f"""
<p>Light Browser хранит ваши данные в папке вашего профиля: в Windows это <code>%LOCALAPPDATA%\\LightBrowser\\Profile</code>, в Linux <code>~/.config/lightbrowser</code> и <code>~/.cache/lightbrowser</code>. Там хранятся:</p>
<ul>
<li>история просмотров (только на этом устройстве, никогда не синхронизируется и никому не передаётся);</li>
<li>закладки, сохранённые пароли и данные автозаполнения (пароли и локальное хранилище зашифрованы с помощью Windows DPAPI, а в Linux ключом из системной связки ключей);</li>
<li>настройки, вкладки последнего сеанса, список загрузок и разрешения сайтов;</li>
<li>cookie, кеш и хранилище сайтов, которыми управляет веб-движок;</li>
<li>настройки ИИ-сессий, сохранённые сценарии (flows) и расписания.</li>
</ul>
<p>У нас нет доступа ни к чему из этого. Вкладки Private, Shadow, Mask, Ghost, Disposable и Ghost Internet не записывают историю и хранят cookie и данные сайтов только в течение сеанса. Чтобы удалить всё, удалите браузер и папку профиля.</p>
<p><b>Телеметрии нет.</b> Браузер не отправляет ни нам, ни кому-либо ещё статистику использования, отчёты о сбоях или идентификаторы.</p>
"""),
("requests", "5. Запросы, которые браузер отправляет самостоятельно", f"""
<p>Помимо открываемых вами страниц, ниже перечислены все соединения, которые Light Browser 1.18.0 устанавливает по собственной инициативе. Ни одно из них не содержит идентификатора аккаунта или устройства, если в строке таблицы не указано иное. Каждое соединение раскрывает ваш IP-адрес серверу, к которому оно направлено.</p>
<div class="tbl-wrap"><table class="data lg-req">
<thead><tr><th scope="col">Функция · получатель</th><th scope="col">Что отправляется</th><th scope="col">Когда</th></tr></thead>
<tbody>
<tr><td><b>Обновления</b><br>api.github.com, github.com</td><td>Запрос сведений о последней версии; затем установщик и файл с его контрольной суммой.</td><td>Через 15 секунд после запуска, затем каждый час (Windows). В Linux браузер показывает уведомление из того же источника.</td></tr>
<tr><td><b>Списки фильтров рекламы и трекеров</b><br>lightbrowser.net, easylist.to, pgl.yoyo.org, raw.githubusercontent.com, adaway.org</td><td>Обычные запросы на загрузку с датой уже имеющейся копии.</td><td>Каждые 6 часов, пока браузер запущен, или когда вы выбираете «Обновить фильтры рекламы сейчас».</td></tr>
<tr><td><b>Защищённый DNS</b> (Windows)<br>cloudflare-dns.com</td><td>Имена сайтов, к которым браузеру нужно подключиться, по зашифрованному DNS. Политика резолвера Cloudflare: <a href="{CF_PRIV}" target="_blank" rel="noopener">1.1.1.1 privacy</a>.</td><td>Каждый раз, когда нужно определить адрес сайта. Также используется для проверки сторонних хостов на скрытые (CNAME) трекеры.</td></tr>
<tr><td><b>Подсказки в адресной строке</b><br>{API} (наш сервер)</td><td>Текст из адресной строки в нижнем регистре, начиная со второго символа, либо ключевое слово, введённое в поле Discover.</td><td>Во время ввода, после короткой паузы. В версии 1.18.0 это происходит во всех вкладках, включая приватные.</td></tr>
<tr><td><b>Общая база сайтов</b><br>{API} (наш сервер)</td><td>Домен посещаемого сайта, ключевые слова из метаданных страницы и название сайта (только когда вы находитесь на его главной странице). См. раздел 7.</td><td>Один раз на домен за сеанс, только в обычных вкладках. Можно отключить.</td></tr>
<tr><td><b>Синхронизация</b><br>{API} (наш сервер)</td><td>Ваш адрес электронной почты, пароль аккаунта и зашифрованные данные. См. раздел 6.</td><td>Только если вы создаёте аккаунт или входите в него.</td></tr>
<tr><td><b>Помощник импорта</b><br>github.com</td><td>Загрузка помощника импорта (lbimport.exe) с проверкой по SHA-256.</td><td>Когда вы впервые нажимаете «Найти браузеры» для импорта.</td></tr>
<tr><td><b>Расширения</b><br>chromewebstore.google.com, clients2.google.com</td><td>Запросы к Google для установки расширения из Chrome Web Store.</td><td>Когда вы устанавливаете расширение или когда синхронизация устанавливает ваши расширения на другом устройстве.</td></tr>
<tr><td><b>Дополнительная блокировка с AdGuard</b><br>github.com</td><td>Загрузка расширения AdGuard.</td><td>Только если вы включите эту функцию (по умолчанию выключена).</td></tr>
<tr><td><b>Tor</b><br>aus1.torproject.org, dist.torproject.org</td><td>Загрузка Tor Expert Bundle.</td><td>Когда вы впервые выбираете Tor в разделе «Скрыть мой IP».</td></tr>
<tr><td><b>Пул бесплатных прокси</b><br>raw.githubusercontent.com, api.proxyscrape.com</td><td>Загрузка публичных списков прокси.</td><td>Только если вы выбираете пул бесплатных прокси.</td></tr>
<tr><td><b>Проверка IP</b><br>api.ipify.org</td><td>Запрос, который возвращает адрес, видимый сайтам.</td><td>Когда вы нажимаете «Проверить мой IP».</td></tr>
</tbody></table></div>
<p>При обычном просмотре происходят ещё две вещи: при поиске ваш запрос уходит в выбранную вами поисковую систему, а если включено «Предварительное подключение» (Preconnect), браузер заранее открывает соединения с сайтами, которые вы, вероятно, откроете следующими (на которые вы навели курсор или которые часто посещаете). В обоих случаях данные получают только соответствующие сайты.</p>
<p>Сам веб-движок предоставляет Microsoft (WebView2 в Windows) или ваш дистрибутив Linux (WebKitGTK). То, как Microsoft обновляет WebView2 и какие диагностические данные собирает Windows, регулируется заявлением Microsoft о конфиденциальности и вашими настройками Windows, а не нами.</p>
"""),
("sync", "6. Аккаунты синхронизации", f"""
<p>Синхронизация необязательна. Когда вы создаёте аккаунт, наш сервер {API} хранит:</p>
<ul>
<li>ваш <b>адрес электронной почты</b>, который служит именем аккаунта;</li>
<li><b>хеш пароля аккаунта</b> (Argon2id), но никогда сам пароль;</li>
<li>случайную <b>соль</b> (salt), из которой ваши устройства получают ключ шифрования;</li>
<li><b>токены входа</b>, только в виде хешей, каждый с меткой «LightBrowser» и сроком действия (60 дней);</li>
<li>ваши <b>синхронизированные записи</b>: закладки, сохранённые пароли, данные автозаполнения, настройки и идентификаторы установленных вами расширений Chrome Web Store. Каждая запись перед отправкой шифруется на вашем устройстве алгоритмом AES-256-GCM ключом, полученным из вашей <b>парольной фразы синхронизации</b>. Названия записей передаются только в виде хешей с ключом.</li>
</ul>
<p>Сервер видит только метаданные: тип записи (например, «закладки»), её размер, время изменения и номер ревизии. При удалении записи на сервере остаётся пустая отметка, чтобы удаление дошло до других ваших устройств.</p>
<p><b>Что никогда не покидает ваше устройство:</b> парольная фраза синхронизации, полученные из неё ключи и содержимое ваших записей в читаемом виде. История просмотров не синхронизируется. Поскольку парольной фразы у нас никогда нет, <b>мы не можем прочитать ваши данные и не можем восстановить их, если вы забудете парольную фразу</b>.</p>
<p><b>Журналы запросов.</b> Как и большинство веб-сервисов, наш сервер записывает запросы (время, запрошенный адрес, ваш IP-адрес), чтобы поддерживать работу сервиса и пресекать злоупотребления, а также подсчитывает в оперативной памяти запросы с каждого IP-адреса, чтобы ограничивать попытки входа.</p>
<p><b>Удаление аккаунта.</b> Выход из аккаунта удаляет его только с этого устройства, данные на сервере при этом остаются. Чтобы удалить аккаунт и все сохранённые в нём записи, напишите на {MR} с адреса электронной почты аккаунта. Мы удалим учётную запись, её токены и все её записи одновременно.</p>
<p><b>Правовые основания обработки.</b> Предоставление запрошенного вами сервиса синхронизации (по GDPR это исполнение договора, статья 6(1)(b)); журналы запросов и ограничения частоты обеспечивают безопасность сервиса (наш законный интерес, статья 6(1)(f)). Законодательство Грузии допускает обработку на тех же основаниях.</p>
"""),
("pool", "7. Общая база сайтов и подсказки", f"""
<p>Light Browser предлагает сайты в адресной строке и на странице Discover из базы, которую его пользователи пополняют вместе. Эта база на нашем сервере содержит <b>одну запись на домен</b>: домен, категорию, краткое название сайта, тематические теги и число посещений. В ней нет адресов страниц, поисковых запросов, идентификаторов пользователей или устройств и ничего, что связывало бы домен с конкретным человеком.</p>
<p><b>Что передаёт обычная вкладка:</b> домен, ключевые слова из метатегов страницы и название сайта, когда вы находитесь на его главной странице. Один раз на домен за сеанс, пакетами. Вкладка никогда не передаёт путь страницы или параметры запроса, заголовки внутренних страниц, вашу историю, закладки или импортированные данные. Приватные вкладки ничего не передают. Кроме того, наш сервер игнорирует хосты почтовых сервисов, мессенджеров, банков, облачных документов и страниц входа.</p>
<p><b>Подсказки.</b> Чтобы показывать подсказки, браузер отправляет на наш сервер текст, который вы вводите в адресной строке, как указано в разделе 5. Запрос не сохраняется в базе, но поступает на наш сервер вместе с вашим IP-адресом и может попасть в журналы запросов.</p>
<p><b>Как отключить.</b> Выключите <i>Общие подсказки</i> в настройках (или в мастере первого запуска). В версии 1.18.0 это прекращает передачу сведений о посещениях, но пока не отключает запросы подсказок во время ввода.</p>
<p><b>Правовое основание обработки.</b> Предоставление подсказок, которые можно отключить (наш законный интерес в полезной адресной строке, статья 6(1)(f) GDPR). Вы вправе в любой момент возразить против обработки, отключив функцию или написав нам.</p>
"""),
("ai", "8. Подключение ИИ-агентов", f"""
<p>Подключение ИИ (<code>lb://ai</code>) позволяет выбранному вами ИИ-агенту, например Claude, управлять вкладками браузера. Оно работает полностью на вашем компьютере: каждая сессия принимает соединения только на 127.0.0.1 (недоступно с других компьютеров), требует одноразовый ключ и отклоняет запросы со страниц сайтов. Ключи и настройки сессий хранятся в папке вашего профиля. <b>Через подключение ИИ нам ничего не передаётся.</b></p>
<p>Подключённый агент может читать страницы и вкладки, к которым вы дали ему доступ, и может отправлять это содержимое своему поставщику (например, Anthropic в случае Claude). Это регулируется условиями и политикой конфиденциальности агента и его поставщика, а не нашей политикой. Приватные вкладки, внутренние страницы <code>lb://</code> и страница «Аккаунт и синхронизация» агенту никогда не доступны.</p>
"""),
("third", "9. Tor, прокси и другие третьи лица", f"""
<p><b>Tor.</b> Если вы выбираете Tor в разделе «Скрыть мой IP», ваш трафик проходит через сеть Tor, которую поддерживают добровольцы. Выходной узел (exit relay) может видеть трафик, не зашифрованный HTTPS. Программное обеспечение Tor Project загружается с torproject.org.</p>
<p><b>Пул бесплатных прокси.</b> Это публичные прокси-серверы, которыми управляют неизвестные третьи лица, и браузер помечает их как ненадёжные. Владелец прокси может видеть, к каким сайтам вы подключаетесь, и любой трафик, не зашифрованный HTTPS. Не используйте их для чего-либо конфиденциального.</p>
<p><b>Собственный прокси.</b> Если вы указываете свой прокси, его оператор видит ваш трафик таким же образом.</p>
<p><b>Сайты, поисковые системы и расширения</b>, которыми вы пользуетесь, получают то, что им отправляет любой браузер, и действуют по собственным политикам. Блокировщик и уровни приватности Light Browser сокращают объём сведений, которые они получают, но не могут контролировать, как они распорядятся полученным.</p>
"""),
("recipients", "10. Кто ещё получает данные", f"""
<p>Мы не продаём, не сдаём в аренду и не передаём персональные данные в рекламных целях. Данные от нашего имени или на пути к нам обрабатывают только:</p>
<ul>
<li><b>GitHub, Inc.</b>: хостинг сайта, файлов для загрузки и трекера ошибок;</li>
<li><b>наш хостинг-провайдер</b>: работа сервера {API} для синхронизации и подсказок;</li>
<li><b>наш почтовый провайдер</b>: доставка писем, отправленных на {MAIL}.</li>
</ul>
<p>Cloudflare (DNS), Google (Web Store), авторы списков фильтров, Tor Project и ipify получают запросы напрямую от вашего браузера, когда вы пользуетесь функциями из раздела 5; они не являются нашими обработчиками. Мы раскрываем данные государственным органам только в случаях, предусмотренных законодательством Грузии, а синхронизированные записи в любом случае можем передать только в зашифрованном виде.</p>
"""),
("transfers", "11. Международная передача данных", f"""
<p>GitHub находится в США и обрабатывает запросы к сайту и загрузки там и в других странах с гарантиями, описанными в его заявлении о конфиденциальности.</p>
<p>Сервер {API} для нас обслуживает хостинг-провайдер. Мы укажем здесь провайдера и страну размещения; до этого напишите на {M}, и мы сообщим вам. Если данные передаются за пределы Грузии или ЕС/ЕЭЗ, мы опираемся на гарантии, предусмотренные законодательством Грузии и GDPR, например решение об адекватности или стандартные договорные условия. Синхронизированные записи покидают ваше устройство уже зашифрованными.</p>
"""),
("retention", "12. Сроки хранения", """
<ul>
<li><b>Аккаунт синхронизации и записи:</b> пока вы не попросите удалить аккаунт. Отметки об удалённых записях хранятся вместе с аккаунтом.</li>
<li><b>Токены входа:</b> 60 дней или до выхода из аккаунта.</li>
<li><b>Журналы запросов сервера:</b> только столько, сколько нужно для работы и защиты сервиса.</li>
<li><b>Общая база сайтов:</b> записи о доменах хранятся, пока существует база; персональных данных они не содержат.</li>
<li><b>Письма нам:</b> столько, сколько нужно для рассмотрения вашего обращения и последующей переписки.</li>
<li><b>Журналы сайта на GitHub:</b> в сроки, установленные GitHub.</li>
</ul>
"""),
("security", "13. Безопасность", f"""
<p>Весь трафик к нашему серверу передаётся по HTTPS с TLS 1.2 или 1.3. Пароли аккаунтов хешируются с помощью Argon2id, токены входа хранятся только в виде хешей, синхронизированные записи защищены сквозным шифрованием, а обновления устанавливаются только после совпадения контрольной суммы SHA-256. Эти механизмы и порядок сообщения об уязвимостях описаны на <a href="{href('security/', 'ru')}">странице безопасности</a>.</p>
"""),
("rights", "14. Ваши права", f"""
<p>В соответствии с Законом Грузии «О защите персональных данных» и, если вы находитесь в ЕС или ЕЭЗ, Общим регламентом по защите данных (GDPR) вы имеете право:</p>
<ul>
<li><b>знать</b>, какие данные о вас мы храним, и получить их копию (доступ);</li>
<li>требовать их <b>исправления</b> или дополнения;</li>
<li>требовать их <b>удаления</b>, прекращения или ограничения их обработки;</li>
<li><b>возражать</b> против обработки на основании наших законных интересов, например в общей базе сайтов;</li>
<li>получить предоставленные вами данные в переносимом формате, если это предусмотрено законом;</li>
<li>отозвать согласие, если обработка основана на согласии;</li>
<li><b>подать жалобу</b> в надзорный орган: в Грузии это <a href="{PDPS}" target="_blank" rel="noopener">Служба защиты персональных данных Грузии</a>, в ЕС или ЕЭЗ орган по защите данных вашей страны (<a href="{EDPB}" target="_blank" rel="noopener">список органов ЕС</a>).</li>
</ul>
<p>Чтобы воспользоваться этими правами, напишите на {MR}. По вопросам аккаунта синхронизации пишите, пожалуйста, с адреса электронной почты аккаунта, чтобы мы могли убедиться, что аккаунт принадлежит вам. Мы отвечаем в сроки, установленные законом (по GDPR в течение одного месяца). Мы не принимаем в отношении вас решений автоматизированным способом.</p>
<p>Некоторые ограничения вытекают из самой архитектуры: мы не можем показать вам содержимое синхронизированных записей, потому что не можем их расшифровать, и не можем найти ваш вклад в общую базу сайтов, потому что он с вами не связан.</p>
"""),
("children", "15. Дети", f"""
<p>Light Browser является программой общего назначения и не предназначен специально для детей. Ребёнок младше 16 лет может создать аккаунт синхронизации только с согласия родителя или законного представителя. Если вы считаете, что ребёнок создал аккаунт без такого согласия, напишите на {M}, и мы его удалим.</p>
"""),
("changes", "16. Изменения политики", f"""
<p>Если браузер начнёт отправлять что-то новое или политика изменится существенным образом, мы сначала обновим эту страницу и дату на ней и упомянем изменение в описании версии. Предыдущие редакции предоставляются по запросу.</p>
"""),
("contact", "17. Контакты", f"""
<p>404 Friends, Тбилиси, Грузия · {M} · <a href="https://404friends.ge" target="_blank" rel="noopener">404friends.ge</a></p>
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
    summary = "".join(f"<li>{x}</li>" for x in s["summary"])
    top = f'''<div class="summary-box"><h2>{s["sum_h"]}</h2><ul>{summary}</ul></div>
<p class="lg-note" role="note">{s["note"]}</p>'''
    return dict(title=s["title"], desc=s["desc"], main=layout(s, top, TODO), cls="sub legal")
