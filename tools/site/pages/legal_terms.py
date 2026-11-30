# /legal/terms/, /ka/legal/terms/ and /ru/legal/terms/: terms of use. The software is free to use and provided as is; these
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
  title="Terms of use | Light Browser",
  desc="Terms for Light Browser, its website and sync: free use as is, no warranty, fair use of sync and the AI connection, the name and logo, and Georgian law.",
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
<p>Session options such as <i>Allowed sites</i>, <i>Read-only</i> and <i>Ask me first for risky actions</i> help you limit an agent. They are safeguards and do not guarantee how an agent behaves; check what your agents do.</p>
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
  title="გამოყენების პირობები | Light Browser",
  desc="Light Browser-ის, საიტისა და სინქრონიზაციის პირობები: უფასოდ, „როგორც არის“, გარანტიის გარეშე, AI კავშირის წესები, სახელი, ლოგო და საქართველოს კანონი.",
  kicker="სამართლებრივი", h1="გამოყენების პირობები",
  lead="Light Browser-ით სარგებლობა უფასოა. ეს პირობები განმარტავს, რას მოიცავს ეს უფლება, და რამდენიმე წესს ამატებს ჩვენ მიერ გაშვებული ონლაინ სერვისებისა და ჩვენი სახელისა და ლოგოსთვის.",
  updated="ბოლო განახლება: 2026 წლის 30 ნოემბერი",
  side="ამ გვერდზე",
  sum_h="მოკლედ",
  summary=["Light Browser-ის <b>ჩამოტვირთვა და გამოყენება უფასოა</b>, როგორც სახლში, ისე სამსახურში.",
           "ის მოგეწოდებათ <b>„როგორც არის“</b>, გარანტიის გარეშე. მნიშვნელოვანი მონაცემების ასლები საკუთარ თავთან შეინახეთ.",
           "<b>სინქრონიზაციის სერვისი</b> კეთილსინდისიერად გამოიყენეთ: მხოლოდ საკუთარი ანგარიში, ბოროტად გამოყენებისა და სერვისზე თავდასხმის გარეშე.",
           "<b>თქვენ აგებთ პასუხს იმ AI აგენტებზე, რომლებსაც აკავშირებთ</b>, და იმაზე, რასაც ისინი თქვენს ბრაუზერში აკეთებენ.",
           "<b>სახელი და ლოგო</b> ჩვენ გვეკუთვნის. ნუ გამოიყენებთ მათ სხვა პროგრამისთვის ან არაოფიციალური ფაილებისთვის.",
           "მოქმედებს საქართველოს კანონმდებლობა. კითხვებისთვის: " + M + "."],
  sections=[
("about", "1. ამ პირობების შესახებ", f"""
<p>ეს პირობები შეთანხმებაა თქვენსა და <b>404 Friends</b>-ს (თბილისი, საქართველო; შემდგომში „ჩვენ“) შორის, რომელიც Light Browser-ს ქმნის. პირობები ვრცელდება Light Browser-ის პროგრამაზე, ვებგვერდ lightbrowser.net-ზე და იმ ონლაინ სერვისებზე, რომლებსაც ბრაუზერისთვის {API}-ზე ვმართავთ: სინქრონიზაციის ანგარიშებსა და მისამართების ზოლის შეთავაზებებზე.</p>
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
<li>არ გადატვირთოთ, არ შეაფერხოთ, არ გამოსცადოთ და არ შეუტიოთ სერვისს და არ გვერდი აუაროთ მის შეზღუდვებს, გარდა კეთილსინდისიერი კვლევისა ჩვენი <a href="{href('security/', 'ka')}">უსაფრთხოების პოლიტიკის</a> შესაბამისად;</li>
<li>არ შექმნათ ანგარიშები მასობრივად ან ავტომატურად და არ გამოიყენოთ სერვისი ფაილების საცავად იმისთვის, რაც ბრაუზერის მონაცემი არ არის;</li>
<li>სერვისით არ შეინახოთ და არ გააგზავნოთ კანონსაწინააღმდეგო შინაარსი;</li>
<li>საიტების საერთო ბაზაზე ზემოქმედების მიზნით არ გააგზავნოთ ყალბი ან ავტომატური შეტყობინებები ვიზიტების შესახებ.</li>
</ul>
"""),
("ai", "5. AI კავშირი და თქვენ მიერ დაკავშირებული აგენტები", """
<p>AI კავშირი თქვენ მიერ არჩეულ პროგრამას, მაგალითად AI აგენტს, თქვენს კომპიუტერზე ბრაუზერის ტაბების მართვის საშუალებას აძლევს. ის ლოკალურად მუშაობს და გამორთულია, სანამ სესიას არ დაიწყებთ.</p>
<p><b>თქვენ წყვეტთ, რომელ აგენტს დააკავშირებთ და რის გაკეთების უფლებას მისცემთ, და მის მოქმედებებზე პასუხისმგებელიც თქვენ ხართ.</b> კერძოდ:</p>
<ul>
<li>ყველაფერი, რასაც აგენტი თქვენს ბრაუზერში აკეთებს (დაწკაპება, აკრეფა, ფორმის გაგზავნა, ყიდვა, გამოქვეყნება, შეტყობინების გაგზავნა თუ წაშლა), თქვენი სახელით კეთდება, ისე, თითქოს თავად გააკეთეთ;</li>
<li>თქვენ აგებთ პასუხს იმ საიტების პირობების დაცვაზე, რომლებსაც აგენტი იყენებს, და კანონის დაცვაზე, მათ შორის ავტომატური წვდომის, მონაცემების ავტომატური შეგროვებისა და მონაცემთა დაცვის წესებზე;</li>
<li>აგენტსა და მის მომწოდებელს საკუთარი პირობები და კონფიდენციალურობის პოლიტიკა აქვთ, რომლებიც ვრცელდება იმაზე, რასაც აგენტი კითხულობს და აგზავნის;</li>
<li>თითოეული სესიის კავშირის სტრიქონი და გასაღები საიდუმლოდ შეინახეთ: ვისაც ისინი აქვს, იმ სესიის ტაბების მართვა შეუძლია.</li>
</ul>
<p>სესიის პარამეტრები (<i>ნებადართული საიტები</i>, <i>მხოლოდ წაკითხვა</i> და <i>სარისკო მოქმედებამდე მკითხე</i>) აგენტის შეზღუდვაში გეხმარებათ. ისინი დამცავი საშუალებებია და აგენტის ქცევას არ გარანტირებს; ამოწმეთ, რას აკეთებენ თქვენი აგენტები.</p>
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
<li>სახელი და ლოგო შეგიძლიათ გამოიყენოთ Light Browser-ის მოსახსენიებლად, მაგალითად, სტატიებში, მიმოხილვებში, სახელმძღვანელოებსა და ბმულებში, როგორც ეს <a href="{href('press/', 'ka')}">მედია-ნაკრებშია</a> აღწერილი.</li>
<li>ნუ გამოიყენებთ სახელს ან ლოგოს ისე, რომ ჩანდეს, თითქოს ჩვენ შევქმენით, დავაფინანსეთ ან მოვიწონეთ ის, რაც არ შეგვიქმნია, არ დაგვიფინანსებია და არ მოგვიწონებია; ასევე ნუ შესთავაზებთ ამ სახელით ფაილებს, რომლებიც ოფიციალური ვერსიები არ არის.</li>
</ul>
"""),
("termination", "10. სერვისის ან თქვენი ანგარიშის შეწყვეტა", f"""
<p>Light Browser-ით სარგებლობის შეწყვეტა ნებისმიერ დროს შეგიძლიათ. სინქრონიზაციის ანგარიშისა და მასთან შენახული მონაცემების წასაშლელად მოგვწერეთ {M} ანგარიშის ელფოსტიდან.</p>
<p>შეიძლება შევაჩეროთ ან წავშალოთ სინქრონიზაციის ანგარიში, რომელიც ამ პირობებს არღვევს ან სერვისს თუ სხვა მომხმარებლებს საფრთხეს უქმნის. სადაც ეს გონივრულია, ამის შესახებ წინასწარ ელფოსტით შეგატყობინებთ. შეიძლება შევცვალოთ ან შევწყვიტოთ სინქრონიზაციისა თუ შეთავაზებების სერვისი; შეწყვეტის შემთხვევაში ამას წინასწარ გამოვაცხადებთ ამ ვებგვერდზე და ვერსიის აღწერაში. თავად ბრაუზერი ამ სერვისების გარეშეც იმუშავებს, თქვენი ლოკალური მონაცემები კი თქვენს მოწყობილობაზე დარჩება.</p>
"""),
("liability", "11. პასუხისმგებლობის შეზღუდვა", """
<p>კანონით დაშვებული მაქსიმალური ფარგლებით, 404 Friends არ აგებს პასუხს ზიანზე, რომელიც Light Browser-ის, ვებგვერდის ან ონლაინ სერვისების გამოყენებით ან მათი გამოყენების შეუძლებლობით არის გამოწვეული, მათ შორის მონაცემების ან შემოსავლის დაკარგვაზე, ან იმ ზიანზე, რომელიც თქვენ მიერ გამოყენებულმა საიტებმა, მესამე მხარის სერვისებმა, პროქსიებმა ან AI აგენტებმა მოგაყენათ.</p>
<p>ეს პირობები არ გამორიცხავს და არ ზღუდავს პასუხისმგებლობას, რომლის გამორიცხვა ან შეზღუდვა მოქმედი კანონით დაუშვებელია (მაგალითად, განზრახ ან უხეში გაუფრთხილებლობით მიყენებულ ზიანზე), და არც იმ უფლებებს, რომლებიც მომხმარებლად გაქვთ სავალდებულო კანონმდებლობით.</p>
"""),
("changes", "12. ცვლილებები ამ პირობებში", """
<p>პირობები შეიძლება განვაახლოთ, როცა ბრაუზერი ან სერვისები იცვლება. ზემოთ მითითებულ თარიღს შევცვლით, არსებით ცვლილებებს კი ვერსიის აღწერაშიც მივუთითებთ. თუ ცვლილების შემდეგ ონლაინ სერვისებით სარგებლობას განაგრძობთ, ახალი პირობები მოქმედებს; თუ არ ეთანხმებით, შეგიძლიათ შეწყვიტოთ სარგებლობა და ანგარიშის წაშლა მოითხოვოთ.</p>
"""),
("law", "13. მოქმედი კანონმდებლობა", """
<p>ამ პირობებზე საქართველოს კანონმდებლობა ვრცელდება. დავებს საქართველოს უფლებამოსილი სასამართლოები განიხილავენ. თუ Light Browser-ს მომხმარებლად (არა სამეწარმეო მიზნით) იყენებთ, თქვენი საცხოვრებელი ქვეყნის სავალდებულო სამომხმარებლო კანონმდებლობის დაცვაც გრჩებათ. სასამართლოსთვის მიმართვამდე, გთხოვთ, მოგვწეროთ: პრობლემების უმეტესობა ელფოსტითაც წყდება.</p>
"""),
("contact", "14. კონტაქტი", f"""
<p>404 Friends, თბილისი, საქართველო · {M} · <a href="https://404friends.ge" target="_blank" rel="noopener">404friends.ge</a></p>
"""),
  ],
),
"ru": dict(
  title="Условия использования | Light Browser",
  desc="Условия Light Browser, сайта и синхронизации: бесплатно и «как есть», без гарантий, правила для ИИ-агентов, название, логотип и право Грузии.",
  kicker="Правовая информация", h1="Условия использования",
  lead="Light Browser можно использовать бесплатно. Эти условия объясняют, что входит в это право, и добавляют несколько правил для наших онлайн-сервисов, а также для названия и логотипа.",
  updated="Последнее обновление: 30 ноября 2026 года",
  side="На этой странице",
  sum_h="Коротко",
  summary=["Light Browser можно <b>скачивать и использовать бесплатно</b>, дома и на работе.",
           "Он предоставляется <b>«как есть»</b>, без гарантий. Храните собственные копии всего важного.",
           "Пользуйтесь <b>сервисом синхронизации</b> добросовестно: только своим аккаунтом, без злоупотреблений и атак на сервис.",
           "<b>Вы отвечаете за подключаемых ИИ-агентов</b> и за то, что они делают в вашем браузере.",
           "<b>Название и логотип</b> принадлежат нам. Не используйте их для других программ или неофициальных загрузок.",
           "Применяется право Грузии. Вопросы: " + M + "."],
  sections=[
("about", "1. Об этих условиях", f"""
<p>Настоящие условия являются соглашением между вами и <b>404 Friends</b>, Тбилиси, Грузия («мы»), разработчиком Light Browser. Они распространяются на программу Light Browser, сайт lightbrowser.net и онлайн-сервисы, которые мы поддерживаем для браузера по адресу {API}: аккаунты синхронизации и подсказки в адресной строке.</p>
<p>Устанавливая браузер, пользуясь сайтом или создавая аккаунт синхронизации, вы принимаете эти условия. Порядок обработки персональных данных описан в <a href="{href('legal/privacy/', 'ru')}">политике конфиденциальности</a>.</p>
"""),
("license", "2. Использование программы", f"""
<p>Light Browser <b>бесплатен</b>. Вы можете скачать его с lightbrowser.net или со страницы наших версий на GitHub, установить и использовать на любом количестве своих устройств, в личных или рабочих целях, без какой-либо платы. Платной версии нет, и браузер не показывает собственную рекламу.</p>
<p>Программа предоставляется <b>«как есть»</b> (раздел 3). Пожалуйста, скачивайте её только со <a href="{REPO_URL}/releases" target="_blank" rel="noopener">страницы наших версий на GitHub</a> или с этого сайта, где для каждого файла опубликована контрольная сумма SHA-256. Компоненты других авторов, которые использует браузер, распространяются по собственным лицензиям, перечисленным на странице <a href="{href('legal/notices/', 'ru')}">лицензий открытого ПО</a>; ничто в этих условиях не ограничивает прав, которые дают вам эти лицензии.</p>
"""),
("warranty", "3. Отказ от гарантий", """
<p>Light Browser бесплатен и предоставляется <b>«как есть»</b> и «по мере доступности», без каких-либо явных или подразумеваемых гарантий, включая гарантии товарной пригодности, пригодности для определённой цели и ненарушения прав третьих лиц.</p>
<p>То же относится к сайту и онлайн-сервисам. Мы стараемся поддерживать доступность и безопасность синхронизации и подсказок, но не обещаем, что они будут работать бесперебойно, без ошибок или бессрочно. Блокировщик рекламы, уровни приватности, подключение через Tor и ограничения ИИ-сессий снижают риски, но не устраняют их полностью. Храните собственные копии всего, что вы не можете позволить себе потерять.</p>
"""),
("sync", "4. Аккаунты синхронизации и добросовестное использование", f"""
<p>Для синхронизации нужен аккаунт с действующим адресом электронной почты, которым вы управляете. Вы отвечаете за сохранность пароля аккаунта и <b>парольной фразы синхронизации</b>. Данные шифруются этой фразой на вашем устройстве, поэтому, если вы её потеряете, <b>мы не сможем восстановить ваши данные</b>.</p>
<p>Пользуясь сервисом синхронизации или сервисом подсказок, не допускается:</p>
<ul>
<li>получать или пытаться получить доступ к чужому аккаунту или чужим данным;</li>
<li>перегружать, нарушать работу, зондировать или атаковать сервис либо обходить его ограничения частоты запросов, за исключением добросовестного исследования безопасности в соответствии с нашей <a href="{href('security/', 'ru')}">политикой безопасности</a>;</li>
<li>создавать аккаунты массово или автоматизированным способом либо использовать сервис как файловое хранилище для чего-либо, кроме данных браузера;</li>
<li>хранить или передавать через сервис что-либо противозаконное;</li>
<li>отправлять поддельные или автоматические сведения о посещениях, чтобы влиять на общую базу сайтов.</li>
</ul>
"""),
("ai", "5. Подключение ИИ и подключаемые вами агенты", """
<p>Подключение ИИ позволяет выбранной вами программе, например ИИ-агенту, управлять вкладками браузера на вашем компьютере. Оно работает локально и выключено, пока вы не начнёте сессию.</p>
<p><b>Вы решаете, каких агентов подключать и что им разрешено делать, и вы отвечаете за их действия.</b> В частности:</p>
<ul>
<li>всё, что агент делает в вашем браузере (нажатия, ввод текста, отправка форм, покупки, публикации, отправка сообщений, удаление), совершается от вашего имени, как если бы это сделали вы;</li>
<li>вы отвечаете за соблюдение условий сайтов, которыми пользуется агент, и закона, включая правила об автоматизированном доступе, сборе данных (скрейпинге) и защите данных;</li>
<li>у агента и его поставщика есть собственные условия и политики конфиденциальности, которые распространяются на то, что агент читает и отправляет;</li>
<li>храните строку подключения и ключ каждой сессии в тайне: любой, у кого они есть, может управлять вкладками этой сессии.</li>
</ul>
<p>Параметры сессии, такие как <i>Разрешённые сайты</i>, <i>Только чтение</i> и <i>Спрашивать перед рискованными действиями</i>, помогают ограничить агента. Это средства защиты, и они не гарантируют поведения агента; проверяйте, что делают ваши агенты.</p>
"""),
("third", "6. Tor, прокси и сторонние сервисы", """
<p>Light Browser может направлять трафик через Tor, пул бесплатных публичных прокси или указанный вами прокси. Бесплатными публичными прокси управляют неизвестные третьи лица, и доверять им нельзя; браузер помечает их соответствующим образом. Вы отвечаете за законное использование этих способов подключения.</p>
<p>Сайты, поисковые системы, расширения, списки фильтров и другие сервисы, к которым вы обращаетесь через Light Browser, принадлежат другим лицам. Мы их не контролируем и не отвечаем за их содержание или за то, как они с вами обращаются.</p>
"""),
("ip", "7. Ваш контент", """
<p>Ваши закладки, пароли, настройки и всё остальное, что вы храните в браузере, остаются вашими. Синхронизированные записи поступают к нам только в зашифрованном виде; мы не претендуем на какие-либо права на них и используем их только для синхронизации с вашими устройствами.</p>
"""),
("feedback", "8. Отзывы", f"""
<p>Сообщения об ошибках, идеи и другие отзывы можно оставлять в <a href="{REPO_URL}/issues" target="_blank" rel="noopener">GitHub issues</a> или присылать по электронной почте. Если вы предложите нам идею, мы можем использовать её для улучшения Light Browser, не принимая на себя никаких обязательств перед вами. На всё, что вы публикуете на GitHub, также распространяются условия GitHub.</p>
"""),
("marks", "9. Название и логотип", f"""
<p>«Light Browser», логотип Light Browser и «404 Friends» обозначают наши продукты и нашу студию. Право бесплатно пользоваться браузером <b>не</b> даёт права использовать название или логотип для чего-либо другого.</p>
<ul>
<li>Вы можете использовать название и логотип, чтобы упоминать Light Browser, например в статьях, обзорах, руководствах и ссылках, как описано в <a href="{href('press/', 'ru')}">пресс-ките</a>.</li>
<li>Не используйте название или логотип так, будто мы создали, спонсируем или одобряем то, к чему не имеем отношения, и не распространяйте под этим названием файлы, которые не являются официальными версиями Light Browser.</li>
</ul>
"""),
("termination", "10. Прекращение сервиса или аккаунта", f"""
<p>Вы можете прекратить пользоваться Light Browser в любой момент. Чтобы удалить аккаунт синхронизации и сохранённые в нём данные, напишите на {M} с адреса электронной почты аккаунта.</p>
<p>Мы можем приостановить или удалить аккаунт синхронизации, который нарушает эти условия или создаёт угрозу для сервиса или других пользователей. Когда это разумно, мы предварительно сообщим вам об этом по электронной почте. Мы также можем изменить или прекратить работу сервиса синхронизации или подсказок; о прекращении мы заранее объявим на этом сайте и в описании версии. Сам браузер продолжит работать без этих сервисов, а ваши локальные данные останутся на вашем устройстве.</p>
"""),
("liability", "11. Ограничение ответственности", """
<p>В максимальной степени, допустимой законом, 404 Friends не несёт ответственности за любой ущерб, возникший в связи с использованием или невозможностью использования Light Browser, сайта или онлайн-сервисов, включая потерю данных, упущенную выгоду или вред, причинённый сайтами, сторонними сервисами, прокси или ИИ-агентами, которыми вы пользуетесь.</p>
<p>Ничто в этих условиях не исключает и не ограничивает ответственность, которую нельзя исключить или ограничить по применимому праву, например ответственность за умышленные действия или грубую неосторожность, а также права, которые принадлежат вам как потребителю в силу императивных норм.</p>
"""),
("changes", "12. Изменения условий", """
<p>Мы можем обновлять эти условия при изменении браузера или сервисов. Мы изменим дату вверху страницы, а о существенных изменениях сообщим в описании версии. Если после изменения вы продолжаете пользоваться онлайн-сервисами, действуют новые условия; если вы с ними не согласны, вы можете прекратить пользоваться сервисами и попросить удалить ваш аккаунт.</p>
"""),
("law", "13. Применимое право", """
<p>Настоящие условия регулируются правом Грузии. Споры рассматриваются компетентными судами Грузии. Если вы пользуетесь Light Browser как потребитель, за вами также сохраняется защита императивных норм о защите прав потребителей страны вашего проживания. Прежде чем обращаться в суд, пожалуйста, напишите нам: большинство проблем можно решить по электронной почте.</p>
"""),
("contact", "14. Контакты", f"""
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
    top = f'<div class="summary-box"><h2>{s["sum_h"]}</h2><ul>{summary}</ul></div>'
    return dict(title=s["title"], desc=s["desc"], main=layout(s, top, TODO), cls="sub legal")
