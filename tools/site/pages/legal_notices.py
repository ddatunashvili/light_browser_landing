# /legal/notices/, /ka/legal/notices/ and /ru/legal/notices/: third-party components in Light Browser 1.18.0 and
# their licenses. Taken from the browser repo: third_party/ (WebView2 SDK nuspec, json.hpp,
# sqlite3.h, adblock/ffi/Cargo.lock + each crate's Cargo.toml), CMakeLists.txt, linux/CMakeLists.txt,
# installer/, src/tor.cpp, src/extensions.cpp, src/privacy_ui.cpp (filter list URLs).
# Filter list licences checked from each list's header on 30 Nov 2026.
from core import esc, page_head

SLUG = "legal/notices/"

TODO = """<!-- TODO owner: keep this list in step with third_party/ and adblock/ffi/Cargo.lock on each release.
     Not listed because not confirmed from the repo: the exact Inno Setup version used by CI, and the
     components inside the Tor Expert Bundle other than Tor itself (it ships its own license files). -->"""

MS_BSD = """Copyright (C) Microsoft Corporation. All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

   * Redistributions of source code must retain the above copyright
notice, this list of conditions and the following disclaimer.
   * Redistributions in binary form must reproduce the above
copyright notice, this list of conditions and the following disclaimer
in the documentation and/or other materials provided with the
distribution.
   * The name of Microsoft Corporation, or the names of its contributors
may not be used to endorse or promote products derived from this
software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
"AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT
OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE,
DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY
THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
(INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE."""

JSON_MIT = """MIT License

Copyright (c) 2013-2023 Niels Lohmann

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE."""

# Rust crates compiled into the ad-block library (third_party/adblock/ffi/Cargo.lock), grouped
# by the license field of each crate's Cargo.toml.
CRATES = [
 ("MPL-2.0", ["adblock 0.13.5"]),
 ("MIT OR Apache-2.0", ["addr 0.15.6", "arrayvec 0.7.8", "base64 0.22.1", "bitflags 2.13.2", "displaydoc 0.2.7", "either 1.19.0", "idna 1.1.0", "idna_adapter 1.2.2",
   "itertools 0.14.0", "itoa 1.0.19", "percent-encoding 2.3.2", "proc-macro2 1.0.107", "psl 2.1.253", "psl-types 2.0.11", "quote 1.0.47", "regex 1.13.1",
   "regex-automata 0.4.18", "regex-syntax 0.8.11", "rustc-hash 2.1.3", "rustc_version 0.4.1", "semver 1.0.28", "serde 1.0.229", "serde_core 1.0.229",
   "serde_derive 1.0.229", "serde_json 1.0.154", "smallvec 1.16.5", "stable_deref_trait 1.2.1", "syn 2.0.119", "syn 3.0.10", "thiserror 1.0.69",
   "thiserror-impl 1.0.69", "utf8_iter 1.1.0", "utf_types 1.0.0"]),
 ("(MIT OR Apache-2.0) AND Unicode-3.0", ["unicode-ident 1.0.27"]),
 ("Unlicense OR MIT", ["aho-corasick 1.1.5", "memchr 2.8.3"]),
 ("MIT", ["seahash 4.1.0", "synstructure 0.14.0", "zmij 1.0.23"]),
 ("Apache-2.0", ["flatbuffers 25.12.19"]),
 ("Unicode-3.0", ["icu_collections 2.4.0", "icu_locale_core 2.4.0", "icu_normalizer 2.4.0", "icu_normalizer_data 2.4.0", "icu_properties 2.4.0",
   "icu_properties_data 2.4.0", "icu_provider 2.4.0", "litemap 0.8.3", "potential_utf 0.1.6", "tinystr 0.8.5", "writeable 0.6.4", "yoke 0.8.4",
   "yoke-derive 0.8.4", "zerofrom 0.1.8", "zerofrom-derive 0.1.8", "zerotrie 0.2.5", "zerovec 0.11.9", "zerovec-derive 0.11.7"]),
]

def L(url, text): return f'<a href="{url}" target="_blank" rel="noopener">{text}</a>'
MPL = L("https://www.mozilla.org/MPL/2.0/", "MPL-2.0")
MITL = L("https://opensource.org/license/mit", "MIT")
APA = L("https://www.apache.org/licenses/LICENSE-2.0", "Apache-2.0")
LGPL = L("https://www.gnu.org/licenses/old-licenses/lgpl-2.1.html", "LGPL-2.1-or-later")
GPL3 = L("https://www.gnu.org/licenses/gpl-3.0.html", "GPL-3.0")
OFL = L("https://openfontlicense.org/", "SIL Open Font License 1.1")
CCBY = L("https://creativecommons.org/licenses/by/3.0/", "CC BY 3.0")
CCBYSA = L("https://creativecommons.org/licenses/by-sa/3.0/", "CC BY-SA 3.0")
EL = "https://easylist.to/pages/licence.html"

# (component, version, what it does in Light Browser, license html, where); texts per language below
T = {
"en": dict(
  title="Open-source notices | Light Browser",
  desc="Third-party components in Light Browser and their licenses: WebView2 SDK, nlohmann/json, adblock-rust, SQLite, EasyList, Tor, GTK, WebKitGTK and Geist.",
  kicker="Legal", h1="Open-source notices",
  lead="Light Browser is built with software and data from other people. Here is each component, what it does in the browser, and the license it is used under. Thank you to everyone who makes them.",
  updated="Last updated 30 November 2026 · Light Browser 1.18.0",
  side="On this page",
  cols=("Component", "Used for", "License"),
  texts_h="License texts", text_ms="Microsoft WebView2 SDK license", text_json="nlohmann/json license",
  crates_note="Each crate is used unmodified from crates.io. Where a crate offers a choice of licenses, we use it under any of them.",
  mpl_note=f"adblock-rust is used unmodified. Its source code, covered by {MPL}, is available at {L('https://github.com/brave/adblock-rust', 'github.com/brave/adblock-rust')} (version 0.13.5).",
  groups=[
("windows", "In the Windows browser", None, [
  ("Microsoft Edge WebView2 SDK", "1.0.4191.47", "Connects the browser window to the WebView2 engine (statically linked loader).", "Microsoft BSD-style license (text below)"),
  ("nlohmann/json", "3.11.3", "Reads and writes settings, sync data and messages. Also in the Linux build.", f"{MITL} (text below)"),
  ("adblock-rust (Brave)", "0.13.5", "Ad and tracker blocking rules in the full EasyList syntax.", MPL),
  ("Rust crates used by adblock-rust", "see below", "Parsing, regular expressions, domain and Unicode handling.", "MIT, Apache-2.0, Unlicense, Unicode-3.0 (listed below)"),
]),
("helper", "In the import helper and the installer", None, [
  ("SQLite", "3.50.4", "Reads other browsers' bookmark, history and login databases in the separate import helper (lbimport.exe).", L("https://www.sqlite.org/copyright.html", "Public domain")),
  ("Inno Setup", "", "Builds the Windows installer.", L("https://jrsoftware.org/files/is/license.txt", "Inno Setup License")),
  ("WebView2 Runtime bootstrapper", "", "Included in the installer; installs Microsoft's WebView2 Runtime on PCs that do not have it.", "Microsoft software, redistributed under the WebView2 license"),
]),
("linux", "Used by the Linux build", "These libraries come from your Linux distribution and are not shipped with Light Browser.", [
  ("GTK 4 and libadwaita", "", "Window, tabs and controls.", LGPL),
  ("WebKitGTK", "6.0", "The web engine.", f"{LGPL} and BSD-2-Clause"),
  ("libcurl", "", "Sync and update requests.", L("https://curl.se/docs/copyright.html", "curl license")),
  ("OpenSSL libcrypto", "", "Encryption for sync.", APA),
  ("libsecret", "", "Keeps the vault key in the system keyring.", LGPL),
]),
("ondemand", "Downloaded only when you use a feature", None, [
  ("Tor Expert Bundle (The Tor Project)", "current release", "Routing through Tor in “Hide my IP”. Downloaded from torproject.org the first time; the bundle carries its own license files.", L("https://gitlab.torproject.org/tpo/core/tor/-/blob/main/LICENSE", "Tor: BSD-3-Clause")),
  ("AdGuard Browser Extension", "5.5.2.3", "Optional extra blocking, off by default. Downloaded from AdGuard's GitHub releases when you turn it on.", GPL3),
]),
("lists", "Filter lists (data)", "Downloaded and updated by the browser every 6 hours. They are data files rather than program code and remain under their authors' licenses.", [
  ("EasyList", "", "Ad blocking and element hiding.", f'{L(EL, "Dual: GPL-3.0 or CC BY-SA 3.0")}'),
  ("EasyPrivacy", "", "Tracker blocking.", f'{L(EL, "Dual: GPL-3.0 or CC BY-SA 3.0")}'),
  ("Fanboy's Social Blocking List", "", "Social widgets and trackers.", f'{L(EL, "Dual: GPL-3.0 or CC BY-SA 3.0")}'),
  ("Peter Lowe's ad server list", "", "Ad and tracking hosts.", L("https://pgl.yoyo.org/adservers/", "Terms on pgl.yoyo.org")),
  ("StevenBlack hosts", "", "Ad and malware hosts.", MITL),
  ("AdAway hosts", "", "Ad hosts.", CCBY),
  ("NoCoin list", "", "Crypto-mining scripts.", MITL),
  ("Light Browser curated list", "", "Our own core list, served from lightbrowser.net/filters/adblock.txt.", "404 Friends"),
]),
("website", "On this website", None, [
  ("Geist and Geist Mono (Vercel)", "", "The typefaces of lightbrowser.net, served from this site.", OFL),
]),
  ],
  sys_note="The browser's toolbar icons use Segoe Fluent Icons or Segoe MDL2 Assets, fonts that are part of Windows; they are not distributed with Light Browser. Microsoft Edge WebView2 Runtime and WebKitGTK are separate products under their own terms; Microsoft's own third-party notices for WebView2 are at " + L("https://3rdpartysource.microsoft.com", "3rdpartysource.microsoft.com") + ".",
  crates_h="Rust crates in the ad-block library",
),
"ka": dict(
  title="ღია კოდის ლიცენზიები | Light Browser",
  desc="Light Browser-ის მესამე მხარის კომპონენტები და მათი ლიცენზიები: WebView2 SDK, nlohmann/json, adblock-rust, SQLite, EasyList, Tor, GTK, WebKitGTK და Geist.",
  kicker="სამართლებრივი", h1="ღია კოდის ლიცენზიები",
  lead="Light Browser სხვა ადამიანების მიერ შექმნილ პროგრამებსა და მონაცემებს იყენებს. ქვემოთ ჩამოთვლილია თითოეული კომპონენტი, რას აკეთებს ის ბრაუზერში და რა ლიცენზიით ვიყენებთ. მადლობა ყველას, ვინც მათ ქმნის.",
  updated="ბოლო განახლება: 2026 წლის 30 ნოემბერი · Light Browser 1.18.0",
  side="ამ გვერდზე",
  cols=("კომპონენტი", "რისთვის გამოიყენება", "ლიცენზია"),
  texts_h="ლიცენზიების ტექსტები", text_ms="Microsoft WebView2 SDK-ის ლიცენზია", text_json="nlohmann/json-ის ლიცენზია",
  crates_note="თითოეული ბიბლიოთეკა (crate) crates.io-დან უცვლელად გამოიყენება. სადაც ბიბლიოთეკა რამდენიმე ლიცენზიიდან არჩევის საშუალებას იძლევა, ვიყენებთ ნებისმიერი მათგანით.",
  mpl_note=f"adblock-rust უცვლელად გამოიყენება. მისი საწყისი კოდი, რომელზეც {MPL} ვრცელდება, ხელმისაწვდომია მისამართზე {L('https://github.com/brave/adblock-rust', 'github.com/brave/adblock-rust')} (ვერსია 0.13.5).",
  groups=[
("windows", "Windows-ის ბრაუზერში", None, [
  ("Microsoft Edge WebView2 SDK", "1.0.4191.47", "ბრაუზერის ფანჯარას WebView2 ძრავთან აკავშირებს (სტატიკურად მიერთებული ჩამტვირთავი).", "Microsoft-ის BSD-ის ტიპის ლიცენზია (ტექსტი ქვემოთ)"),
  ("nlohmann/json", "3.11.3", "პარამეტრების, სინქრონიზაციის მონაცემებისა და შეტყობინებების წაკითხვა და ჩაწერა. გამოიყენება Linux-ის ვერსიაშიც.", f"{MITL} (ტექსტი ქვემოთ)"),
  ("adblock-rust (Brave)", "0.13.5", "რეკლამისა და ტრეკერების დაბლოკვის წესები EasyList-ის სრული სინტაქსით.", MPL),
  ("adblock-rust-ის Rust ბიბლიოთეკები", "იხ. ქვემოთ", "ანალიზი, რეგულარული გამოსახულებები, დომენებისა და Unicode-ის დამუშავება.", "MIT, Apache-2.0, Unlicense, Unicode-3.0 (ჩამონათვალი ქვემოთ)"),
]),
("helper", "იმპორტის დამხმარე პროგრამასა და ინსტალერში", None, [
  ("SQLite", "3.50.4", "ცალკე დამხმარე პროგრამაში (lbimport.exe) სხვა ბრაუზერების სანიშნეების, ისტორიისა და პაროლების ბაზების წაკითხვა.", L("https://www.sqlite.org/copyright.html", "საზოგადოებრივი საკუთრება (public domain)")),
  ("Inno Setup", "", "Windows-ის ინსტალერის აწყობა.", L("https://jrsoftware.org/files/is/license.txt", "Inno Setup License")),
  ("WebView2 Runtime-ის ჩამტვირთავი", "", "ინსტალერშია ჩართული; Microsoft-ის WebView2 Runtime-ს იმ კომპიუტერებზე აყენებს, სადაც ის არ არის.", "Microsoft-ის პროგრამა, ვრცელდება WebView2-ის ლიცენზიით"),
]),
("linux", "Linux-ის ვერსიის მიერ გამოყენებული", "ეს ბიბლიოთეკები თქვენი Linux-ის დისტრიბუტივიდან მოდის და Light Browser-თან ერთად არ ვრცელდება.", [
  ("GTK 4 და libadwaita", "", "ფანჯარა, ტაბები და მართვის ელემენტები.", LGPL),
  ("WebKitGTK", "6.0", "ვებ-ძრავი.", f"{LGPL} და BSD-2-Clause"),
  ("libcurl", "", "სინქრონიზაციისა და განახლების მოთხოვნები.", L("https://curl.se/docs/copyright.html", "curl-ის ლიცენზია")),
  ("OpenSSL libcrypto", "", "სინქრონიზაციის დაშიფვრა.", APA),
  ("libsecret", "", "საცავის გასაღებს სისტემურ გასაღებების საცავში ინახავს.", LGPL),
]),
("ondemand", "ჩამოიტვირთება მხოლოდ ფუნქციის გამოყენებისას", None, [
  ("Tor Expert Bundle (The Tor Project)", "მიმდინარე ვერსია", "Tor-ით დაკავშირება „IP-ის დამალვაში“. პირველად გამოყენებისას torproject.org-იდან ჩამოიტვირთება; ნაკრებს საკუთარი ლიცენზიის ფაილები ახლავს.", L("https://gitlab.torproject.org/tpo/core/tor/-/blob/main/LICENSE", "Tor: BSD-3-Clause")),
  ("AdGuard Browser Extension", "5.5.2.3", "სურვილისამებრ დამატებითი ბლოკირება, თავიდან გამორთულია. ჩართვისას AdGuard-ის GitHub-იდან ჩამოიტვირთება.", GPL3),
]),
("lists", "ფილტრების სიები (მონაცემები)", "ბრაუზერი მათ ყოველ 6 საათში ჩამოტვირთავს და აახლებს. ეს მონაცემებია და არა კოდი; მათზე ავტორების ლიცენზიები ვრცელდება.", [
  ("EasyList", "", "რეკლამის დაბლოკვა და ელემენტების დამალვა.", f'{L(EL, "ორმაგი: GPL-3.0 ან CC BY-SA 3.0")}'),
  ("EasyPrivacy", "", "ტრეკერების დაბლოკვა.", f'{L(EL, "ორმაგი: GPL-3.0 ან CC BY-SA 3.0")}'),
  ("Fanboy's Social Blocking List", "", "სოციალური ქსელების ვიჯეტები და ტრეკერები.", f'{L(EL, "ორმაგი: GPL-3.0 ან CC BY-SA 3.0")}'),
  ("Peter Lowe's ad server list", "", "სარეკლამო და სათვალთვალო ჰოსტები.", L("https://pgl.yoyo.org/adservers/", "პირობები pgl.yoyo.org-ზე")),
  ("StevenBlack hosts", "", "სარეკლამო და მავნე ჰოსტები.", MITL),
  ("AdAway hosts", "", "სარეკლამო ჰოსტები.", CCBY),
  ("NoCoin list", "", "კრიპტოვალუტის მოპოვების სკრიპტები.", MITL),
  ("Light Browser-ის საკუთარი სია", "", "ჩვენი ძირითადი სია, მისამართიდან lightbrowser.net/filters/adblock.txt.", "404 Friends"),
]),
("website", "ამ ვებგვერდზე", None, [
  ("Geist და Geist Mono (Vercel)", "", "lightbrowser.net-ის შრიფტები, რომლებიც თავად ამ საიტიდან იტვირთება.", OFL),
]),
  ],
  sys_note="ბრაუზერის ხელსაწყოთა ზოლის ხატულები იყენებს Segoe Fluent Icons-სა და Segoe MDL2 Assets-ს, შრიფტებს, რომლებიც Windows-ის ნაწილია და Light Browser-თან ერთად არ ვრცელდება. Microsoft Edge WebView2 Runtime და WebKitGTK ცალკე პროდუქტებია და საკუთარი პირობებით ვრცელდება; WebView2-ის მესამე მხარის კომპონენტების შესახებ Microsoft-ის შეტყობინებები იხილეთ: " + L("https://3rdpartysource.microsoft.com", "3rdpartysource.microsoft.com") + ".",
  crates_h="Rust ბიბლიოთეკები რეკლამის ბლოკერში",
),
"ru": dict(
  title="Лицензии открытого ПО | Light Browser",
  desc="Сторонние компоненты Light Browser и их лицензии: WebView2 SDK, nlohmann/json, adblock-rust, SQLite, EasyList, Tor, GTK, WebKitGTK и шрифты Geist.",
  kicker="Правовая информация", h1="Лицензии открытого ПО",
  lead="Light Browser использует программы и данные, созданные другими людьми. Ниже перечислены все компоненты, их назначение в браузере и лицензии, на условиях которых мы их используем. Спасибо всем, кто их создаёт.",
  updated="Последнее обновление: 30 ноября 2026 года · Light Browser 1.18.0",
  side="На этой странице",
  cols=("Компонент", "Назначение", "Лицензия"),
  texts_h="Тексты лицензий", text_ms="Лицензия Microsoft WebView2 SDK", text_json="Лицензия nlohmann/json",
  crates_note="Каждый пакет (crate) используется в неизменном виде из crates.io. Если пакет допускает выбор из нескольких лицензий, мы используем его на условиях любой из них.",
  mpl_note=f"adblock-rust используется без изменений. Его исходный код, на который распространяется {MPL}, доступен по адресу {L('https://github.com/brave/adblock-rust', 'github.com/brave/adblock-rust')} (версия 0.13.5).",
  groups=[
("windows", "В браузере для Windows", None, [
  ("Microsoft Edge WebView2 SDK", "1.0.4191.47", "Связывает окно браузера с движком WebView2 (статически скомпонованный загрузчик).", "Лицензия Microsoft типа BSD (текст ниже)"),
  ("nlohmann/json", "3.11.3", "Чтение и запись настроек, данных синхронизации и сообщений. Используется и в версии для Linux.", f"{MITL} (текст ниже)"),
  ("adblock-rust (Brave)", "0.13.5", "Правила блокировки рекламы и трекеров в полном синтаксисе EasyList.", MPL),
  ("Пакеты Rust, используемые adblock-rust", "см. ниже", "Разбор правил, регулярные выражения, обработка доменов и Unicode.", "MIT, Apache-2.0, Unlicense, Unicode-3.0 (список ниже)"),
]),
("helper", "В помощнике импорта и установщике", None, [
  ("SQLite", "3.50.4", "Чтение баз закладок, истории и логинов других браузеров в отдельном помощнике импорта (lbimport.exe).", L("https://www.sqlite.org/copyright.html", "Общественное достояние (public domain)")),
  ("Inno Setup", "", "Сборка установщика для Windows.", L("https://jrsoftware.org/files/is/license.txt", "Inno Setup License")),
  ("Загрузчик WebView2 Runtime", "", "Входит в установщик; устанавливает Microsoft WebView2 Runtime на компьютеры, где его нет.", "Программа Microsoft, распространяется на условиях лицензии WebView2"),
]),
("linux", "Используется версией для Linux", "Эти библиотеки поставляются вашим дистрибутивом Linux и не входят в комплект Light Browser.", [
  ("GTK 4 и libadwaita", "", "Окно, вкладки и элементы управления.", LGPL),
  ("WebKitGTK", "6.0", "Веб-движок.", f"{LGPL} и BSD-2-Clause"),
  ("libcurl", "", "Запросы синхронизации и обновлений.", L("https://curl.se/docs/copyright.html", "Лицензия curl")),
  ("OpenSSL libcrypto", "", "Шифрование для синхронизации.", APA),
  ("libsecret", "", "Хранит ключ хранилища в системной связке ключей.", LGPL),
]),
("ondemand", "Загружается только при использовании функции", None, [
  ("Tor Expert Bundle (The Tor Project)", "текущая версия", "Подключение через Tor в разделе «Скрыть мой IP». Загружается с torproject.org при первом использовании; в комплект входят собственные файлы лицензий.", L("https://gitlab.torproject.org/tpo/core/tor/-/blob/main/LICENSE", "Tor: BSD-3-Clause")),
  ("AdGuard Browser Extension", "5.5.2.3", "Дополнительная блокировка по желанию, по умолчанию выключена. Загружается с GitHub-страницы версий AdGuard, когда вы её включаете.", GPL3),
]),
("lists", "Списки фильтров (данные)", "Браузер загружает и обновляет их каждые 6 часов. Это данные, а не программный код, и на них распространяются лицензии их авторов.", [
  ("EasyList", "", "Блокировка рекламы и скрытие элементов.", f'{L(EL, "Двойная: GPL-3.0 или CC BY-SA 3.0")}'),
  ("EasyPrivacy", "", "Блокировка трекеров.", f'{L(EL, "Двойная: GPL-3.0 или CC BY-SA 3.0")}'),
  ("Fanboy's Social Blocking List", "", "Виджеты и трекеры соцсетей.", f'{L(EL, "Двойная: GPL-3.0 или CC BY-SA 3.0")}'),
  ("Peter Lowe's ad server list", "", "Рекламные и отслеживающие хосты.", L("https://pgl.yoyo.org/adservers/", "Условия на pgl.yoyo.org")),
  ("StevenBlack hosts", "", "Рекламные и вредоносные хосты.", MITL),
  ("AdAway hosts", "", "Рекламные хосты.", CCBY),
  ("NoCoin list", "", "Скрипты для майнинга криптовалют.", MITL),
  ("Собственный список Light Browser", "", "Наш основной список, размещён по адресу lightbrowser.net/filters/adblock.txt.", "404 Friends"),
]),
("website", "На этом сайте", None, [
  ("Geist и Geist Mono (Vercel)", "", "Шрифты lightbrowser.net, загружаются с этого же сайта.", OFL),
]),
  ],
  sys_note="Значки панели инструментов браузера используют Segoe Fluent Icons или Segoe MDL2 Assets, шрифты, входящие в состав Windows; с Light Browser они не распространяются. Microsoft Edge WebView2 Runtime и WebKitGTK являются отдельными продуктами со своими условиями; уведомления Microsoft о сторонних компонентах WebView2 размещены на " + L("https://3rdpartysource.microsoft.com", "3rdpartysource.microsoft.com") + ".",
  crates_h="Пакеты Rust в библиотеке блокировки рекламы",
),
}

def table(s, rows):
    trs = "".join(f'<tr><td><b>{c}</b>{f"<br><span class=lg-ver>{v}</span>" if v else ""}</td><td>{u}</td><td>{l}</td></tr>' for c, v, u, l in rows)
    return (f'<div class="tbl-wrap"><table class="data lg-notice"><thead><tr><th scope="col">{s["cols"][0]}</th>'
            f'<th scope="col">{s["cols"][1]}</th><th scope="col">{s["cols"][2]}</th></tr></thead><tbody>{trs}</tbody></table></div>')

def page(lang):
    s = T[lang]
    secs = []
    for gid, h, intro, rows in s["groups"]:
        body = (f"<p>{intro}</p>" if intro else "") + table(s, rows)
        if gid == "windows":
            body += f'<p class="lg-small">{s["mpl_note"]}</p>'
        secs.append((gid, h, body))
    crates = "".join(f'<li><b>{lic}</b>: {", ".join(c)}</li>' for lic, c in CRATES)
    secs.append(("crates", s["crates_h"], f'<p>{s["crates_note"]}</p><ul class="lg-crates">{crates}</ul>'))
    texts = (f'<details class="lg-det"><summary>{s["text_ms"]}</summary><pre class="lg-license" lang="en" tabindex="0">{esc(MS_BSD)}</pre></details>'
             f'<details class="lg-det"><summary>{s["text_json"]}</summary><pre class="lg-license" lang="en" tabindex="0">{esc(JSON_MIT)}</pre></details>'
             f'<p class="lg-small">{s["sys_note"]}</p>')
    secs.append(("texts", s["texts_h"], texts))
    side = "".join(f'<li><a href="#{i}">{h}</a></li>' for i, h, _ in secs)
    body = "\n".join(f'<section id="{i}" aria-labelledby="{i}-h"><h2 id="{i}-h">{h}</h2>{b}</section>' for i, h, b in secs)
    main = f'''{page_head(s["kicker"], s["h1"], s["lead"], f'      <p class="updated">{s["updated"]}</p>')}
    {TODO}
    <div class="lg-wrap">
      <nav class="lg-side" aria-label="{s["side"]}"><p class="lg-side-h">{s["side"]}</p><ol>{side}</ol></nav>
      <article class="prose lg-body lg-wide">
{body}
      </article>
    </div>'''
    return dict(title=s["title"], desc=s["desc"], main=main, cls="sub legal")
