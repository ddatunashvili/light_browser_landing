/* Mock backend for the admin panel. Loaded only with ?mock=1.
   Fake but realistic data for every endpoint of the admin API contract.
   State lives in memory, so edits show up until the page reloads. */
(function () {
  'use strict';

  // ---------- seeded random ----------
  var seed = 20261130;
  function rnd() { seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 4294967296; }
  function ri(a, b) { return Math.floor(a + rnd() * (b - a + 1)); }
  function pick(a) { return a[Math.floor(rnd() * a.length)]; }
  function wpick(pairs) { var t = 0, i; for (i = 0; i < pairs.length; i++) t += pairs[i][1]; var r = rnd() * t; for (i = 0; i < pairs.length; i++) { r -= pairs[i][1]; if (r <= 0) return pairs[i][0]; } return pairs[0][0]; }
  function hex(n) { var s = ''; while (s.length < n) s += Math.floor(rnd() * 16).toString(16); return s; }
  var DAY = 864e5, NOW = Date.now();
  var QS = new URLSearchParams(location.search);
  var SMTP = QS.get('smtp') === '1';          // &smtp=1: pretend SMTP_URL is set
  var NOAPI = QS.get('noapi') === '1';        // &noapi=1: pretend ADMIN_JWT_SECRET is missing
  function iso(t) { return new Date(t).toISOString(); }
  function dayStr(t) { var d = new Date(t); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
  function clone(x) { return JSON.parse(JSON.stringify(x)); }
  function err(status, message, extra) { var e = { status: status, message: message }; if (extra) Object.assign(e, extra); return e; }

  // ---------- days and daily series ----------
  var NDAYS = 420;
  var days = [];
  for (var i = NDAYS - 1; i >= 0; i--) days.push(dayStr(NOW - i * DAY));
  var daily = days.map(function (d, k) {
    var growth = 0.25 + 0.75 * (k / NDAYS);
    var dow = new Date(d + 'T00:00:00').getDay(), wk = dow === 0 || dow === 6 ? 0.82 : 1;
    var signups = Math.round((5 + 17 * growth) * wk * (0.8 + rnd() * 0.4) + (k > NDAYS - 40 && k < NDAYS - 33 ? 25 : 0));
    var active = Math.round((260 + 1500 * growth * growth) * wk * (0.93 + rnd() * 0.14));
    return { day: d, signups: signups, active: active, sync_pushes: Math.round(active * (5.5 + rnd() * 2.5)) };
  });
  function rangeDays(range) {
    var n = { '7d': 7, '30d': 30, '90d': 90, '365d': 365, '1y': 365 }[range] || (range === 'all' ? NDAYS : 30);
    return Math.min(n, NDAYS);
  }

  // ---------- users ----------
  var FIRST = ['nino', 'giorgi', 'ana', 'luka', 'mariam', 'davit', 'elene', 'saba', 'tamar', 'nika', 'keti', 'levan', 'salome', 'irakli', 'natia', 'alex', 'maria', 'ivan', 'olga', 'sam', 'emma', 'lena', 'tom', 'zura', 'eka', 'beka', 'sofia', 'dato', 'lika', 'otar'];
  var LAST = ['beridze', 'kapanadze', 'gelashvili', 'maisuradze', 'lomidze', 'tsiklauri', 'jgharkava', 'smith', 'petrov', 'mueller', 'kvaratskhelia', 'chikovani', 'abashidze', 'novak', 'ivanova', 'brown', 'dolidze', 'gogua'];
  var DOMS = ['example.com', 'example.org', 'example.net', 'mail.example', 'inbox.example'];
  var PLATFORMS = [['Windows', 64], ['macOS', 21], ['Linux', 15]];
  var VERSIONS = [['1.4.2', 38], ['1.4.1', 22], ['1.4.0', 12], ['1.3.5', 11], ['1.3.4', 6], ['1.2.9', 5], ['1.5.0-beta.2', 4], ['1.1.0', 2]];
  var users = [];
  var NUSERS = 5630;
  for (i = 0; i < NUSERS; i++) {
    var created = NOW - Math.pow(rnd(), 0.7) * (NDAYS - 1) * DAY;
    var synced = rnd() < 0.08 ? null : Math.min(NOW - ri(1, 600) * 60000, created + rnd() * (NOW - created));
    var nd = wpick([[1, 50], [2, 32], [3, 12], [4, 5], [6, 1]]);
    var fn = pick(FIRST), ln = pick(LAST);
    users.push({
      id: 'u_' + hex(10), email: fn + (rnd() < 0.5 ? '.' + ln : ln.slice(0, 3) + ri(1, 99)) + '@' + pick(DOMS),
      created_at: iso(created), last_sync: synced ? iso(synced) : null, devices: nd, locked: rnd() < 0.015
    });
  }
  users[0].email = 'nino.beridze@example.com';
  var userDetail = {};
  function detail(u) {
    if (userDetail[u.id]) return userDetail[u.id];
    var devs = [];
    for (var k = 0; k < u.devices; k++) {
      var plat = wpick(PLATFORMS);
      devs.push({ id: ri(1000, 999999), device: pick(['Desktop', 'Laptop', 'PC', 'Work laptop']), platform: plat, version: wpick(VERSIONS), last_seen: u.last_sync ? iso(new Date(u.last_sync).getTime() - k * ri(1, 20) * DAY) : u.created_at, revoked: false });
    }
    var big = u.last_sync ? 1 : 0.1;
    userDetail[u.id] = Object.assign(clone(u), {
      counts: { passwords: Math.round(ri(0, 260) * big), bookmarks: Math.round(ri(0, 900) * big), history: Math.round(ri(0, 24000) * big), prefs: ri(8, 40), autofill: Math.round(ri(0, 30) * big), extensions: ri(0, 9) },
      devices: devs
    });
    return userDetail[u.id];
  }

  // ---------- sites ----------
  var SITE_SEED = [
    ['google.com', 'Google', 'search'], ['youtube.com', 'YouTube', 'video'], ['facebook.com', 'Facebook', 'social'], ['myhome.ge', 'MyHome', 'shopping'],
    ['ss.ge', 'SS.ge', 'shopping'], ['tbcbank.ge', 'TBC Bank', 'finance'], ['bog.ge', 'Bank of Georgia', 'finance'], ['interpressnews.ge', 'InterPressNews', 'news'],
    ['netgazeti.ge', 'Netgazeti', 'news'], ['civil.ge', 'Civil Georgia', 'news'], ['github.com', 'GitHub', 'dev'], ['stackoverflow.com', 'Stack Overflow', 'dev'],
    ['wikipedia.org', 'Wikipedia', 'reference'], ['reddit.com', 'Reddit', 'social'], ['instagram.com', 'Instagram', 'social'], ['x.com', 'X', 'social'],
    ['mymarket.ge', 'MyMarket', 'shopping'], ['myauto.ge', 'MyAuto', 'shopping'], ['tkt.ge', 'TKT.ge', 'entertainment'], ['imovies.cc', 'iMovies', 'video'],
    ['adjarabet.com', 'Adjarabet', 'entertainment'], ['spotify.com', 'Spotify', 'music'], ['netflix.com', 'Netflix', 'video'], ['amazon.com', 'Amazon', 'shopping'],
    ['ebay.com', 'eBay', 'shopping'], ['linkedin.com', 'LinkedIn', 'social'], ['hr.ge', 'HR.ge', 'jobs'], ['jobs.ge', 'Jobs.ge', 'jobs'], ['wolt.com', 'Wolt', 'food'],
    ['glovoapp.com', 'Glovo', 'food'], ['bolt.eu', 'Bolt', 'travel'], ['booking.com', 'Booking.com', 'travel'], ['airbnb.com', 'Airbnb', 'travel'],
    ['chatgpt.com', 'ChatGPT', 'ai'], ['claude.ai', 'Claude', 'ai'], ['gemini.google.com', 'Gemini', 'ai'], ['perplexity.ai', 'Perplexity', 'ai'],
    ['gmail.com', 'Gmail', 'email'], ['outlook.live.com', 'Outlook', 'email'], ['drive.google.com', 'Google Drive', 'tools'], ['notion.so', 'Notion', 'tools'],
    ['figma.com', 'Figma', 'tools'], ['canva.com', 'Canva', 'tools'], ['duolingo.com', 'Duolingo', 'education'], ['coursera.org', 'Coursera', 'education'],
    ['emis.ge', 'EMIS', 'education'], ['nbg.gov.ge', 'National Bank of Georgia', 'government'], ['my.gov.ge', 'My.gov.ge', 'government'], ['rs.ge', 'Revenue Service', 'government'],
    ['sportall.ge', 'Sportall', 'sports'], ['rugby.ge', 'Georgian Rugby', 'sports'], ['twitch.tv', 'Twitch', 'video'], ['steamcommunity.com', 'Steam', 'games'],
    ['epicgames.com', 'Epic Games', 'games'], ['roblox.com', 'Roblox', 'games'], ['tiktok.com', 'TikTok', 'social'], ['telegram.org', 'Telegram', 'social'],
    ['whatsapp.com', 'WhatsApp', 'social'], ['zoom.us', 'Zoom', 'tools'], ['translate.google.com', 'Google Translate', 'tools'], ['weather.com', 'Weather', 'reference'],
    ['imdb.com', 'IMDb', 'entertainment'], ['medium.com', 'Medium', 'reference'], ['bbc.com', 'BBC', 'news'], ['cnn.com', 'CNN', 'news'], ['reuters.com', 'Reuters', 'news'],
    ['formula1.com', 'Formula 1', 'sports'], ['uefa.com', 'UEFA', 'sports'], ['aliexpress.com', 'AliExpress', 'shopping'], ['temu.com', 'Temu', 'shopping'],
    ['extra.ge', 'Extra.ge', 'shopping'], ['zoommer.ge', 'Zoommer', 'shopping'], ['alta.ge', 'Alta', 'shopping'], ['biblusi.ge', 'Biblusi', 'shopping'],
    ['ambebi.ge', 'Ambebi', 'news'], ['publika.ge', 'Publika', 'news'], ['tabula.ge', 'Tabula', 'news'], ['radiotavisupleba.ge', 'Radio Tavisupleba', 'news'],
    ['magti.ge', 'Magti', 'telecom'], ['silknet.com', 'Silknet', 'telecom'], ['cellfie.ge', 'Cellfie', 'telecom'], ['ttc.com.ge', 'Tbilisi Transport', 'travel'],
    ['georgianairways.com', 'Georgian Airways', 'travel'], ['wizzair.com', 'Wizz Air', 'travel'], ['gg.ge', 'GG', 'games'], ['lightbrowser.net', 'Light Browser', 'tools']
  ];
  var CATKEYS = ['search', 'video', 'social', 'shopping', 'finance', 'news', 'dev', 'reference', 'entertainment', 'music', 'jobs', 'food', 'travel', 'ai', 'email', 'tools', 'education', 'government', 'sports', 'games', 'telecom'];
  var sites = SITE_SEED.map(function (s, k) {
    var base = Math.round(90000 / Math.pow(k + 1, 0.85) * (0.7 + rnd() * 0.6));
    var g = rnd() < 0.12 ? null : Math.round((0.7 + rnd() * 0.8) * 100) / 100;
    return { host: s[0], title: s[1], category: s[2], tags: [s[2]], reports: base, growth: g, first_seen: dayStr(NOW - ri(5, NDAYS - 1) * DAY), status: 'visible',
      geo: { GE: 0.55 + rnd() * 0.3, US: 0.05 + rnd() * 0.05, DE: 0.03 + rnd() * 0.03, TR: 0.02 + rnd() * 0.03, RU: 0.02 + rnd() * 0.04, AM: 0.01 + rnd() * 0.02, UA: 0.01 + rnd() * 0.02 } };
  });
  // long tail of smaller sites
  var TAIL = ['shop', 'news', 'blog', 'auto', 'travel', 'food', 'game', 'tech', 'music', 'film', 'book', 'home', 'kids', 'pets', 'art', 'bike', 'wine', 'tea', 'tour', 'job'];
  for (i = 0; i < 230; i++) {
    var hostn = pick(TAIL) + pick(['', 'hub', 'zone', 'land', 'box', 'mart', 'pro', 'line']) + ri(1, 99) + '.' + pick(['ge', 'com', 'net', 'org', 'com.ge', 'io']);
    var stt = wpick([['visible', 80], ['hidden', 8], ['banned', 3], ['review', 9]]);
    var cat = pick(CATKEYS);
    sites.push({ host: hostn, title: hostn.split('.')[0].replace(/\d+/, '').replace(/^\w/, function (c) { return c.toUpperCase(); }), category: rnd() < 0.15 ? '' : cat, tags: [cat], reports: ri(5, 900),
      growth: rnd() < 0.2 ? null : Math.round((0.5 + rnd() * 2.2) * 100) / 100, first_seen: dayStr(NOW - ri(0, 200) * DAY), status: stt, geo: { GE: 0.8, US: 0.1, DE: 0.1 } });
  }
  sites[3].status = 'visible'; sites[20].status = 'hidden';

  var categories = [
    ['search', 'Search', 'ძიება', 'Поиск', ['search', 'engine']], ['video', 'Video', 'ვიდეო', 'Видео', ['video', 'stream', 'movies']],
    ['social', 'Social', 'სოციალური', 'Соцсети', ['social', 'chat', 'friends']], ['shopping', 'Shopping', 'შოპინგი', 'Покупки', ['shop', 'store', 'market', 'buy']],
    ['finance', 'Finance', 'ფინანსები', 'Финансы', ['bank', 'pay', 'money']], ['news', 'News', 'ახალი ამბები', 'Новости', ['news', 'press', 'media']],
    ['dev', 'Developer', 'დეველოპერი', 'Разработка', ['code', 'git', 'api']], ['reference', 'Reference', 'ცნობარი', 'Справка', ['wiki', 'dictionary']],
    ['entertainment', 'Entertainment', 'გართობა', 'Развлечения', ['fun', 'tickets']], ['music', 'Music', 'მუსიკა', 'Музыка', ['music', 'songs']],
    ['jobs', 'Jobs', 'სამსახური', 'Работа', ['jobs', 'career', 'vacancy']], ['food', 'Food', 'საკვები', 'Еда', ['food', 'delivery', 'recipes']],
    ['travel', 'Travel', 'მოგზაურობა', 'Путешествия', ['travel', 'hotel', 'flight']], ['ai', 'AI', 'AI', 'ИИ', ['ai', 'chat', 'assistant']],
    ['email', 'Email', 'ელფოსტა', 'Почта', ['mail', 'inbox']], ['tools', 'Tools', 'ხელსაწყოები', 'Инструменты', ['tool', 'docs', 'drive']],
    ['education', 'Education', 'განათლება', 'Образование', ['learn', 'course', 'school']], ['government', 'Government', 'სახელმწიფო', 'Госуслуги', ['gov', 'tax']],
    ['sports', 'Sports', 'სპორტი', 'Спорт', ['sport', 'football', 'rugby']], ['games', 'Games', 'თამაშები', 'Игры', ['game', 'play']],
    ['telecom', 'Telecom', 'ტელეკომი', 'Связь', ['mobile', 'internet']]
  ].map(function (c) { return { key: c[0], label_en: c[1], label_ka: c[2], label_ru: c[3], keywords: c[4], builtin: true }; });
  var catDefaults = clone(categories);

  var sensitiveSeed = [
    { pattern: '*.health.example', reason: 'Health' }, { pattern: 'clinic.example.ge', reason: 'Health' }, { pattern: '*.dating.example', reason: 'Dating' },
    { pattern: 'adult.example.com', reason: 'Adult' }, { pattern: '*.church.example', reason: 'Religion' }, { pattern: 'party.example.org', reason: 'Politics' },
    { pattern: 'lgbt.example.net', reason: 'Orientation' }, { pattern: 'debt-help.example', reason: 'Finance hardship' }, { pattern: 're:^(porn|xxx)[a-z0-9-]*\\.', reason: 'Adult' }
  ];
  var sensitive = sensitiveSeed.map(function (x, k) { return Object.assign({ id: k + 1, created_at: iso(NOW - (60 - k * 5) * DAY) }, x); });

  // ---------- security ----------
  var EV_TYPES = [['login_failed', 70], ['rate_limited', 20], ['blocked', 10]];
  var events = [];
  for (i = 0; i < 260; i++) {
    var ty = wpick(EV_TYPES);
    events.push({ at: iso(NOW - Math.pow(rnd(), 1.6) * 14 * DAY), type: ty, ip_prefix: rnd() < 0.8 ? ri(31, 213) + '.' + ri(0, 255) + '.' + ri(0, 255) + '.0/24' : '2a0' + ri(0, 9) + ':' + hex(4) + ':' + hex(4) + '::/48',
      email_hash: ty === 'blocked' ? null : 'sha256:' + hex(16), detail: ty === 'login_failed' ? pick(['wrong password', 'wrong password', 'unknown email', 'wrong TOTP code']) : ty === 'rate_limited' ? pick(['5 logins in 15 min', 'sync burst', 'feedback limit']) : 'IP block ' + pick(['b_1', 'b_2', 'b_3']) });
  }
  events.sort(function (a, b) { return a.at < b.at ? 1 : -1; });
  var blocks = [
    { id: 'b_1', cidr: '185.220.101.0/24', reason: 'Credential stuffing on /auth/login', until: iso(NOW + 6 * DAY) },
    { id: 'b_2', cidr: '45.155.205.0/24', reason: 'Sync API scraping', until: null },
    { id: 'b_3', cidr: '2a0b:4140:dead::/48', reason: 'Login brute force', until: iso(NOW + 2 * DAY) },
    { id: 'b_4', cidr: '194.26.29.0/24', reason: 'Feedback spam', until: iso(NOW + 20 * DAY) }
  ];
  var suspicious = {
    many_devices: users.slice(30, 35).map(function (u, k) { return { id: u.id, email: u.email, devices: [9, 7, 6, 6, 5][k] }; }),
    failed_logins_by_email_hash: [41, 27, 18, 9, 6].map(function (n) { return { email_hash: hex(64), failures: n }; }),
    failures_by_ip_prefix: [['185.220.101.0/24', 212], ['45.155.205.0/24', 88], ['2a0b:4140:dead::/48', 31], ['194.26.29.0/24', 14]].map(function (x) { return { ip_prefix: x[0], failures: x[1] }; })
  };

  // ---------- audit ----------
  var ADMINS = [
    { id: 1, email: 'owner@lightbrowser.net', role: 'owner', created_at: iso(NOW - 300 * DAY), last_login: iso(NOW - 3600e3), mfa_enrolled: true, linked_account: true },
    { id: 2, email: 'mariam@lightbrowser.net', role: 'admin', created_at: iso(NOW - 200 * DAY), last_login: iso(NOW - 26 * 3600e3), mfa_enrolled: true },
    { id: 3, email: 'luka@lightbrowser.net', role: 'moderator', created_at: iso(NOW - 120 * DAY), last_login: iso(NOW - 4 * DAY), mfa_enrolled: true },
    { id: 4, email: 'support@lightbrowser.net', role: 'viewer', created_at: iso(NOW - 15 * DAY), last_login: null, mfa_enrolled: false }
  ];
  var ACTIONS = [['site.update', 'myauto.ge', 'status visible'], ['site.ban', 'casino77.example', 'reason: gambling spam'], ['user.lock', 'u_' + hex(10), 'abuse report'], ['filters.save', 'filters', 'version 13'],
    ['announcement.create', 'ann_3', 'new tab banner'], ['feedback.update', 'fb_12', 'status done'], ['security.block', '185.220.101.0/24', 'credential stuffing'], ['user.export', 'u_' + hex(10), 'GDPR access request'],
    ['update_policy.save', 'stable', 'rollout 100%'], ['admin.invite', 'support@lightbrowser.net', 'role viewer'], ['category.update', 'ai', 'keywords'], ['featured.update', 'f_4', 'position 2'], ['auth.login', 'session', 'TOTP ok']];
  var audit = [];
  for (i = 0; i < 340; i++) {
    var ac = pick(ACTIONS);
    audit.push({ at: iso(NOW - Math.pow(rnd(), 1.3) * 90 * DAY), admin_email: pick(ADMINS.slice(0, 3)).email, action: ac[0], target: ac[1], detail: ac[2] });
  }
  audit.sort(function (a, b) { return a.at < b.at ? 1 : -1; });
  var me = null;
  function log(action, target, detail) { audit.unshift({ at: iso(Date.now()), admin_email: me ? me.email : 'owner@lightbrowser.net', action: action, target: String(target), detail: detail || '' }); }

  var reports = [
    { id: 'r_1', title: 'Sync token accepted after logout on second device', severity: 'high', status: 'fixing', received_at: iso(NOW - 12 * DAY), due_at: iso(NOW + 18 * DAY), notes: 'Reporter: independent researcher. Reproduced on 1.4.1. Fix planned in 1.4.3.' },
    { id: 'r_2', title: 'Reflected XSS in old help page query string', severity: 'medium', status: 'fixed', received_at: iso(NOW - 40 * DAY), due_at: iso(NOW - 10 * DAY), notes: 'Fixed by removing the page. Credited in hall of fame.' },
    { id: 'r_3', title: 'Missing rate limit on feedback endpoint', severity: 'low', status: 'triaged', received_at: iso(NOW - 5 * DAY), due_at: iso(NOW + 55 * DAY), notes: '' },
    { id: 'r_4', title: 'Extension install prompt can be spoofed with a fullscreen page', severity: 'critical', status: 'new', received_at: iso(NOW - 9 * DAY), due_at: iso(NOW - 2 * DAY), notes: 'Needs Chromium upstream check.' },
    { id: 'r_5', title: 'Clickjacking on the download page', severity: 'low', status: 'wontfix', received_at: iso(NOW - 70 * DAY), due_at: iso(NOW - 40 * DAY), notes: 'No state changing actions on that page.' },
    { id: 'r_6', title: 'Autofill fills hidden fields on cross origin iframes', severity: 'high', status: 'fixed', received_at: iso(NOW - 120 * DAY), due_at: iso(NOW - 90 * DAY), notes: 'Fixed in 1.3.4, advisory published.' }
  ];

  // ---------- recommendations ----------
  var featured = ['myhome.ge', 'tbcbank.ge', 'netgazeti.ge', 'github.com', 'wikipedia.org', 'tkt.ge', 'wolt.com', 'duolingo.com', 'my.gov.ge', 'hr.ge', 'claude.ai', 'booking.com'].map(function (hst, k) {
    var s = sites.filter(function (x) { return x.host === hst; })[0] || {};
    return { id: 'f_' + (k + 1), host: hst, category: s.category || 'tools', country: k < 7 && /\.ge$/.test(hst) ? 'GE' : null, lang: k % 5 === 0 ? 'ka' : null, position: k + 1, pinned: k < 3, hidden: k === 9 };
  });
  var newtab = {
    lang: {
      en: { tiles: ['google.com', 'youtube.com', 'wikipedia.org', 'github.com', 'reddit.com', 'amazon.com', 'gmail.com', 'netflix.com'] },
      ka: { tiles: ['google.com', 'youtube.com', 'myhome.ge', 'ss.ge', 'tbcbank.ge', 'netgazeti.ge', 'facebook.com', 'my.gov.ge'] },
      ru: { tiles: ['google.com', 'youtube.com', 'wikipedia.org', 'telegram.org', 'vk.com', 'mail.ru', 'ozon.ru', 'avito.ru'] }
    },
    search_engine_by_country: { GE: 'google', DE: 'duckduckgo', RU: 'yandex', US: 'google', FR: 'ecosia' }
  };

  // ---------- filters ----------
  var FILTER_BASE = [
    '[Adblock Plus 2.0]', '! Title: Light Browser extra filters', '! Expires: 1 day', '! Homepage: https://lightbrowser.net/filters/', '!',
    '! Georgian ad networks', '||adocean.ge^', '||ads.myhome.ge^$third-party', '||banner.ambebi.ge^', '||ad.interpressnews.ge^$script,image',
    '||adserver.example.ge^$third-party', '||track.example.ge/pixel^', '||counter.top.ge^$third-party',
    '! Trackers', '||analytics.example.com^$third-party', '||metrics.example.net^', '||pixel.example.org^$image,third-party', '||cdn.tracker.example^$script',
    '/banner/*/ad_$image', '/adframe.$subdocument', '/^https?:\\/\\/[a-z]+\\.ads\\.example\\//$script',
    '! Cosmetic', '##.lba-banner', '##.adsbygoogle', 'myhome.ge##.premium-ad', 'ss.ge##div[class^="ads_"]', 'ambebi.ge,publika.ge##.sidebar-ad',
    'netgazeti.ge##.top-banner', 'interpressnews.ge##[id^="div-gpt-ad"]', '##.sponsored-post', '##[data-ad-slot]',
    '! Exceptions', '@@||tbcbank.ge^$document', '@@||bog.ge^$document', '@@||my.gov.ge^$document', '@@||rs.ge/static/ads.js$script',
    '! Popups', '||popads.example^$popup', '||clickadu.example^$popup', '||adsterra.example^$third-party,popup',
    '! Cookie banners', '##.cookie-consent-banner', '##.gdpr-popup', 'imovies.cc##.cookie-modal'
  ];
  var filterVersions = [];
  (function () {
    var lines = FILTER_BASE.slice();
    for (var v = 1; v <= 14; v++) {
      if (v > 1) {
        if (v % 3 === 0) lines.splice(ri(6, lines.length - 1), 0, '||ads' + v + '.example.ge^$third-party');
        if (v % 4 === 0) lines.splice(ri(6, lines.length - 1), 0, 'example' + v + '.ge##.lba-box');
        if (v === 9) lines.splice(lines.indexOf('##.gdpr-popup'), 1);
        if (v === 12) lines.push('||newtracker.example^$third-party');
      }
      filterVersions.push({ version: v, at: iso(NOW - (15 - v) * 6 * DAY - ri(0, 5) * 3600e3), admin: pick(ADMINS.slice(0, 2)).email, text: lines.join('\n') });
    }
  })();
  function filterHistory() { return filterVersions.map(function (f) { return { version: f.version, at: f.at, admin: f.admin, lines: f.text.split('\n').length }; }).reverse(); }
  var filterReports = [];
  for (i = 0; i < 18; i++) {
    var fh = pick(sites.slice(0, 60)).host;
    filterReports.push({ id: 'fr_' + (i + 1), at: iso(NOW - ri(1, 400) * 3600e3), host: fh, admin_note: i % 5 === 0 ? 'Checked, needs an exception rule' : '', note: pick(['Video player stays black', 'Login button does nothing', 'Page shows empty white box at the top', 'Checkout form will not submit', 'Images do not load', 'Comments section is missing', 'Map does not show']), version: wpick(VERSIONS), status: wpick([['new', 5], ['in_progress', 2], ['done', 3]]) });
  }

  // ---------- releases ----------
  var releases = [['v1.5.0-beta.2', 'Light Browser 1.5 beta 2', 4, true], ['v1.4.2', 'Light Browser 1.4.2', 9, false], ['v1.5.0-beta.1', 'Light Browser 1.5 beta 1', 16, true],
    ['v1.4.1', 'Light Browser 1.4.1', 28, false], ['v1.4.0', 'Light Browser 1.4', 47, false], ['v1.3.5', 'Light Browser 1.3.5', 70, false], ['v1.3.4', 'Light Browser 1.3.4', 92, false],
    ['v1.3.0', 'Light Browser 1.3', 130, false], ['v1.2.9', 'Light Browser 1.2.9', 160, false]].map(function (r, k) {
    var scale = r[3] ? 0.08 : 1 / (1 + k * 0.4);
    return { tag: r[0], name: r[1], published_at: iso(NOW - r[2] * DAY), prerelease: r[3], draft: false, url: 'https://github.com/lightbrowser/lightbrowser/releases/tag/' + r[0],
      assets: [['LightBrowser-Setup-x64.exe', 9000], ['LightBrowser-x64.zip', 1400], ['LightBrowser-arm64.dmg', 2600], ['LightBrowser-x64.dmg', 900], ['LightBrowser-x86_64.AppImage', 1100], ['lightbrowser_amd64.deb', 800], ['SHA256SUMS.txt', 300]]
        .map(function (a) { return { name: a[0].replace('Setup', 'Setup-' + r[0].slice(1)), download_count: Math.round(a[1] * scale * (0.7 + rnd() * 0.6)) }; }) };
  });
  var updatePolicy = { channels: { stable: { rollout_percent: 60, paused: false, min_version: '1.2.0' }, beta: { rollout_percent: 100, paused: false, min_version: '1.4.0' } } };

  // ---------- announcements, email, AI ----------
  var announcements = [
    { id: 'ann_1', text_en: 'Light Browser 1.4.2 fixes a sync bug. Update from the menu.', text_ka: 'Light Browser 1.4.2 ასწორებს სინქრონიზაციის ხარვეზს. განაახლეთ მენიუდან.', text_ru: 'Light Browser 1.4.2 исправляет ошибку синхронизации. Обновитесь через меню.', where: 'newtab', min_version: null, max_version: '1.4.1', country: null, starts_at: iso(NOW - 3 * DAY), ends_at: iso(NOW + 11 * DAY), dismissible: true, active: true },
    { id: 'ann_2', text_en: 'Planned sync maintenance on Sunday at 03:00 Tbilisi time.', text_ka: 'კვირას, 03:00 საათზე, სინქრონიზაციის გეგმიური სამუშაოები.', text_ru: '', where: 'newtab', min_version: null, max_version: null, country: 'GE', starts_at: iso(NOW + 2 * DAY), ends_at: iso(NOW + 5 * DAY), dismissible: true, active: true },
    { id: 'ann_3', text_en: 'Try the new AI side panel in the 1.5 beta.', text_ka: '', text_ru: '', where: 'about', min_version: '1.5.0', max_version: null, country: null, starts_at: iso(NOW - 20 * DAY), ends_at: iso(NOW - 2 * DAY), dismissible: false, active: true },
    { id: 'ann_4', text_en: 'Draft: survey about the new tab page.', text_ka: '', text_ru: '', where: 'newtab', min_version: null, max_version: null, country: null, starts_at: iso(NOW + 10 * DAY), ends_at: iso(NOW + 24 * DAY), dismissible: true, active: false }
  ];
  var aiDaily = days.map(function (d, k) { var g = k / NDAYS; return { day: d, sessions: Math.round((20 + 520 * g * g) * (0.8 + rnd() * 0.4)), mcp_connects: Math.round((2 + 80 * g * g * g) * (0.7 + rnd() * 0.6)) }; });
  var aiDefaults = { risky_words: ['password', 'bank transfer', 'wire', 'delete account', 'seed phrase', 'private key', 'checkout', 'pay now'], default_limits: { max_steps: 25, max_tabs: 5, max_minutes: 10, confirm_over_gel: 50 } };

  // ---------- feedback ----------
  var FB_TEXT = ['The new tab page is great, but please add a dark wallpaper option.', 'Sync stopped working after the update to 1.4.1. It says token expired.', 'Georgian translation in settings has a typo on the privacy page.',
    'Can you add vertical tabs?', 'Videos on imovies.cc do not play with the ad blocker on.', 'Very fast browser, thank you!', 'I lost my bookmarks after reinstalling. How do I get them back?',
    'Please support Linux arm64.', 'The AI panel asked for confirmation on every page, too often.', 'Password import from Chrome skipped 20 entries.', 'Feature request: reading list that syncs.',
    'სინქრონიზაცია ნელა მუშაობს.', 'Не работает автозаполнение на сайте банка.', 'Where can I change the search engine to DuckDuckGo?', 'Memory use is much lower than Chrome, nice.'];
  var feedback = [];
  for (i = 0; i < 46; i++) {
    var t = pick(FB_TEXT), st = wpick([['new', 5], ['in_progress', 2], ['done', 4]]);
    feedback.push({ id: 'fb_' + (i + 1), at: iso(NOW - Math.pow(rnd(), 1.4) * 40 * DAY), text: t, version: wpick(VERSIONS), platform: wpick(PLATFORMS), lang: /[ა-ჰ]/.test(t) ? 'ka' : /[а-я]/i.test(t) ? 'ru' : 'en',
      email: rnd() < 0.45 ? pick(FIRST) + '@' + pick(DOMS) : null, status: st, reply: st === 'done' ? 'Thanks for the report. This is fixed in 1.4.2.' : '' });
  }
  feedback.sort(function (a, b) { return a.at < b.at ? 1 : -1; });
  var canned = [
    { id: 'c_1', title: 'Fixed in the latest version', body: 'Thanks for the report. This is fixed in the latest version. Open the menu, then About, to update.' },
    { id: 'c_2', title: 'Sync token expired', body: 'Please sign out of sync and sign in again from Settings, then Sync. Your data stays encrypted and is not lost.' },
    { id: 'c_3', title: 'Feature request noted', body: 'Thanks for the idea. We added it to our list and will tell you when it ships.' },
    { id: 'c_4', title: 'Broken site with ad blocker', body: 'Thanks. Click the shield icon and turn off blocking for this site while we fix the filter.' }
  ];
  var siteContent = { banner: '', trends_note: 'Counts come from browsers that opted in. Sites need at least 5 reports to show publicly.', faq_extra: 'Q: Does Light Browser sell data?\nA: No. Synced data is end to end encrypted and trends are aggregate counts only.' };

  // ---------- server ----------
  var maintenance = { on: false, message: '' };
  var LOG_MSGS = [['info', 'sync push ok items=12 bytes=8412'], ['info', 'sync pull ok items=3'], ['debug', 'refresh token rotated'], ['info', 'stats ingest batch=40 accepted=38 dropped_sensitive=2'],
    ['warn', 'rate limit hit route=/v1/auth/login'], ['info', 'GET /v1/featured 200 4ms'], ['info', 'GET /v1/filters/adblock.txt 304 1ms'], ['error', 'smtp not configured, email send skipped'],
    ['warn', 'slow query 412ms table=site_stats'], ['info', 'backup uploaded size=184MB'], ['debug', 'cache miss releases, fetching GitHub'], ['info', 'admin login ok role=owner'], ['error', 'sync push rejected: payload too large']];
  var logs = [];
  for (i = 0; i < 1200; i++) { var lm = pick(LOG_MSGS); logs.push({ at: iso(NOW - (1200 - i) * ri(2, 9) * 1000), level: lm[0], msg: lm[1] }); }
  var latency = [];
  for (i = 95; i >= 0; i--) { var p50 = Math.round(14 + rnd() * 9 + (i > 40 && i < 46 ? 30 : 0)); latency.push({ t: iso(NOW - i * 15 * 60000), p50: p50, p95: Math.round(p50 * (2.6 + rnd() * 1.6)) }); }

  // ---------- helpers ----------
  function page(list, P) { var off = +P.get('offset') || 0, lim = Math.min(200, +P.get('limit') || 50); return { items: clone(list.slice(off, off + lim)), total: list.length }; }
  function sortBy(list, key, dir) {
    var d = dir === 'asc' ? 1 : -1;
    return list.slice().sort(function (a, b) { var x = a[key], y = b[key]; if (x == null) return 1; if (y == null) return -1; return (typeof x === 'number' ? x - y : String(x).localeCompare(String(y))) * d; });
  }
  function needRole(min) {
    var R = { viewer: 0, moderator: 1, admin: 2, owner: 3 };
    if (!me || R[me.role] < R[min]) throw err(403, 'Your role cannot do this.');
  }
  function token(role) { var h = btoa(JSON.stringify({ alg: 'none', typ: 'JWT' })), p = btoa(JSON.stringify({ sub: 'a_1', role: role, exp: Math.floor(Date.now() / 1000) + 1800 })); return h + '.' + p + '.mock'; }
  function session(email, role) {
    var a = ADMINS.filter(function (x) { return x.role === role; })[0] || ADMINS[0];
    me = { id: a.id, email: email || a.email, role: role };
    return { access: token(role), refresh: 'mock-refresh.' + role + '.' + encodeURIComponent(me.email), admin: clone(me) };
  }
  function roleFromEmail(e) { e = String(e || '').toLowerCase(); return /^viewer/.test(e) ? 'viewer' : /^mod/.test(e) ? 'moderator' : /^admin/.test(e) ? 'admin' : 'owner'; }
  function trendsOverview(range) {
    var n = rangeDays(range), f = n / 30;
    var vis = sites.slice();          // admin trends: hidden and adult sites included, no k-anonymity
    var rows = vis.map(function (s) { return { host: s.host, title: s.title, category: s.category, reports: Math.round(s.reports * f), first_seen: s.first_seen, growth: s.growth, geo: s.geo }; }).sort(function (a, b) { return b.reports - a.reports; });
    var cats = {}, cc = {};
    rows.forEach(function (r) {
      var c = cats[r.category || 'other'] || (cats[r.category || 'other'] = { category: r.category || 'other', reports: 0, sites: 0 }); c.reports += r.reports; c.sites++;
      Object.keys(r.geo).forEach(function (k) { cc[k] = (cc[k] || 0) + r.reports * r.geo[k]; });
    });
    cc.KZ = (cc.KZ || 0) + 2400 * f; cc.PL = (cc.PL || 0) + 1900 * f; cc.IL = (cc.IL || 0) + 1300 * f; cc.GB = (cc.GB || 0) + 1600 * f;
    var countries = Object.keys(cc).map(function (k) { return { country: k, reports: Math.round(cc[k]) }; }).sort(function (a, b) { return b.reports - a.reports; });
    var dd = daily.slice(NDAYS - n).map(function (d) { return { day: d.day, reports: Math.round(d.active * 9.5), new_sites: Math.round(d.signups / 4 + rnd() * 3) }; });
    var first = dd[0].day;
    function pub(x) { return { host: x.host, title: x.title, category: x.category, reports: x.reports, first_seen: x.first_seen, growth: x.growth }; }
    return {
      range: range, generated_at: iso(Date.now()),
      totals: { sites: rows.length + 1800, reports: dd.reduce(function (s, x) { return s + x.reports; }, 0), new_sites: dd.reduce(function (s, x) { return s + x.new_sites; }, 0), countries: countries.length + 31 },
      daily: dd, top_sites: rows.slice(0, 50).map(pub), categories: Object.keys(cats).map(function (k) { return cats[k]; }).sort(function (a, b) { return b.reports - a.reports; }),
      countries: countries, trending: rows.filter(function (x) { return x.growth > 1.1; }).sort(function (a, b) { return b.growth - a.growth; }).slice(0, 10).map(pub),
      newest: rows.filter(function (x) { return x.first_seen >= first; }).sort(function (a, b) { return a.first_seen < b.first_seen ? 1 : -1; }).slice(0, 10).map(pub)
    };
  }
  function csv(rows) {
    if (!rows.length) return '';
    var keys = Object.keys(rows[0]);
    function q(v) { v = v == null ? '' : String(v); return /[",\n]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v; }
    return keys.join(',') + '\n' + rows.map(function (r) { return keys.map(function (k) { return q(r[k]); }).join(','); }).join('\n') + '\n';
  }

  // ---------- router ----------
  function route(method, path, body) {
    var u = new URL(path, 'https://mock.invalid'), P = u.searchParams, p = u.pathname, m;
    if (NOAPI) throw err(503, 'admin API not configured (ADMIN_JWT_SECRET)');
    body = body || {};
    // auth
    if (p === '/auth/login' && method === 'POST') {
      if (!body.email || !body.password) throw err(400, 'Email and password are required.');
      return { mfa_required: true, mfa_token: 'mfa.' + btoa(body.email) };
    }
    if (p === '/auth/mfa' && method === 'POST') {
      if (!/^\d{6}$/.test(body.code || '')) throw err(401, 'Wrong code.');
      var email = ''; try { email = atob(String(body.mfa_token).slice(4)); } catch (e) { email = 'owner@lightbrowser.net'; }
      return session(email, roleFromEmail(email));
    }
    if (p === '/auth/refresh' && method === 'POST') {
      var mm = String(body.refresh || '').match(/^mock-refresh\.(\w+)\.(.*)$/);
      if (!mm) throw err(401, 'Session ended.');
      return session(decodeURIComponent(mm[2]), mm[1]);
    }
    if (p === '/auth/logout') { me = null; return { ok: true }; }
    if (p === '/auth/setup' && method === 'POST') {
      if (!body.setup_token || body.setup_token.length < 6) throw err(401, 'invalid credentials');
      var linked = /^linked/i.test(body.email || '') || users.some(function (u) { return u.email === String(body.email || '').toLowerCase(); });
      if (!linked && (typeof body.password !== 'string' || body.password.length < 12 || body.password.length > 256)) throw err(400, 'password must be 12-256 chars');
      var secret = 'JBSWY3DPEHPK3PXP' + 'MOCKSECRETABCDEF'.slice(0, 16);
      return { totp_secret_base32: secret, totp_uri: 'otpauth://totp/Light%20Browser%20Admin:' + encodeURIComponent(body.email) + '?secret=' + secret + '&issuer=Light%20Browser%20Admin&algorithm=SHA1&digits=6&period=30', mfa_token: 'mfa.' + btoa(body.email), linked_account: linked };
    }
    if (!me) throw err(401, 'Your session has ended. Sign in again.');
    if (p === '/me') return Object.assign(clone(me), { last_login: iso(NOW - 3600e3) });

    // dashboard
    if (p === '/dashboard') {
      var n = rangeDays(P.get('range') || '30d'), dd = daily.slice(NDAYS - n);
      var tot = VERSIONS.reduce(function (s, v) { return s + v[1]; }, 0);
      return {
        users: { total: users.length, new: dd.reduce(function (s, x) { return s + x.signups; }, 0), active_1d: daily[NDAYS - 1].active, active_7d: Math.round(daily[NDAYS - 1].active * 1.9), active_30d: Math.min(users.length, Math.round(daily[NDAYS - 1].active * 2.8)) },
        daily: clone(dd),
        versions: VERSIONS.map(function (v) { return { version: v[0], users: Math.round(users.length * 2.2 * v[1] / tot) }; }),
        platforms: PLATFORMS.map(function (v) { return { platform: v[0], users: Math.round(users.length * 2.2 * v[1] / 100) }; }),
        server: { uptime_s: 1234567, p50_ms: 18, p95_ms: 61, error_rate: 0.0023, db_mb: 412, node: 'v22.11.0', commit: '9f3c2ab71e0d', migrations_ok: true },
        community: { reports: Math.round(dd.reduce(function (s, x) { return s + x.active; }, 0) * 9.5), new_sites: Math.round(n * 7.4), countries: 38 },
        alerts: [{ level: 'warn', text: 'Vulnerability report r_4 is past its due date.', since: iso(NOW - 2 * DAY) }, { level: 'info', text: 'Email is not configured. Set SMTP_URL to enable sending.', since: iso(NOW - 30 * DAY) }]
      };
    }
    // users
    if (p === '/users/retention') {
      var out = [];
      for (var w = 11; w >= 0; w--) {
        var size = ri(140, 320) + (11 - w) * 9;
        out.push({ week: dayStr(NOW - (w * 7 + 3) * DAY), size: size, d1: Math.round(size * (0.55 + rnd() * 0.12)), d7: w >= 1 ? Math.round(size * (0.36 + rnd() * 0.1)) : null, d30: w >= 5 ? Math.round(size * (0.22 + rnd() * 0.08)) : null });
      }
      return out;
    }
    if (p === '/users') {
      var q = (P.get('q') || '').toLowerCase();
      var list = q ? users.filter(function (x) { return x.email.indexOf(q) >= 0 || x.id.indexOf(q) >= 0; }) : users;
      list = sortBy(list, P.get('sort') === 'last_sync' ? 'last_sync' : 'created_at', P.get('dir') || 'desc');
      return page(list, P);
    }
    if ((m = p.match(/^\/users\/([^/]+)(\/[a-z-]+)?$/))) {
      var usr = users.filter(function (x) { return x.id === m[1]; })[0];
      if (!usr) throw err(404, 'User not found.');
      var det = detail(usr), act = m[2];
      if (!act && method === 'GET') return clone(det);
      if (!act && method === 'DELETE') {
        needRole('admin');
        if (String(body.confirm_email || '').toLowerCase() !== usr.email.toLowerCase()) throw err(400, 'The email does not match.');
        users.splice(users.indexOf(usr), 1); log('user.delete', usr.id, 'account deleted'); return { ok: true };
      }
      needRole('admin');
      if (act === '/lock' || act === '/unlock') { usr.locked = det.locked = act === '/lock'; log('user.' + act.slice(1), usr.id); return { ok: true }; }
      if (act === '/revoke-all') { det.devices = []; usr.devices = 0; log('user.revoke_all', usr.id); return { ok: true }; }
      if (act === '/revoke-device') { det.devices = det.devices.filter(function (d) { return d.id !== body.device_id; }); usr.devices = det.devices.length; log('user.revoke_device', usr.id, String(body.device_id)); return { ok: true }; }
      if (act === '/export') { log('user.export', usr.id, 'GDPR access request'); return { exported_at: iso(Date.now()), account: { id: det.id, email: det.email, created_at: det.created_at, last_sync: det.last_sync, locked: det.locked }, item_counts: det.counts, devices: det.devices, note: 'Encrypted item contents are not included. Nobody can read them.' }; }
    }
    // security
    if (p === '/security/events') { var tp = P.get('type'); return clone(events.filter(function (e) { return !tp || e.type === tp; }).slice(0, +P.get('limit') || 200)); }
    if (p === '/security/blocks') {
      if (method === 'GET') return clone(blocks);
      needRole('admin');
      var b = { id: 'b_' + Date.now(), cidr: body.cidr, reason: body.reason, until: body.until || null }; blocks.unshift(b); log('security.block', b.cidr, b.reason); return b;
    }
    if ((m = p.match(/^\/security\/blocks(?:\/(.+))?$/)) && method === 'DELETE') { needRole('admin'); var bid = m[1] || body.id; blocks = blocks.filter(function (x) { return String(x.id) !== String(bid); }); log('security.unblock', m[1]); return { ok: true }; }
    if (p === '/security/suspicious') return clone(suspicious);
    if (p === '/filter-reports' && method === 'GET') return { items: clone(filterReports) };
    if (p === '/audit') {
      var aq = (P.get('q') || '').toLowerCase();
      return page(aq ? audit.filter(function (a) { return (a.action + ' ' + a.target + ' ' + a.admin_email + ' ' + a.detail).toLowerCase().indexOf(aq) >= 0; }) : audit, P);
    }
    if (p === '/reports') {
      if (method === 'GET') return clone(reports);
      needRole('moderator');
      var sevDays = { critical: 7, high: 30, medium: 60, low: 90 }[body.severity] || 60, rcv = body.received_at ? new Date(body.received_at).getTime() : Date.now();
      var r = Object.assign({ id: 'r_' + Date.now(), status: 'new', notes: '' }, body, { due_at: body.due_at || iso(rcv + sevDays * DAY) }); reports.unshift(r); log('report.create', r.id, r.title); return r;
    }
    if ((m = p.match(/^\/reports\/(.+)$/)) && method === 'PATCH') { needRole('moderator'); reports.forEach(function (x) { if (x.id === m[1]) Object.assign(x, body); }); log('report.update', m[1], body.status); return { ok: true }; }
    // sites
    if (p === '/sites/review') return clone(sites.filter(function (s) { return s.status === 'review'; }).sort(function (a, b) { return (b.growth || 9) - (a.growth || 9); }).slice(0, 30));
    if (p === '/sites/merge' && method === 'POST') {
      needRole('moderator');
      var from = sites.filter(function (s) { return s.host === body.from; })[0], into = sites.filter(function (s) { return s.host === body.into; })[0];
      if (!from || !into) throw err(404, 'Both hosts must be in the pool.');
      into.reports += from.reports; sites.splice(sites.indexOf(from), 1); log('site.merge', body.from, 'into ' + body.into); return { ok: true };
    }
    if (p === '/sites') {
      var sq = (P.get('q') || '').toLowerCase(), cat = P.get('category'), sst = P.get('status') || 'all';
      var sl = sites.filter(function (s) { return (!sq || s.host.indexOf(sq) >= 0 || (s.title || '').toLowerCase().indexOf(sq) >= 0) && (!cat || s.category === cat) && (sst === 'all' || s.status === sst); });
      var sk = P.get('sort') || 'reports'; if (['reports', 'new', 'growth', 'host'].indexOf(sk) < 0) throw err(400, 'sort must be reports, new, growth or host');
      sl = sortBy(sl, { reports: 'reports', growth: 'growth', new: 'first_seen', host: 'host' }[sk], sk === 'host' ? 'asc' : 'desc');
      var pg = page(sl, P); pg.items.forEach(function (x) { delete x.geo; }); return pg;
    }
    if ((m = p.match(/^\/sites\/(.+)$/)) && method === 'PATCH') {
      needRole('moderator');
      var host = decodeURIComponent(m[1]);
      sites.forEach(function (s) { if (s.host === host) Object.keys(body).forEach(function (k) { if (k !== 'reason' && body[k] !== undefined) s[k] = body[k]; }); });
      log('site.update', host, (body.status || '') + (body.reason ? ' reason: ' + body.reason : '')); return { ok: true };
    }
    if (p === '/sensitive-domains' && method !== 'DELETE') {
      if (method === 'GET') return { items: clone(sensitive) };
      needRole('moderator');
      if (sensitive.some(function (s) { return s.pattern === body.pattern; })) throw err(409, 'This pattern is already in the list.', { field: 'pattern' });
      var sd = { id: Date.now(), pattern: body.pattern, reason: body.reason, created_at: iso(Date.now()) }; sensitive.push(sd); log('sensitive.add', body.pattern); return sd;
    }
    if (/^\/sensitive-domains(\/.*)?$/.test(p) && method === 'DELETE') {
      needRole('moderator');
      var sid = (p.split('/')[2] ? decodeURIComponent(p.split('/')[2]) : body.id);
      var before = sensitive.length;
      sensitive = sensitive.filter(function (s) { return sid != null ? String(s.id) !== String(sid) : s.pattern !== body.pattern; });
      if (before === sensitive.length) throw err(404, 'not found');
      log('sensitive.remove', String(sid || body.pattern)); return { ok: true };
    }
    if (p === '/categories') {
      if (method === 'GET') return { items: clone(categories) };
      needRole('moderator');
      if (!/^[a-z][a-z0-9_-]{1,23}$/.test(body.key || '') || body.key === 'other') throw err(400, 'key must be 2-24 chars [a-z0-9_-]', { field: 'key' });
      if (categories.some(function (c) { return c.key === body.key; })) throw err(409, 'This key already exists.', { field: 'key' });
      var nc = Object.assign({}, body, { builtin: false }); categories.push(nc); log('category.create', body.key); return nc;
    }
    if ((m = p.match(/^\/categories\/(.+)$/))) {
      needRole('moderator');
      var ck = decodeURIComponent(m[1]);
      if (method === 'PATCH') { categories.forEach(function (c) { if (c.key === ck) Object.assign(c, body, { key: ck }); }); log('category.update', ck); return { ok: true }; }
      if (method === 'DELETE') {
        var def = catDefaults.filter(function (c) { return c.key === ck; })[0];
        categories = def ? categories.map(function (c) { return c.key === ck ? clone(def) : c; }) : categories.filter(function (c) { return c.key !== ck; });
        log('category.delete', ck); return { ok: true };
      }
    }
    // trends
    if (p === '/trends/overview') return trendsOverview(P.get('range') || '30d');
    if ((m = p.match(/^\/trends\/country\/([A-Za-z]{2})$/))) {
      var c2 = m[1].toUpperCase(), ov = trendsOverview(P.get('range') || '30d');
      var top = ov.top_sites.map(function (s) { var g = (sites.filter(function (x) { return x.host === s.host; })[0] || {}).geo || {}; return Object.assign({}, s, { reports: Math.round(s.reports * (g[c2] || 0.01)) }); }).filter(function (s) { return s.reports > 0; }).sort(function (a, b) { return b.reports - a.reports; });
      var cm = {}; top.forEach(function (s) { var k = s.category || 'other'; cm[k] = (cm[k] || 0) + s.reports; });
      var crow = ov.countries.filter(function (x) { return x.country === c2; })[0];
      return { country: c2, reports: crow ? crow.reports : 0, top_sites: top.slice(0, 20), categories: Object.keys(cm).map(function (k) { return { category: k, reports: cm[k] }; }).sort(function (a, b) { return b.reports - a.reports; }) };
    }
    if (p === '/trends/sites') { var ts = trendsOverview(P.get('range') || '30d').top_sites; return { items: ts, total: ts.length }; }
    if (p === '/export') {
      var what = P.get('what'), rg = P.get('range') || '30d', fmt = P.get('format') || 'csv', rows;
      var ovx = trendsOverview(rg), nn = rangeDays(rg);
      if (what === 'sites') rows = ovx.top_sites;
      else if (what === 'countries') rows = ovx.countries;
      else if (what === 'daily') rows = ovx.daily;
      else if (what === 'users_daily') rows = daily.slice(NDAYS - nn);
      else throw err(400, 'Unknown export.');
      log('export', what, rg + ' ' + fmt);
      return fmt === 'json' ? { body: JSON.stringify({ what: what, range: rg, items: rows }, null, 2), type: 'application/json' } : { body: csv(rows), type: 'text/csv' };
    }
    // recommendations
    if (p === '/featured') {
      if (method === 'GET') return clone(featured);
      needRole('admin');
      var fe = Object.assign({ id: 'f_' + Date.now() }, body); featured.push(fe); log('featured.create', fe.host); return fe;
    }
    if ((m = p.match(/^\/featured\/(.+)$/))) {
      needRole('admin');
      if (method === 'PATCH') {
        var item = featured.filter(function (x) { return x.id === m[1]; })[0];
        if (item && body.position != null && body.position !== item.position) {
          var other = featured.filter(function (x) { return x.position === body.position; })[0];
          if (other) other.position = item.position;
        }
        if (item) Object.assign(item, body);
        log('featured.update', m[1], Object.keys(body).join(',')); return { ok: true };
      }
      if (method === 'DELETE') { featured = featured.filter(function (x) { return x.id !== m[1]; }); log('featured.delete', m[1]); return { ok: true }; }
    }
    if (p === '/newtab-defaults') { if (method === 'GET') return clone(newtab); needRole('admin'); newtab = clone(body); log('newtab.save', 'defaults'); return { ok: true }; }
    // filters
    if (p === '/filters') {
      var cur = filterVersions[filterVersions.length - 1];
      if (method === 'GET') {
        var ver = +P.get('version');
        if (ver) { var fv = filterVersions.filter(function (x) { return x.version === ver; })[0]; if (!fv) throw err(404, 'No such version.'); return { text: fv.text, version: fv.version }; }
        return { text: cur.text, version: cur.version, history: filterHistory() };
      }
      if (method === 'PUT') {
        needRole('admin');
        if (typeof body.text !== 'string' || !body.text.trim()) throw err(422, 'The list is empty.');
        filterVersions.push({ version: cur.version + 1, at: iso(Date.now()), admin: me.email, text: body.text }); log('filters.save', 'filters', 'version ' + (cur.version + 1));
        return { version: cur.version + 1 };
      }
    }
    if (p === '/filters/rollback' && method === 'POST') {
      needRole('admin');
      var src = filterVersions.filter(function (x) { return x.version === body.version; })[0];
      if (!src) throw err(404, 'No such version.');
      var nv = filterVersions[filterVersions.length - 1].version + 1;
      filterVersions.push({ version: nv, at: iso(Date.now()), admin: me.email, text: src.text }); log('filters.rollback', 'filters', 'to version ' + body.version); return { version: nv };
    }
    if (p === '/filter-reports') return clone(filterReports);
    if ((m = p.match(/^\/filter-reports\/(.+)$/)) && method === 'PATCH') { needRole('moderator'); filterReports.forEach(function (x) { if (x.id === m[1]) Object.assign(x, body); }); return { ok: true }; }
    // releases
    if (p === '/releases') { var rl = releases.map(function (x) { return Object.assign(clone(x), { downloads: x.assets.reduce(function (t, a) { return t + a.download_count; }, 0) }); }); return { fetched_at: iso(Date.now()), total_downloads: rl.reduce(function (t, x) { return t + x.downloads; }, 0), items: rl }; }
    if (p === '/update-policy') { if (method === 'GET') return clone(updatePolicy); needRole('admin'); updatePolicy = clone(body); log('update_policy.save', 'channels'); return { ok: true }; }
    // announcements
    if (p === '/announcements') {
      if (method === 'GET') return clone(announcements);
      needRole('admin');
      var an = Object.assign({ id: 'ann_' + Date.now() }, body); announcements.unshift(an); log('announcement.create', an.id); return an;
    }
    if ((m = p.match(/^\/announcements\/(.+)$/))) {
      needRole('admin');
      if (method === 'PATCH') { announcements.forEach(function (x) { if (x.id === m[1]) Object.assign(x, body); }); log('announcement.update', m[1]); return { ok: true }; }
      if (method === 'DELETE') { announcements = announcements.filter(function (x) { return x.id !== m[1]; }); log('announcement.delete', m[1]); return { ok: true }; }
    }
    if (p === '/email/send' && method === 'POST') {
      needRole('admin');
      if (!SMTP) throw err(501, 'not configured', { detail: 'set SMTP_URL to enable email' });
      var segN = { all: users.length, active_7d: 3270, active_30d: 4819, inactive_30d: users.length - 4819 }[body.segment || 'all'];
      if (segN == null) throw err(400, 'segment must be one of all, active_7d, active_30d, inactive_30d');
      log('email.send', body.segment, body.subject); return { queued: segN, segment: body.segment || 'all' };
    }
    // AI
    if (p === '/ai/stats') {
      var an2 = rangeDays(P.get('range') || '30d'), ad = aiDaily.slice(NDAYS - an2);
      return { daily: clone(ad), totals: { sessions: ad.reduce(function (s, x) { return s + x.sessions; }, 0), mcp_connects: ad.reduce(function (s, x) { return s + x.mcp_connects; }, 0) } };
    }
    if (p === '/ai/defaults') { if (method === 'GET') return clone(aiDefaults); needRole('admin'); aiDefaults = clone(body); log('ai.defaults', 'defaults'); return { ok: true }; }
    // feedback
    if (p === '/feedback') return { items: clone(feedback.slice(0, +P.get('limit') || 100)), total: feedback.length };
    if ((m = p.match(/^\/feedback\/(.+)$/)) && method === 'PATCH') { needRole('moderator'); feedback.forEach(function (x) { if (x.id === m[1]) Object.assign(x, body); }); log('feedback.update', m[1], body.status); return { ok: true }; }
    if (p === '/canned-replies') {
      if (method === 'GET') return clone(canned);
      needRole('moderator');
      if (!body.title || !body.body) throw err(400, 'title and body required');
      var cr = { id: 'c_' + Date.now(), title: body.title, body: body.body, created_at: iso(Date.now()) }; canned.push(cr); return cr;
    }
    if ((m = p.match(/^\/canned-replies\/(.+)$/)) && method === 'DELETE') { needRole('moderator'); canned = canned.filter(function (x) { return x.id !== m[1] && x.id !== body.id; }); return { ok: true }; }
    if (p === '/site-content') { if (method === 'GET') return clone(siteContent); needRole('admin'); siteContent = clone(body); log('site_content.save', 'site'); return { ok: true }; }
    // server
    if (p === '/server/status') {
      return {
        uptime: 1234567, memory: { rss_mb: 182, heap_used_mb: 96, heap_total_mb: 128, system_free_mb: 1210, system_total_mb: 3916 }, cpu: { user_s: 5123.4, system_s: 911.2, load: [0.31, 0.27, 0.22], cores: 4 },
        requests: { requests: 48211, p50_ms: 18, p95_ms: 61, error_rate: 0.0023 },
        db: { size_mb: 412, tables: [['site_stats_daily', 1840211, 196.4], ['sync_items', 912455, 141.2], ['users', users.length, 0.6], ['refresh_tokens', 4210, 1.9], ['audit_log', audit.length, 0.4], ['security_events', 18230, 4.8], ['sites', sites.length, 0.3], ['feedback', feedback.length, 0.1], ['filters_versions', filterVersions.length, 0.2], ['announcements', announcements.length, 0.01], ['admins', ADMINS.length, 0.01], ['schema_migrations', 14, 0.01]].map(function (t) { return { name: t[0], rows: t[1], mb: t[2] }; }) },
        backups: { last_at: null, note: 'Database backups are handled by the hosting provider, not by this API.' },
        migrations: ['001_init.sql', '002_sync_items.sql', '003_refresh_tokens.sql', '004_site_stats.sql', '005_sensitive_domains.sql', '006_feedback.sql', '007_filters.sql', '008_announcements.sql', '009_admins.sql', '010_audit_log.sql', '011_security_events.sql', '012_featured.sql', '013_update_policy.sql', '014_ai_counters.sql']
          .map(function (f) { return { file: f, applied: true }; }),
        env: { node: 'v22.11.0', commit: '9f3c2ab71e0d4c1b' }, maintenance: clone(maintenance)
      };
    }
    if (p === '/server/logs') {
      var lq = (P.get('q') || '').toLowerCase(), lvl = P.get('level'), lim = Math.min(1000, +P.get('limit') || 200);
      var ll = logs.filter(function (l) { return (!lvl || l.level === lvl) && (!lq || l.msg.toLowerCase().indexOf(lq) >= 0); });
      return clone(ll.slice(-lim));
    }
    if (p === '/server/maintenance' && method === 'PUT') { needRole('admin'); maintenance = { on: !!body.on, message: body.message || '' }; log('maintenance', maintenance.on ? 'on' : 'off', maintenance.message); return { ok: true }; }
    // admins
    if (p === '/admins' && method === 'GET') { needRole('owner'); return { items: clone(ADMINS) }; }
    if ((p === '/admins' || p === '/admins/invite') && method === 'POST') {
      needRole('owner');
      var em = String(body.email || '').toLowerCase();
      if (ADMINS.some(function (a) { return a.email === em && a.mfa_enrolled; })) throw err(409, 'admin already exists', { field: 'email' });
      var lnk = users.some(function (u) { return u.email === em; });
      ADMINS = ADMINS.filter(function (a) { return a.email !== em; });
      ADMINS.push({ id: Date.now(), email: em, role: body.role, created_at: iso(Date.now()), last_login: null, mfa_enrolled: false, linked_account: lnk });
      log('admin.invite', em, 'role ' + body.role);
      return { email: em, role: body.role, invite_token: hex(32), expires_at: iso(Date.now() + 72 * 3600e3), linked_account: lnk };
    }
    if ((m = p.match(/^\/admins\/(.+)$/))) {
      needRole('owner');
      var adm = ADMINS.filter(function (a) { return String(a.id) === m[1]; })[0];
      if (!adm) throw err(404, 'not found');
      if (method === 'PATCH') {
        var outA = {};
        if (body.role) { adm.role = body.role; log('admin.role', m[1], body.role); }
        if (body.reset_mfa) {
          if (me && adm.email === me.email) throw err(409, 'cannot reset your own MFA');
          adm.mfa_enrolled = false; log('admin.reset_mfa', adm.email);
          outA = { invite_token: hex(32), expires_at: iso(Date.now() + 72 * 3600e3) };
        }
        return Object.assign(clone(adm), outA);
      }
      if (method === 'DELETE') { ADMINS = ADMINS.filter(function (a) { return String(a.id) !== m[1]; }); log('admin.remove', m[1]); return { ok: true }; }
    }
    throw err(404, 'The mock has no answer for ' + method + ' ' + p + '.');
  }

  window.LBMock = {
    request: function (method, path, body) {
      return new Promise(function (resolve, reject) {
        setTimeout(function () {
          try { resolve(route(method, path, body)); } catch (e) { reject(e && e.status ? e : { status: 500, message: String(e && e.message || e) }); }
        }, 180 + Math.floor(Math.random() * 260));
      });
    },
    demoSession: function (role) {
      if (NOAPI) return Promise.reject(err(503, 'admin API not configured (ADMIN_JWT_SECRET)'));
      role = { viewer: 1, moderator: 1, admin: 1, owner: 1 }[role] ? role : 'owner';
      var a = ADMINS.filter(function (x) { return x.role === role; })[0] || ADMINS[0];
      return Promise.resolve(session(a.email, role));
    }
  };
})();
