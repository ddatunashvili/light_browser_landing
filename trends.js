// Trends page (/trends/): community statistics from the stats API, drawn in the browser
// with the same chart classes as tools/site/charts.py. Every string from the API reaches
// the page through textContent or setAttribute, never through innerHTML.
// /trends/?mock=1 reads /data/trends-mock.json instead of the API (local checks only).
(function () {
  'use strict';
  var root = document.getElementById('trends');
  var cfg = document.getElementById('trends-i18n');
  if (!root || !cfg) return;
  var U = JSON.parse(cfg.textContent);
  var lang = (document.documentElement.lang || 'en').slice(0, 2);
  var LOC = { en: 'en-US', ka: 'ka-GE', ru: 'ru-RU' }[lang] || 'en-US';
  var API = root.getAttribute('data-api');
  var MOCK = /(?:^|[?&])mock=1(?:&|$)/.test(location.search.slice(1));
  var TTL = 5 * 60 * 1000;
  var NS = 'http://www.w3.org/2000/svg';
  var state = { range: '30d', q: '', category: '', country: '', detail: '' };
  var overview = null;
  var seq = { ov: 0, sites: 0, det: 0 };

  // ---------- DOM helpers (no innerHTML anywhere) ----------
  function $(id) { return document.getElementById(id); }
  function attrs(n, a) {
    if (!a) return;
    Object.keys(a).forEach(function (k) {
      var v = a[k];
      if (v == null || v === false) return;
      if (k === 'text') n.textContent = v;
      else if (k.slice(0, 2) === 'on' && typeof v === 'function') n.addEventListener(k.slice(2), v);
      else n.setAttribute(k, v === true ? '' : String(v));
    });
  }
  function add(n, kids) {
    if (kids == null) return;
    (Array.isArray(kids) ? kids : [kids]).forEach(function (c) {
      if (c == null || c === false) return;
      n.appendChild(typeof c === 'object' ? c : document.createTextNode(String(c)));
    });
  }
  function el(tag, a, kids) { var n = document.createElement(tag); attrs(n, a); add(n, kids); return n; }
  function sv(tag, a, kids) { var n = document.createElementNS(NS, tag); attrs(n, a); add(n, kids); return n; }
  function clear(n) { while (n.firstChild) n.removeChild(n.firstChild); return n; }
  function fill(id, kids) { var n = clear($(id)); add(n, kids); return n; }
  function arr(v) { return Array.isArray(v) ? v : []; }
  function num(v) { v = Number(v); return isFinite(v) ? v : 0; }

  // ---------- words and numbers ----------
  var NF = new Intl.NumberFormat(LOC);
  var NF1 = new Intl.NumberFormat(LOC, { maximumFractionDigits: 1 });
  var NFC; try { NFC = new Intl.NumberFormat(LOC, { notation: 'compact', maximumFractionDigits: 1 }); } catch (e) { NFC = NF; }
  function nf(v) { return NF.format(Math.round(num(v))); }
  function axis(v) { return v >= 10000 ? NFC.format(v) : NF.format(v); }
  function fmt(s, o) { return String(s).replace(/\{(\w+)\}/g, function (m, k) { return o[k] != null ? o[k] : m; }); }
  function plural(forms, n) {
    var i = 0;
    if (forms.length === 2) i = n === 1 ? 0 : 1;
    else if (forms.length === 3) { var k = Math.abs(n) % 100, d = k % 10; i = (k > 10 && k < 20) ? 2 : d === 1 ? 0 : (d >= 2 && d <= 4) ? 1 : 2; }
    return forms[i].replace('{n}', nf(n));
  }
  var KA_M = ['იან', 'თებ', 'მარ', 'აპრ', 'მაი', 'ივნ', 'ივლ', 'აგვ', 'სექ', 'ოქტ', 'ნოე', 'დეკ'];
  function pday(s) { var p = String(s || '').split('-'); return new Date(Date.UTC(+p[0], +p[1] - 1, +p[2] || 1)); }
  function fday(s, year) {   // "YYYY-MM-DD", a UTC day
    var d = pday(s);
    if (isNaN(d)) return String(s || '');
    if (lang === 'ka') return d.getUTCDate() + ' ' + KA_M[d.getUTCMonth()] + '.' + (year ? ' ' + d.getUTCFullYear() : '');
    var o = { day: 'numeric', month: 'short', timeZone: 'UTC' };
    if (year) o.year = 'numeric';
    try { return d.toLocaleDateString(LOC, o); } catch (e) { return String(s); }
  }
  var DN = null; try { DN = new Intl.DisplayNames([LOC], { type: 'region' }); } catch (e) {}
  function cc2(v) { v = String(v || '').toUpperCase(); return /^[A-Z]{2}$/.test(v) ? v : ''; }
  function cname(v) {
    var c = cc2(v);
    if (!c || c === 'ZZ') return U.unknown;
    if (U.countries && Object.prototype.hasOwnProperty.call(U.countries, c)) return U.countries[c];
    try { var n = DN && DN.of(c); if (n && n !== c) return n; } catch (e) {}
    return c;
  }
  function catName(c) { return Object.prototype.hasOwnProperty.call(U.cats, c) ? U.cats[c] : String(c || U.cats.other); }
  function goodHost(h) { return /^(?=.{1,253}$)[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?)+$/i.test(String(h || '')); }

  // ---------- data ----------
  function qs(o) {
    var p = [];
    Object.keys(o).forEach(function (k) { if (o[k] !== '' && o[k] != null) p.push(encodeURIComponent(k) + '=' + encodeURIComponent(o[k])); });
    return p.length ? '?' + p.join('&') : '';
  }
  function getJson(path) {
    if (MOCK) return mockApi(path);
    var key = 'lb-trends:' + path, hit = null;
    try { hit = JSON.parse(sessionStorage.getItem(key) || 'null'); } catch (e) {}
    if (hit && Date.now() - hit.t < TTL && hit.d) return Promise.resolve(hit.d);
    var ctl = window.AbortController ? new AbortController() : null;
    var timer = ctl ? setTimeout(function () { ctl.abort(); }, 10000) : 0;
    return fetch(API + path, { signal: ctl ? ctl.signal : undefined, headers: { Accept: 'application/json' }, credentials: 'omit' })
      .then(function (r) {
        clearTimeout(timer);
        if (!r.ok) { var e = new Error('HTTP ' + r.status); e.status = r.status; throw e; }
        return r.json();
      })
      .then(function (d) {
        if (!d || typeof d !== 'object') throw new Error('bad response');
        try { sessionStorage.setItem(key, JSON.stringify({ t: Date.now(), d: d })); } catch (e) {}
        return d;
      }, function (e) { clearTimeout(timer); throw e; });
  }

  // ---------- mock API (?mock=1 only): same response shapes as the real endpoints ----------
  var mockData = null;
  function mockApi(path) {
    var p = mockData ? Promise.resolve(mockData)
      : fetch(root.getAttribute('data-mock')).then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
          .then(function (d) { mockData = d; return d; });
    return p.then(function (D) { return new Promise(function (res) { setTimeout(function () { res(mockRoute(D, path)); }, 300); }); });
  }
  function mockRoute(D, path) {
    var u = new URL(path, 'https://mock.invalid'), P = u.searchParams;
    var N = D.days.length, len = Math.min(N, { '7d': 7, '30d': 30, '90d': 90, '365d': 365 }[P.get('range') || '30d'] || N);
    var a = N - len, b = N, hasPrev = a - len >= 0;
    function sum(xs, i, j) { var s = 0; for (var k = Math.max(0, i); k < j; k++) s += xs[k] || 0; return s; }
    var sites = D.sites.map(function (s) {
      var r = sum(s.daily, a, b), prev = hasPrev ? sum(s.daily, a - len, a) : 0;
      return { host: s.host, title: s.title, category: s.category, tags: s.tags, first_seen: s.first_seen, reports: r,
               growth: prev >= 5 ? Math.round(r / prev * 100) / 100 : null, geo: s.geo };
    });
    var vis = sites.filter(function (x) { return x.reports >= 5; });
    function pub(x, r) { return { host: x.host, title: x.title, category: x.category, reports: r == null ? x.reports : r, first_seen: x.first_seen, growth: x.growth }; }
    function cats(list) {
      var m = {};
      list.forEach(function (x) { var c = m[x.category] || (m[x.category] = { category: x.category, reports: 0, sites: 0 }); c.reports += x.reports; c.sites++; });
      return Object.keys(m).map(function (k) { return m[k]; }).sort(function (x, y) { return y.reports - x.reports; });
    }
    var tailR = 0, tailNew = 0;
    for (var i = a; i < b; i++) { tailR += D.tail[i].reports; tailNew += D.tail[i].new_sites; }
    var cc = {};
    sites.forEach(function (s) { Object.keys(s.geo).forEach(function (c) { cc[c] = (cc[c] || 0) + s.reports * s.geo[c]; }); });
    Object.keys(D.tail_geo).forEach(function (c) { cc[c] = (cc[c] || 0) + tailR * D.tail_geo[c]; });
    var countries = Object.keys(cc).map(function (c) { return { country: c, reports: Math.round(cc[c]) }; })
      .filter(function (x) { return x.reports >= 10; }).sort(function (x, y) { return y.reports - x.reports; });
    var byReports = function (x, y) { return y.reports - x.reports; };

    if (u.pathname === '/v1/stats/overview') {
      var daily = [];
      for (i = a; i < b; i++) {
        var day = D.days[i], rep = D.tail[i].reports, nw = D.tail[i].new_sites;
        D.sites.forEach(function (s) { rep += s.daily[i]; if (s.first_seen === day) nw++; });
        daily.push({ day: day, reports: rep, new_sites: nw });
      }
      var first = D.days[a];
      return {
        range: P.get('range') || '30d', generated_at: new Date().toISOString(),
        totals: { sites: vis.length + tailNew + Math.round(D.tail_sites_before * Math.min(1, len / 45)),
                  reports: daily.reduce(function (s, d) { return s + d.reports; }, 0),
                  new_sites: daily.reduce(function (s, d) { return s + d.new_sites; }, 0),
                  countries: countries.filter(function (c) { return c.country !== 'ZZ'; }).length },
        daily: daily,
        top_sites: vis.slice().sort(byReports).slice(0, 20).map(function (x) { return pub(x); }),
        categories: cats(vis), countries: countries,
        trending: vis.filter(function (x) { return x.growth > 1; }).sort(function (x, y) { return y.growth - x.growth; }).slice(0, 10).map(function (x) { return pub(x); }),
        newest: vis.filter(function (x) { return x.first_seen >= first; }).sort(function (x, y) { return x.first_seen < y.first_seen ? 1 : -1; }).slice(0, 10).map(function (x) { return pub(x); })
      };
    }
    if (u.pathname === '/v1/stats/sites') {
      var q = (P.get('q') || '').toLowerCase(), cat = P.get('category') || '', ctry = cc2(P.get('country'));
      var list = vis.map(function (x) { return ctry ? pub(x, Math.round(x.reports * (x.geo[ctry] || 0))) : pub(x); })
        .filter(function (x, k) {
          var s = vis[k];
          return x.reports >= 5 && (!cat || s.category === cat) &&
            (!q || s.host.indexOf(q) >= 0 || s.title.toLowerCase().indexOf(q) >= 0 || s.tags.indexOf(q) >= 0);
        });
      var sort = P.get('sort');
      list.sort(sort === 'new' ? function (x, y) { return x.first_seen < y.first_seen ? 1 : -1; }
        : sort === 'trending' ? function (x, y) { return (y.growth || 0) - (x.growth || 0); } : byReports);
      var off = +P.get('offset') || 0, lim = Math.min(100, +P.get('limit') || 50);
      return { items: list.slice(off, off + lim), total: list.length };
    }
    var m = u.pathname.match(/^\/v1\/stats\/country\/([A-Za-z]{2})$/);
    if (m) {
      var c = m[1].toUpperCase();
      var hit = countries.filter(function (x) { return x.country === c; })[0];
      var top = vis.map(function (x) { var r = Math.round(x.reports * (x.geo[c] || 0)); return { s: x, r: r }; })
        .filter(function (x) { return x.r >= 5; }).sort(function (x, y) { return y.r - x.r; });
      return { country: c, reports: hit ? hit.reports : 0, top_sites: top.slice(0, 20).map(function (x) { return pub(x.s, x.r); }),
               categories: cats(top.map(function (x) { return pub(x.s, x.r); })) };
    }
    var err = new Error('HTTP 404'); err.status = 404; throw err;
  }

  // ---------- charts (classes match charts.py / charts.css) ----------
  function niceMax(v) {
    v = Math.max(3, v);
    var mag = Math.pow(10, Math.floor(Math.log(v) / Math.LN10));
    var ms = [mag / 10, mag / 5, mag / 4, mag / 2, mag, mag * 2, mag * 2.5, mag * 5, mag * 10], st = [1, 2, 2.5, 5];
    for (var i = 0; i < ms.length; i++) for (var j = 0; j < st.length; j++) {
      var step = st[j] * ms[i];
      if (step < 1) continue;   // counts: whole-number gridlines only
      var n = Math.ceil(v / step - 1e-9);
      if (n >= 3 && n <= 5) return [n * step, step];
    }
    return [v, v / 4];
  }

  function lineSvg(title, days, vals, color, forms, W, size) {
    var H = W >= 400 ? 250 : 220, L = W >= 400 ? 50 : 42, R = 12, T = 12, B = 32;
    var nm = niceMax(Math.max.apply(null, vals.concat([0]))), ymax = nm[0], step = nm[1];
    var pw = W - L - R, ph = H - T - B, n = vals.length;
    function X(i) { return L + (n > 1 ? pw * i / (n - 1) : pw / 2); }
    function Y(v) { return T + ph - ph * v / ymax; }
    var s = sv('svg', { viewBox: '0 0 ' + W + ' ' + H, class: 'chart ' + size, role: 'img', 'aria-label': title });
    for (var t = 0; t <= ymax + 1e-9; t += step) {
      var y = Y(t).toFixed(1);
      add(s, [sv('line', { x1: L, x2: W - R, y1: y, y2: y, class: 'g' }), sv('text', { x: L - 8, y: (+y + 4).toFixed(1), class: 'yt', text: axis(t) })]);
    }
    add(s, sv('line', { x1: L, x2: W - R, y1: T + ph, y2: T + ph, class: 'ax' }));
    var ticks = Math.min(n, W >= 400 ? 5 : 3);
    for (var k = 0; k < ticks; k++) {
      var i = ticks > 1 ? Math.round(k * (n - 1) / (ticks - 1)) : 0;
      var anchor = k === 0 && ticks > 1 ? 'start' : k === ticks - 1 && ticks > 1 ? 'end' : 'middle';
      add(s, sv('text', { x: X(i).toFixed(1), y: H - B + 20, class: 'xt', style: 'text-anchor:' + anchor, text: fday(days[i]) }));
    }
    if (n) {
      var pts = vals.map(function (v, i) { return X(i).toFixed(1) + ',' + Y(v).toFixed(1); });
      add(s, sv('path', { d: 'M' + X(0).toFixed(1) + ',' + Y(0).toFixed(1) + 'L' + pts.join('L') + 'L' + X(n - 1).toFixed(1) + ',' + Y(0).toFixed(1) + 'Z', class: 'tr-area', fill: color }));
      add(s, sv('polyline', { points: pts.join(' '), fill: 'none', stroke: color, class: 'ln me' }));
      var cw = n > 1 ? pw / (n - 1) : pw;
      vals.forEach(function (v, i) {
        var tip = fday(days[i], true) + ': ' + plural(forms, v);
        add(s, sv('g', { class: 'tr-col', 'data-tip': tip }, [
          sv('rect', { x: (X(i) - cw / 2).toFixed(1), y: T, width: Math.max(1, cw).toFixed(2), height: ph, class: 'tr-hb' }),
          sv('circle', { cx: X(i).toFixed(1), cy: Y(v).toFixed(1), r: 4, fill: color, class: 'dt' })
        ]));
      });
    }
    return s;
  }
  function lineCard(title, sub, days, vals, color, forms) {
    return el('figure', { class: 'ch-card' }, [
      el('figcaption', null, [el('b', { text: title }), el('span', { text: sub })]),
      lineSvg(title + '. ' + sub, days, vals, color, forms, 600, 'lg'),
      lineSvg(title + '. ' + sub, days, vals, color, forms, 360, 'sm')
    ]);
  }

  // Ranked horizontal bars. rows: {name, href, tag, date, value, w (0..1), tip, onpick}
  function rankList(title, sub, rows, emptyText, cls) {
    var body;
    if (!rows.length) body = el('p', { class: 'tr-none', text: emptyText || U.no_data });
    else body = el('ul', { class: 'bars' }, rows.map(function (r, i) {
      var name = r.href
        ? el('a', { href: r.href, target: '_blank', rel: 'nofollow noopener noreferrer', text: r.name, onclick: function (e) { e.stopPropagation(); } })
        : el('span', { text: r.name });
      var li = el('li', { 'data-tip': r.tip, tabindex: '0' }, [
        el('span', { class: 'tr-r', text: String(i + 1) }),
        el('span', { class: 'bn' }, [name, r.tag ? el('span', { class: 'tr-tag', text: r.tag }) : null, r.date ? el('span', { class: 'tr-date', text: r.date }) : null]),
        el('span', { class: 'bt' }, el('i', { style: '--w:' + Math.max(1.2, Math.min(1, r.w) * 100).toFixed(1) + '%;background:var(--c-lb)' })),
        el('b', { text: r.value })
      ]);
      if (r.onpick) {
        li.setAttribute('role', 'button');
        li.classList.add('tr-pick');
        if (r.on) li.classList.add('on');
        li.addEventListener('click', r.onpick);
        li.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); r.onpick(); } });
      }
      return li;
    }));
    return el('figure', { class: 'bgrp ch-bars tr-rank in' + (cls ? ' ' + cls : '') }, [
      el('figcaption', null, [el('b', { text: title }), el('span', { text: sub })]), body]);
  }
  function siteRows(items, opts) {
    opts = opts || {};
    var top = Math.max.apply(null, items.map(function (x) { return num(opts.growth ? x.growth : x.reports); }).concat([1]));
    return items.map(function (x) {
      var host = String(x.host || ''), title = String(x.title || ''), r = num(x.reports);
      var tip = (title && title.toLowerCase() !== host.toLowerCase() ? title + ' (' + host + ')' : host) + ': ' + plural(U.n_reports, r);
      var row = { name: host, href: goodHost(host) ? 'https://' + host + '/' : null, tag: catName(x.category), value: nf(r), w: r / top, tip: tip };
      if (opts.growth) {
        var g = x.growth == null ? null : num(x.growth);
        row.value = g == null ? U.new_tag : (g >= 1 ? '+' : '-') + NF.format(Math.abs(Math.round((g - 1) * 100))) + '%';
        row.w = g == null ? 1 : g / top;
        if (g != null) row.tip += '. ' + fmt(U.growth, { x: new Intl.NumberFormat(LOC, { maximumFractionDigits: 2 }).format(g) });
      }
      if (opts.date) { row.date = fday(x.first_seen, true); row.tip += '. ' + fmt(U.first, { date: fday(x.first_seen, true) }); row.tag = null; }
      return row;
    });
  }
  function catRows(list, pick) {
    var top = Math.max.apply(null, list.map(function (c) { return num(c.reports); }).concat([1]));
    return list.map(function (c) {
      return { name: catName(c.category), value: nf(c.reports), w: num(c.reports) / top, on: pick && state.category === c.category,
               tip: catName(c.category) + ': ' + plural(U.n_reports, num(c.reports)) + ', ' + plural(U.n_sites, num(c.sites)),
               onpick: pick ? function () { setCategory(state.category === c.category ? '' : String(c.category)); } : null };
    });
  }

  // ---------- world tile map: one square per country, rough geography ----------
  var GRID = 'GL4,0 CA2,1 US2,2 MX1,3 CU3,3 BS4,3 GT1,4 BZ2,4 JM3,4 HT4,4 DO5,4 PR6,4 SV1,5 HN2,5 NI3,5 TT6,5 CR2,6 PA3,6 ' +
    'CO4,7 VE5,7 GY6,7 SR7,7 EC3,8 PE4,8 BO5,8 BR6,8 CL4,9 AR5,9 PY6,9 UY6,10 ' +
    'IS9,0 NO13,0 SE14,0 FI15,0 IE10,1 GB11,1 DK13,1 EE15,1 NL12,2 DE13,2 PL14,2 LV15,2 RU16,2 BE11,3 LU12,3 CZ13,3 SK14,3 LT15,3 BY16,3 ' +
    'FR11,4 CH12,4 AT13,4 HU14,4 UA15,4 KZ18,4 PT10,5 ES11,5 IT12,5 SI13,5 HR14,5 RO15,5 MD16,5 GE17,5 UZ19,5 KG20,5 ' +
    'MT12,6 BA13,6 RS14,6 BG15,6 AM17,6 AZ18,6 TM19,6 TJ20,6 ME13,7 AL14,7 MK15,7 TR16,7 SY17,7 IQ18,7 IR19,7 AF20,7 ' +
    'GR14,8 CY15,8 LB16,8 JO17,8 KW18,8 IL16,9 SA17,9 QA18,9 AE19,9 OM20,9 YE18,10 ' +
    'MN22,4 KP23,4 JP25,4 CN22,5 KR23,5 NP22,6 BT23,6 TW24,6 PK21,7 IN22,7 BD23,7 MM24,7 LA25,7 LK22,8 TH24,8 KH25,8 VN26,8 PH27,8 ' +
    'MY24,9 BN26,9 SG24,10 ID25,10 TL26,10 PG27,10 FJ28,11 AU26,12 NZ28,13 ' +
    'MA10,9 DZ11,9 TN12,9 LY13,9 EG14,9 MR10,10 ML11,10 NE12,10 TD13,10 SD14,10 ER15,10 ' +
    'SN9,11 GN10,11 BF11,11 NG12,11 CF13,11 SS14,11 ET15,11 DJ16,11 SL9,12 LR10,12 CI11,12 GH12,12 CM13,12 UG14,12 KE15,12 SO16,12 ' +
    'GA11,13 CG12,13 CD13,13 RW14,13 TZ15,13 AO12,14 ZM13,14 MW14,14 MZ15,14 MG17,14 NA12,15 BW13,15 ZW14,15 MU17,15 ZA13,16 SZ14,16';
  var TILES = GRID.split(' ').map(function (t) { var p = t.slice(2).split(','); return [t.slice(0, 2), +p[0], +p[1]]; });

  function tileMap(countries) {
    var S = 24, G = 3, P = S + G, cols = 29, rows = 17;
    var byCc = {}, max = 10;
    countries.forEach(function (c) { var k = cc2(c.country); if (k) { byCc[k] = num(c.reports); max = Math.max(max, byCc[k]); } });
    function bucket(v) { if (max <= 10) return 4; var t = (Math.log(v) - Math.log(10)) / (Math.log(max) - Math.log(10)); return Math.max(0, Math.min(4, Math.floor(t * 5))); }
    var s = sv('svg', { viewBox: '0 0 ' + (cols * P - G) + ' ' + (rows * P - G), class: 'tr-map', role: 'group', 'aria-label': U.map });
    TILES.forEach(function (t) {
      var cc = t[0], v = byCc[cc], x = t[1] * P, y = t[2] * P;
      var kids = [sv('rect', { x: x, y: y, width: S, height: S, rx: 4 }), sv('text', { x: x + S / 2, y: y + S / 2 + 3.5, class: 'tm-t', text: cc })];
      if (v == null) { add(s, sv('g', { class: 'tm-c nd', 'aria-hidden': 'true' }, kids)); return; }
      var label = cname(cc) + ': ' + plural(U.n_reports, v);
      var g = sv('g', { class: 'tm-c q' + bucket(v) + (state.detail === cc ? ' on' : ''), tabindex: '0', role: 'button', 'aria-label': label, 'data-tip': label, 'data-cc': cc }, kids);
      g.addEventListener('click', function () { openCountry(cc); });
      g.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); openCountry(cc); } });
      add(s, g);
    });
    var legend = el('div', { class: 'tm-legend', 'aria-hidden': 'true' }, [
      el('span', { text: U.less }),
      el('span', { class: 'tm-ramp' }, [0, 1, 2, 3, 4].map(function (b) { return el('i', { class: 'q' + b }); })),
      el('span', { text: U.more }),
      el('span', { class: 'tm-nd' }, [el('i'), U.none])
    ]);
    return el('figure', { class: 'ch-card tr-mapcard' }, [
      el('figcaption', null, [el('b', { text: U.geo_t }), el('span', { text: U.geo_s })]), s, legend]);
  }
  function markMap() {
    var gs = root.querySelectorAll('.tm-c[data-cc]');
    for (var i = 0; i < gs.length; i++) gs[i].classList.toggle('on', gs[i].getAttribute('data-cc') === state.detail);
    var lis = root.querySelectorAll('#tr-geo .tr-pick');
    for (i = 0; i < lis.length; i++) lis[i].classList.toggle('on', lis[i].getAttribute('data-cc') === state.detail);
  }

  // ---------- skeletons, status, empty state ----------
  function skel(h) {
    return el('figure', { class: 'ch-card tr-sk' }, [
      el('figcaption', null, [el('span', { class: 'sk sk-t' }), el('span', { class: 'sk sk-s' })]),
      el('div', { class: 'sk sk-box', style: 'height:' + h + 'px' })]);
  }
  function setStatus(d) {
    var st = clear($('tr-status'));
    if (MOCK) add(st, el('span', { class: 'tr-mock', text: U.mock }));
    var t = d && d.generated_at ? new Date(d.generated_at) : null;
    if (t && !isNaN(t)) {
      var when;
      try { when = t.toLocaleString(LOC, { hour: '2-digit', minute: '2-digit', day: 'numeric', month: 'short' }); } catch (e) { when = t.toISOString().slice(0, 16).replace('T', ' '); }
      if (lang === 'ka') when = t.getDate() + ' ' + KA_M[t.getMonth()] + '. ' + ('0' + t.getHours()).slice(-2) + ':' + ('0' + t.getMinutes()).slice(-2);
      add(st, el('span', { text: fmt(U.updated, { time: when }) }));
    }
  }
  function showEmpty(e) {
    root.removeAttribute('aria-busy');
    var hide = ['tr-dash', 'tr-chips', 'tr-status'];
    hide.forEach(function (id) { $(id).hidden = true; });
    root.querySelector('.tr-controls').hidden = true;
    $('tr-empty').hidden = false;
    var why = e && e.status === 404 ? U.empty_404 : e && e.status ? 'HTTP ' + e.status + '. ' + U.empty_net : U.empty_net;
    $('tr-why').textContent = why;
  }

  // ---------- rendering ----------
  function renderOverview(d) {
    root.removeAttribute('aria-busy');
    root.classList.remove('is-loading');
    setStatus(d);
    var t = d.totals || {}, vals = [t.sites, t.reports, t.new_sites, t.countries];
    var lis = $('tr-kpis').children;
    for (var i = 0; i < lis.length; i++) { var b = lis[i].querySelector('b'); b.className = ''; b.textContent = nf(vals[i]); }

    var daily = arr(d.daily), days = daily.map(function (x) { return x.day; });
    var lines = fill('tr-lines', daily.length ? [
      lineCard(U.rep_t, U.rep_s, days, daily.map(function (x) { return num(x.reports); }), 'var(--c-lb)', U.n_reports),
      lineCard(U.new_t, U.new_s, days, daily.map(function (x) { return num(x.new_sites); }), 'var(--c-a)', U.n_new)
    ] : [rankList(U.rep_t, U.rep_s, [])]);
    if (daily.length) {
      var rowsT = daily.slice().reverse().map(function (x) {
        return el('tr', null, [el('td', { text: fday(x.day, true) }), el('td', { class: 'num', text: nf(x.reports) }), el('td', { class: 'num', text: nf(x.new_sites) })]);
      });
      add(lines, el('details', { class: 'tview tr-tview' }, [el('summary', { text: U.table }),
        el('div', { class: 'tbl-wrap' }, el('table', { class: 'data' }, [
          el('thead', null, el('tr', null, [el('th', { text: U.day }), el('th', { class: 'num', text: U.kpi[1] }), el('th', { class: 'num', text: U.kpi[2] })])),
          el('tbody', null, rowsT)]))]));
    }

    if (!filtered()) renderTop(arr(d.top_sites), false);
    fill('tr-cats', rankList(U.cats_t, U.cats_s, catRows(arr(d.categories), true)));

    var countries = arr(d.countries).filter(function (c) { return cc2(c.country); });
    var topC = Math.max.apply(null, countries.map(function (c) { return num(c.reports); }).concat([1]));
    var cRows = countries.slice(0, 12).map(function (c) {
      var cc = cc2(c.country), name = cname(cc);
      return { name: name, value: nf(c.reports), w: num(c.reports) / topC, tip: name + ': ' + plural(U.n_reports, num(c.reports)),
               on: state.detail === cc, onpick: cc === 'ZZ' ? null : function () { openCountry(cc); }, cc: cc };
    });
    var bars = rankList(U.geo_t, U.top_s, cRows, U.no_data, 'tr-cbars');
    var picks = bars.querySelectorAll('li');
    cRows.forEach(function (r, i) { if (picks[i]) picks[i].setAttribute('data-cc', r.cc); });
    fill('tr-geo', [tileMap(countries), bars]);

    fill('tr-trend', rankList(U.trend_t, U.trend_s, siteRows(arr(d.trending), { growth: true })));
    fill('tr-new', rankList(U.newest_t, U.newest_s, siteRows(arr(d.newest), { date: true })));

    // filters built from what this period actually has
    var chips = fill('tr-chips', [chip('', U.cat_all)].concat(arr(d.categories).map(function (c) { return chip(String(c.category), catName(c.category)); })));
    chips.hidden = false;
    var sel = $('tr-country'), keep = state.country;
    while (sel.options.length > 1) sel.remove(1);
    countries.filter(function (c) { return c.country !== 'ZZ'; })
      .map(function (c) { return [cc2(c.country), cname(c.country)]; })
      .sort(function (x, y) { return x[1].localeCompare(y[1], LOC); })
      .forEach(function (c) { sel.appendChild(el('option', { value: c[0], text: c[1] })); });
    sel.value = keep;
    if (sel.value !== keep) state.country = '';
  }
  function chip(value, text) {
    return el('button', { type: 'button', class: 'tr-chip', 'aria-pressed': state.category === value ? 'true' : 'false', text: text,
                          onclick: function () { setCategory(value); } });
  }
  function filtered() { return !!(state.q || state.category || state.country); }
  function renderTop(items, isSearch, total) {
    var sub = isSearch ? plural(U.n_sites, num(total == null ? items.length : total)) : U.top_s;
    fill('tr-top', rankList(isSearch ? U.res_t : U.top_t, sub, siteRows(items), isSearch ? U.no_match : U.no_data));
  }

  // ---------- loading ----------
  function loadOverview() {
    var id = ++seq.ov;
    root.setAttribute('aria-busy', 'true');
    if (overview) root.classList.add('is-loading');
    getJson('/v1/stats/overview' + qs({ range: state.range }))
      .then(function (d) {
        if (id !== seq.ov) return;
        overview = d;
        renderOverview(d);
        if (filtered()) loadSites();
        if (state.detail) openCountry(state.detail, true);
      })
      .catch(function (e) { if (id === seq.ov) showEmpty(e); });
  }
  function loadSites() {
    var id = ++seq.sites;
    if (!filtered()) { renderTop(arr(overview && overview.top_sites), false); return; }
    fill('tr-top', skel(420));
    getJson('/v1/stats/sites' + qs({ q: state.q, category: state.category, country: state.country, range: state.range, sort: 'reports', limit: 20 }))
      .then(function (d) { if (id === seq.sites) renderTop(arr(d.items), true, d.total); })
      .catch(function () { if (id === seq.sites) fill('tr-top', rankList(U.res_t, '', [], U.search_err)); });
  }
  function openCountry(cc, quiet) {
    cc = cc2(cc);
    if (!cc) return;
    state.detail = cc;
    markMap();
    var box = $('tr-detail'), id = ++seq.det;
    box.hidden = false;
    if (!quiet) { fill('tr-detail', skel(260)); box.scrollIntoView({ block: 'nearest', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); }
    getJson('/v1/stats/country/' + cc + qs({ range: state.range }))
      .then(function (d) {
        if (id !== seq.det) return;
        var name = cname(cc);
        fill('tr-detail', [
          el('div', { class: 'tr-dh' }, [
            el('h3', null, [name, el('span', { text: plural(U.n_reports, num(d.reports)) })]),
            el('button', { type: 'button', class: 'btn ghost tr-close', text: U.close, onclick: closeCountry })]),
          el('div', { class: 'tr-grid2' }, [
            rankList(U.det_sites, name, siteRows(arr(d.top_sites))),
            rankList(U.det_cats, name, catRows(arr(d.categories), false))])
        ]);
        if (!quiet) box.focus({ preventScroll: true });
      })
      .catch(function () { if (id === seq.det) fill('tr-detail', rankList(cname(cc), '', [], U.search_err)); });
  }
  function closeCountry() {
    var was = state.detail;
    state.detail = ''; seq.det++;
    $('tr-detail').hidden = true;
    markMap();
    var t = root.querySelector('.tm-c[data-cc="' + was + '"]');
    if (t) t.focus();
  }
  function setCategory(c) {
    state.category = c;
    var bs = root.querySelectorAll('.tr-chip');
    for (var i = 0; i < bs.length; i++) bs[i].setAttribute('aria-pressed', bs[i].textContent === (c ? catName(c) : U.cat_all) ? 'true' : 'false');
    if (overview) fill('tr-cats', rankList(U.cats_t, U.cats_s, catRows(arr(overview.categories), true)));
    loadSites();
  }

  // ---------- controls ----------
  var segBtns = root.querySelectorAll('.tr-seg button');
  for (var i = 0; i < segBtns.length; i++) segBtns[i].addEventListener('click', function () {
    var r = this.getAttribute('data-range');
    if (r === state.range) return;
    state.range = r;
    for (var j = 0; j < segBtns.length; j++) segBtns[j].setAttribute('aria-pressed', segBtns[j] === this ? 'true' : 'false');
    loadOverview();
  });
  var qTimer = 0;
  $('tr-q').addEventListener('input', function () {
    var v = this.value.trim().slice(0, 80);
    clearTimeout(qTimer);
    qTimer = setTimeout(function () { if (v !== state.q) { state.q = v; loadSites(); } }, 300);
  });
  $('tr-country').addEventListener('change', function () { state.country = cc2(this.value); loadSites(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && state.detail && !$('tr-detail').hidden) closeCountry(); });

  loadOverview();
})();
