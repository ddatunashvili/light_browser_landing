# /legal/terms/ and /ka/legal/terms/: terms of use. The software is free to use and provided as is; these
# terms add rules for our online services (sync, suggestions), AI agents, name and logo.
from core import MAIL, REPO_URL, href, page_head

SLUG = "legal/terms/"
API = "back.lightbrowser.net"
M = f'<a href="mailto:{MAIL}">{MAIL}</a>'

TODO = """<!-- TODO owner: confirm before relying on these terms:
     - WHICH LICENSE applies to Light Browser. The source is private, github.com/ddatunashvili/light_browser has no LICENSE,
       but the installer's AppCopyright says "Copyright (C) 404 Friends. MIT License." Section 2 deliberately only says
       "free to use, provided as is"; replace it with the real license grant (and link the license text) once decided
     - legal name, legal form, registry ID and address of 404 Friends (the contracting party in section 1)
     - whether "Light Browser" or the logo is a registered trademark anywhere (section 9 deliberately claims no registration) -->"""

S = {
"en": dict(
  title="Terms of use — Light Browser",
  desc="The terms for using Light Browser, its website and its sync service: free use provided as is, no warranty, acceptable use of sync and the AI connection, your responsibility for connected agents, trademarks and Georgian law.",
  kicker="Legal", h1="Terms of use",
  lead="Light Browser is free to use. These terms explain what that includes and add a few rules for the online services we run and for the name and logo.",
  updated="Last updated 30 November 2026",
  side="On this page",
  sum_h="The short version",
  summary=["Light Browser is <b>free to download and use</b>, at home and at work.",
           "It comes <b>“as is”</b>, without warranty. Keep your own copies of anything important.",
           "Use the <b>sync service</b> fairly: only your own account, no abuse, no attacks on the service.",
           "<b>You are responsible for the AI agents you connect</b> and for what they do in your browser.",
           "The <b>name and logo</b> are ours. Do not use them for other software or unofficial downloads.",
           "Georgian law applies. Questions: " + M + "."],
  sections=[
("about", "1. About these terms", f"""
<p>These terms are an agreement between you and <b>404 Friends</b>, Tbilisi, Georgia (“we”, “us”), the maker of Light Browser. They apply to the Light Browser software, the website lightbrowser.net, and the online services we run for the browser at {API}: sync accounts and address-bar suggestions.</p>
<p>By installing the browser, using the website or creating a sync account, you accept these terms. How we handle personal data is explained in the <a href="{href('legal/privacy/', 'en')}">privacy policy</a>.</p>
"""),
("license", "2. Using the software", f"""
<p>Light Browser is <b>free</b>. You may download it from lightbrowser.net or our GitHub releases page and install and use it on as many of your devices as you like, for personal or work use, at no charge. There is no paid tier and the browser shows no ads of its own.</p>
<p>The software is provided <b>as is</b> (section 3). Please download it only from <a href="{REPO_URL}/releases" target="_blank" rel="noopener">our GitHub releases</a> or this website, where every file has a published SHA-256 checksum. Components by other authors that the browser uses are under their own licenses, listed in the <a href="{href('legal/notices/', 'en')}">open-source notices</a>; nothing in these terms limits the rights those licenses give you.</p>
"""),
("warranty", "3. No warranty", """
<p>Light Browser is free and provided <b>“as is”</b> and “as available”, without warranty of any kind, express or implied, including warranties of merchantability, fitness for a particular purpose and non-infringement.</p>
<p>The same applies to the website and the online services. We work to keep sync and suggestions available and secure, but we do not promise that they will be uninterrupted, error-free or kept forever. Features such as the ad blocker, the privacy levels, Tor routing and the AI session limits reduce risks; they cannot remove them. Keep your own copies of anything you cannot afford to lose.</p>
"""),
("sync", "4. Sync accounts and fair use", f"""
<p>To use sync you need an account with a working email address you control. You are responsible for keeping your account password and your <b>sync passphrase</b> safe. Your data is encrypted with the passphrase on your device, so if you lose it, <b>we cannot recover your data</b>.</p>
<p>When you use the sync service or the suggestion service, please do not:</p>
<ul>
<li>access, or try to access, an account or data that is not yours;</li>
<li>overload, disrupt, probe or attack the service, or get around its rate limits, except for good-faith security research under our <a href="{href('security/', 'en')}">security policy</a>;</li>
<li>create accounts in bulk or by automated means, or use the service as general file storage for something other than browser data;</li>
<li>store or send anything through the service that is unlawful;</li>
<li>send fake or automated visit reports to manipulate the shared site pool.</li>
</ul>
"""),
("ai", "5. The AI connection and the agents you connect", """
<p>The AI connection lets software you choose, such as an AI agent, control browser tabs on your computer. It runs locally and is off until you start a session.</p>
<p><b>You decide which agents to connect and what they may do, and you are responsible for their actions.</b> In particular:</p>
<ul>
<li>anything an agent does in your browser, such as clicking, typing, submitting forms, buying, posting, sending messages or deleting, is done on your behalf, as if you had done it;</li>
<li>you are responsible for following the terms of the websites an agent uses and the law, including rules on automated access, scraping and data protection;</li>
<li>the agent and its provider have their own terms and privacy policies, which apply to what the agent reads and sends;</li>
<li>keep each session's connection string and key private: anyone who has them can control that session's tabs.</li>
</ul>
<p>Session options such as <i>Allowed sites</i>, <i>Read-only</i> and <i>Ask me first for risky actions</i> help you limit an agent. They are safeguards, not guarantees; check what your agents do.</p>
"""),
("third", "6. Tor, proxies and third-party services", """
<p>Light Browser can route traffic through Tor, a free public proxy pool or a proxy you set. Free public proxies are run by unknown third parties and are not trustworthy; the browser marks them as such. You are responsible for using these routes lawfully.</p>
<p>Websites, search engines, extensions, filter lists and other services you reach with Light Browser belong to others. We do not control them and are not responsible for their content or for how they treat you.</p>
"""),
("ip", "7. Your content", """
<p>Your bookmarks, passwords, settings and everything else you store in the browser remain yours. Synced items reach us only in encrypted form; we claim no rights to them and use them only to sync them back to your devices.</p>
"""),
("feedback", "8. Feedback", f"""
<p>Bug reports, ideas and other feedback are welcome in <a href="{REPO_URL}/issues" target="_blank" rel="noopener">GitHub issues</a> or by email. If you send us a suggestion, we may use it to improve Light Browser without owing you anything for it. Anything you post on GitHub is also subject to GitHub's terms.</p>
"""),
("marks", "9. Name and logo", f"""
<p>“Light Browser”, the Light Browser logo and “404 Friends” identify our products and our studio. Being free to use the browser does <b>not</b> give permission to use the name or logo for anything else.</p>
<ul>
<li>You may use the name and logo to refer to Light Browser, for example in articles, reviews, tutorials and links, as described in the <a href="{href('press/', 'en')}">press kit</a>.</li>
<li>Do not use the name or logo in a way that suggests we made, sponsor or endorse something we did not, and do not offer downloads of Light Browser that are not the official releases under its name.</li>
</ul>
"""),
("termination", "10. Ending the service or your account", f"""
<p>You can stop using Light Browser at any time. To delete your sync account and the data stored with it, write to {M} from the account's email address.</p>
<p>We may suspend or delete a sync account that breaks these terms or puts the service or other users at risk. Where reasonable, we will tell you first by email. We may also change or discontinue the sync or suggestion service; if we discontinue it, we will announce this in advance on this website and in the release notes. The browser itself keeps working without these services, and your local data stays on your device.</p>
"""),
("liability", "11. Limitation of liability", """
<p>To the fullest extent permitted by law, 404 Friends is not liable for any damages arising from the use of, or inability to use, Light Browser, the website or the online services, including lost data, lost profits, or harm caused by websites, third-party services, proxies or AI agents you use.</p>
<p>Nothing in these terms excludes or limits liability that cannot be excluded or limited under applicable law, such as liability for intentional misconduct or gross negligence, or rights you have as a consumer under mandatory law.</p>
"""),
("changes", "12. Changes to these terms", """
<p>We may update these terms when the browser or the services change. We will change the date at the top, and for changes that matter we will say so in the release notes. If you keep using the online services after a change, the new terms apply; if you do not agree, you can stop using them and ask us to delete your account.</p>
"""),
("law", "13. Governing law", """
<p>These terms are governed by the law of Georgia. Disputes go to the competent courts of Georgia. If you use Light Browser as a consumer, you also keep the protection of the mandatory consumer laws of the country where you live. Before going to court, please write to us; most problems can be solved by email.</p>
"""),
("contact", "14. Contact", f"""
<p>404 Friends, Tbilisi, Georgia · {M} · <a href="https://404friends.ge" target="_blank" rel="noopener">404friends.ge</a></p>
"""),
  ],
),
"ka": dict(
  title="გამოყენების პირობები — Light Browser",
  desc="Light Browser-ის, მისი ვებგვერდისა და სინქრონიზაციის სერვისის გამოყენების პირობები: უფასო გამოყენება „როგორც არის“, გარანტიის არარსებობა, სინქრონიზაციისა და AI კავშირის კეთილსინდისიერი გამოყენება, პასუხისმგებლობა დაკავშირებულ აგენტებზე, სასაქონლო ნიშნები და საქართველოს კანონმდებლობა.",
  kicker="სამართლებრივი", h1="გამოყენების პირობები",
  lead="Light Browser-ით სარგებლობა უფასოა. ეს პირობები განმარტავს, რას მოიცავს ეს უფლება, და რამდენიმე წესს ამატებს ჩვენ მიერ გაშვებული ონლაინ სერვისებისა და ჩვენი სახელისა და ლოგოსთვის.",
  updated="ბოლო განახლება: 2026 წლის 30 ნოემბერი",
  side="ამ გვერდზე",
  sum_h="მოკლედ",
  summary=["Light Browser-ის <b>ჩამოტვირთვა და გამოყენება უფასოა</b> — როგორც სახლში, ისე სამსახურში.",
           "ის მოგეწოდებათ <b>„როგორც არის“</b>, გარანტიის გარეშე. მნიშვნელოვანი მონაცემების ასლები საკუთარ თავთან შეინახეთ.",
           "<b>სინქრონიზაციის სერვისი</b> კეთილსინდისიერად გამოიყენეთ: მხოლოდ საკუთარი ანგარიში, ბოროტად გამოყენებისა და სერვისზე თავდასხმის გარეშე.",
           "<b>თქვენ აგებთ პასუხს იმ AI აგენტებზე, რომლებსაც აკავშირებთ</b>, და იმაზე, რასაც ისინი თქვენს ბრაუზერში აკეთებენ.",
           "<b>სახელი და ლოგო</b> ჩვენ გვეკუთვნის. ნუ გამოიყენებთ მათ სხვა პროგრამისთვის ან არაოფიციალური ფაილებისთვის.",
           "მოქმედებს საქართველოს კანონმდებლობა. კითხვებისთვის: " + M + "."],
  sections=[
("about", "1. ამ პირობების შესახებ", f"""
<p>ეს პირობები შეთანხმებაა თქვენსა და <b>404 Friends</b>-ს (თბილისი, საქართველო; შემდგომში — „ჩვენ“) შორის, რომელიც Light Browser-ს ქმნის. პირობები ვრცელდება Light Browser-ის პროგრამაზე, ვებგვერდ lightbrowser.net-ზე და იმ ონლაინ სერვისებზე, რომლებსაც ბრაუზერისთვის {API}-ზე ვმართავთ: სინქრონიზაციის ანგარიშებსა და მისამართების ზოლის შეთავაზებებზე.</p>
<p>ბრაუზერის დაყენებით, ვებგვერდით სარგებლობით ან სინქრონიზაციის ანგარიშის შექმნით თქვენ ამ პირობებს ეთანხმებით. როგორ ვამუშავებთ პერსონალურ მონაცემებს, ახსნილია <a href="{href('legal/privacy/', 'ka')}">კონფიდენციალურობის პოლიტიკაში</a>.</p>
"""),
("license", "2. პროგრამით სარგებლობა", f"""
<p>Light Browser <b>უფასოა</b>. შეგიძლიათ ჩამოტვირთოთ ის lightbrowser.net-იდან ან ჩვენი GitHub-ის ვერსიების გვერდიდან, დააყენოთ და გამოიყენოთ საკუთარ მოწყობილობებზე, რამდენზეც გსურთ, პირადი თუ სამსახურებრივი მიზნით, ყოველგვარი საფასურის გარეშე. ფასიანი ვერსია არ არსებობს და ბრაუზერი საკუთარ რეკლამას არ აჩვენებს.</p>
<p>პროგრამა მოგეწოდებათ <b>„როგორც არის“</b> (იხ. მე-3 ნაწილი). გთხოვთ, ჩამოტვირთოთ ის მხოლოდ <a href="{REPO_URL}/releases" target="_blank" rel="noopener">ჩვენი GitHub-ის ვერსიების გვერდიდან</a> ან ამ ვებგვერდიდან, სადაც ყოველ ფაილს გამოქვეყნებული SHA-256 საკონტროლო ჯამი აქვს. სხვა ავტორების კომპონენტებს, რომლებსაც ბრაუზერი იყენებს, საკუთარი ლიცენზიები აქვს, რომლებიც ჩამოთვლილია <a href="{href('legal/notices/', 'ka')}">ღია კოდის ლიცენზიების გვერდზე</a>; ეს პირობები არ ზღუდავს იმ უფლებებს, რომლებსაც ეს ლიცენზიები გაძლევთ.</p>
"""),
("warranty", "3. გარანტიის არარსებობა", """
<p>Light Browser უფასოა და მოგეწოდებათ <b>„როგორც არის“</b> და „როგორც ხელმისაწვდომია“, ყოველგვარი პირდაპირი თუ ნაგულისხმევი გარანტიის გარეშე, მათ შორის, სავაჭრო ვარგისიანობის, კონკრეტული მიზნისთვის გამოსადეგობისა და სხვისი უფლებების დაურღვევლობის გარანტიის გარეშე.</p>
<p>იგივე ეხება ვებგვერდსა და ონლაინ სერვისებს. ვცდილობთ, სინქრონიზაცია და შეთავაზებები ხელმისაწვდომი და დაცული იყოს, მაგრამ არ გპირდებით, რომ ისინი შეუფერხებლად, შეცდომების გარეშე ან სამუდამოდ იმუშავებს. რეკლამის ბლოკერი, დაცვის დონეები, Tor-ით დაკავშირება და AI სესიების შეზღუდვები რისკს ამცირებს, მაგრამ მთლიანად ვერ გამორიცხავს. ის, რისი დაკარგვაც არ შეგიძლიათ, საკუთარ ასლადაც შეინახეთ.</p>
"""),
("sync", "4. სინქრონიზაციის ანგარიშები და კეთილსინდისიერი გამოყენება", f"""
<p>სინქრონიზაციისთვის გჭირდებათ ანგარიში მოქმედი ელფოსტით, რომელსაც თქვენ მართავთ. ანგარიშის პაროლისა და <b>სინქრონიზაციის ფრაზის</b> დაცვაზე პასუხისმგებელი თქვენ ხართ. მონაცემები ამ ფრაზით თქვენსავე მოწყობილობაზე იშიფრება, ამიტომ თუ ფრაზას დაკარგავთ, <b>მონაცემების აღდგენას ვერ შევძლებთ</b>.</p>
<p>სინქრონიზაციის ან შეთავაზებების სერვისით სარგებლობისას, გთხოვთ:</p>
<ul>
<li>არ შეხვიდეთ და არ სცადოთ შესვლა სხვის ანგარიშში ან სხვის მონაცემებზე;</li>
<li>არ გადატვირთოთ, არ შეაფერხოთ, არ გამოსცადოთ და არ შეუტიოთ სერვისს და არ გვერდი აუაროთ მის შეზღუდვებს — გარდა კეთილსინდისიერი კვლევისა ჩვენი <a href="{href('security/', 'ka')}">უსაფრთხოების პოლიტიკის</a> შესაბამისად;</li>
<li>არ შექმნათ ანგარიშები მასობრივად ან ავტომატურად და არ გამოიყენოთ სერვისი ფაილების საცავად იმისთვის, რაც ბრაუზერის მონაცემი არ არის;</li>
<li>სერვისით არ შეინახოთ და არ გააგზავნოთ კანონსაწინააღმდეგო შინაარსი;</li>
<li>საიტების საერთო ბაზაზე ზემოქმედების მიზნით არ გააგზავნოთ ყალბი ან ავტომატური შეტყობინებები ვიზიტების შესახებ.</li>
</ul>
"""),
("ai", "5. AI კავშირი და თქვენ მიერ დაკავშირებული აგენტები", """
<p>AI კავშირი თქვენ მიერ არჩეულ პროგრამას, მაგალითად AI აგენტს, თქვენს კომპიუტერზე ბრაუზერის ტაბების მართვის საშუალებას აძლევს. ის ლოკალურად მუშაობს და გამორთულია, სანამ სესიას არ დაიწყებთ.</p>
<p><b>თქვენ წყვეტთ, რომელ აგენტს დააკავშირებთ და რის გაკეთების უფლებას მისცემთ, და მის მოქმედებებზე პასუხისმგებელიც თქვენ ხართ.</b> კერძოდ:</p>
<ul>
<li>ყველაფერი, რასაც აგენტი თქვენს ბრაუზერში აკეთებს — დაწკაპება, აკრეფა, ფორმის გაგზავნა, ყიდვა, გამოქვეყნება, შეტყობინების გაგზავნა თუ წაშლა — თქვენი სახელით კეთდება, ისე, თითქოს თავად გააკეთეთ;</li>
<li>თქვენ აგებთ პასუხს იმ საიტების პირობების დაცვაზე, რომლებსაც აგენტი იყენებს, და კანონის დაცვაზე, მათ შორის ავტომატური წვდომის, მონაცემების ავტომატური შეგროვებისა და მონაცემთა დაცვის წესებზე;</li>
<li>აგენტსა და მის მომწოდებელს საკუთარი პირობები და კონფიდენციალურობის პოლიტიკა აქვთ, რომლებიც ვრცელდება იმაზე, რასაც აგენტი კითხულობს და აგზავნის;</li>
<li>თითოეული სესიის კავშირის სტრიქონი და გასაღები საიდუმლოდ შეინახეთ: ვისაც ისინი აქვს, იმ სესიის ტაბების მართვა შეუძლია.</li>
</ul>
<p>სესიის პარამეტრები — <i>ნებადართული საიტები</i>, <i>მხოლოდ წაკითხვა</i> და <i>სარისკო მოქმედებამდე მკითხე</i> — აგენტის შეზღუდვაში გეხმარებათ. ისინი დამცავი საშუალებებია და არა გარანტია; ამოწმეთ, რას აკეთებენ თქვენი აგენტები.</p>
"""),
("third", "6. Tor, პროქსიები და მესამე მხარის სერვისები", """
<p>Light Browser-ს შეუძლია ტრაფიკი Tor-ით, უფასო საჯარო პროქსიების ნაკრებით ან თქვენ მიერ მითითებული პროქსით გაატაროს. უფასო საჯარო პროქსიებს უცნობი მესამე პირები მართავენ და ისინი სანდო არ არის; ბრაუზერი მათ შესაბამისად აღნიშნავს. ამ გზების კანონიერად გამოყენებაზე პასუხისმგებელი თქვენ ხართ.</p>
<p>საიტები, საძიებო სისტემები, გაფართოებები, ფილტრების სიები და სხვა სერვისები, რომლებსაც Light Browser-ით იყენებთ, სხვებს ეკუთვნის. მათ ჩვენ არ ვაკონტროლებთ და არ ვაგებთ პასუხს მათ შინაარსზე ან იმაზე, როგორ მოგექცევიან ისინი.</p>
"""),
("ip", "7. თქვენი შინაარსი", """
<p>თქვენი სანიშნეები, პაროლები, პარამეტრები და ყველაფერი, რასაც ბრაუზერში ინახავთ, თქვენი რჩება. სინქრონიზებული ჩანაწერები ჩვენამდე მხოლოდ დაშიფრული სახით აღწევს; მათზე არანაირ უფლებას არ ვაცხადებთ და მათ მხოლოდ თქვენს მოწყობილობებთან სინქრონიზაციისთვის ვიყენებთ.</p>
"""),
("feedback", "8. გამოხმაურება", f"""
<p>ხარვეზების შესახებ შეტყობინებებს, იდეებსა და სხვა გამოხმაურებას სიამოვნებით მივიღებთ <a href="{REPO_URL}/issues" target="_blank" rel="noopener">GitHub issues-ში</a> ან ელფოსტით. თუ რამეს შემოგვთავაზებთ, შეიძლება ის Light Browser-ის გასაუმჯობესებლად გამოვიყენოთ ისე, რომ ამისთვის რაიმე ვალდებულება არ წარმოგვექმნას. GitHub-ზე გამოქვეყნებულ ყველაფერზე GitHub-ის პირობებიც ვრცელდება.</p>
"""),
("marks", "9. სახელი და ლოგო", f"""
<p>„Light Browser“, Light Browser-ის ლოგო და „404 Friends“ ჩვენს პროდუქტებსა და ჩვენს სტუდიას აღნიშნავს. ბრაუზერის უფასოდ გამოყენების უფლება სახელისა და ლოგოს სხვა მიზნით გამოყენების უფლებას <b>არ</b> იძლევა.</p>
<ul>
<li>სახელი და ლოგო შეგიძლიათ გამოიყენოთ Light Browser-ის მოსახსენიებლად — მაგალითად, სტატიებში, მიმოხილვებში, სახელმძღვანელოებსა და ბმულებში, როგორც ეს <a href="{href('press/', 'ka')}">მედია-ნაკრებშია</a> აღწერილი.</li>
<li>ნუ გამოიყენებთ სახელს ან ლოგოს ისე, რომ ჩანდეს, თითქოს ჩვენ შევქმენით, დავაფინანსეთ ან მოვიწონეთ ის, რაც არ შეგვიქმნია, არ დაგვიფინანსებია და არ მოგვიწონებია; ასევე ნუ შესთავაზებთ ამ სახელით ფაილებს, რომლებიც ოფიციალური ვერსიები არ არის.</li>
</ul>
"""),
("termination", "10. სერვისის ან თქვენი ანგარიშის შეწყვეტა", f"""
<p>Light Browser-ით სარგებლობის შეწყვეტა ნებისმიერ დროს შეგიძლიათ. სინქრონიზაციის ანგარიშისა და მასთან შენახული მონაცემების წასაშლელად მოგვწერეთ {M} ანგარიშის ელფოსტიდან.</p>
<p>შეიძლება შევაჩეროთ ან წავშალოთ სინქრონიზაციის ანგარიში, რომელიც ამ პირობებს არღვევს ან სერვისს თუ სხვა მომხმარებლებს საფრთხეს უქმნის. სადაც ეს გონივრულია, ამის შესახებ წინასწარ ელფოსტით შეგატყობინებთ. შეიძლება შევცვალოთ ან შევწყვიტოთ სინქრონიზაციისა თუ შეთავაზებების სერვისი; შეწყვეტის შემთხვევაში ამას წინასწარ გამოვაცხადებთ ამ ვებგვერდზე და ვერსიის აღწერაში. თავად ბრაუზერი ამ სერვისების გარეშეც იმუშავებს, თქვენი ლოკალური მონაცემები კი თქვენს მოწყობილობაზე დარჩება.</p>
"""),
("liability", "11. პასუხისმგებლობის შეზღუდვა", """
<p>კანონით დაშვებული მაქსიმალური ფარგლებით, 404 Friends არ აგებს პასუხს ზიანზე, რომელიც Light Browser-ის, ვებგვერდის ან ონლაინ სერვისების გამოყენებით ან მათი გამოყენების შეუძლებლობით არის გამოწვეული, მათ შორის მონაცემების ან შემოსავლის დაკარგვაზე, ან იმ ზიანზე, რომელიც თქვენ მიერ გამოყენებულმა საიტებმა, მესამე მხარის სერვისებმა, პროქსიებმა ან AI აგენტებმა მოგაყენათ.</p>
<p>ეს პირობები არ გამორიცხავს და არ ზღუდავს პასუხისმგებლობას, რომლის გამორიცხვა ან შეზღუდვა მოქმედი კანონით დაუშვებელია — მაგალითად, განზრახ ან უხეში გაუფრთხილებლობით მიყენებულ ზიანზე — და არც იმ უფლებებს, რომლებიც მომხმარებლად გაქვთ სავალდებულო კანონმდებლობით.</p>
"""),
("changes", "12. ცვლილებები ამ პირობებში", """
<p>პირობები შეიძლება განვაახლოთ, როცა ბრაუზერი ან სერვისები იცვლება. ზემოთ მითითებულ თარიღს შევცვლით, არსებით ცვლილებებს კი ვერსიის აღწერაშიც მივუთითებთ. თუ ცვლილების შემდეგ ონლაინ სერვისებით სარგებლობას განაგრძობთ, ახალი პირობები მოქმედებს; თუ არ ეთანხმებით, შეგიძლიათ შეწყვიტოთ სარგებლობა და ანგარიშის წაშლა მოითხოვოთ.</p>
"""),
("law", "13. მოქმედი კანონმდებლობა", """
<p>ამ პირობებზე საქართველოს კანონმდებლობა ვრცელდება. დავებს საქართველოს უფლებამოსილი სასამართლოები განიხილავენ. თუ Light Browser-ს მომხმარებლად (არა სამეწარმეო მიზნით) იყენებთ, თქვენი საცხოვრებელი ქვეყნის სავალდებულო სამომხმარებლო კანონმდებლობის დაცვაც გრჩებათ. სასამართლოსთვის მიმართვამდე, გთხოვთ, მოგვწეროთ — პრობლემების უმეტესობა ელფოსტითაც წყდება.</p>
"""),
("contact", "14. კონტაქტი", f"""
<p>404 Friends, თბილისი, საქართველო · {M} · <a href="https://404friends.ge" target="_blank" rel="noopener">404friends.ge</a></p>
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
    top = f'<div class="summary-box"><h2>{s["sum_h"]}</h2><ul>{summary}</ul></div>'
    return dict(title=s["title"], desc=s["desc"], main=layout(s, top, TODO), cls="sub legal")
