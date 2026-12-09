/* Light Browser admin panel. Single page app, no libraries, no inline code.
   Security rules: API data never goes into innerHTML. Every node is built with
   createElement and textContent. The access token lives in memory only, the
   refresh token in sessionStorage. Mock data loads only with ?mock=1. */
(function () {
  'use strict';

  // ---------- config ----------
  var Q = new URLSearchParams(location.search);
  var MOCK = Q.get('mock') === '1';
  var DEFAULT_API = 'https://back.lightbrowser.net/v1/admin';
  var API = pickApi();
  var REFRESH_KEY = 'lb-admin-refresh';
  var IDLE_MS = 30 * 60 * 1000;
  var RANK = { viewer: 0, moderator: 1, admin: 2, owner: 3 };
  var RANGES = [['7d', '7d'], ['30d', '30d'], ['90d', '90d'], ['365d', '1y'], ['all', 'All']];

  function pickApi() {
    var a = Q.get('api');
    if (!a) return DEFAULT_API;
    try {
      var u = new URL(a);
      var okHost = u.hostname === '127.0.0.1' || u.hostname === 'localhost' || u.hostname === 'back.lightbrowser.net';
      if ((u.protocol === 'http:' || u.protocol === 'https:') && okHost) {
        var p = u.pathname.replace(/\/+$/, '');
        if (!/\/v1\/admin$/.test(p)) p += '/v1/admin';
        return u.origin + p;
      }
    } catch (e) { /* fall through */ }
    return DEFAULT_API;
  }

  var S = {
    access: null, accessExp: 0, me: null, refreshTimer: 0, refreshing: null,
    lastActive: Date.now(), idleWarned: false, idleTimer: 0, mockReady: null,
    leave: [], layers: [], section: null
  };

  // ---------- DOM helpers (safe by construction) ----------
  var PROPS = { value: 1, checked: 1, disabled: 1, hidden: 1, selected: 1, readOnly: 1, tabIndex: 1, htmlFor: 1, type: 1, min: 1, max: 1, step: 1, rows: 1, placeholder: 1, maxLength: 1, multiple: 1, spellcheck: 1 };
  function add(el, c) {
    if (c == null || c === false) return;
    if (Array.isArray(c)) { c.forEach(function (x) { add(el, x); }); return; }
    if (c instanceof Node) { el.appendChild(c); return; }
    el.appendChild(document.createTextNode(String(c)));
  }
  function setAttrs(el, a) {
    Object.keys(a).forEach(function (k) {
      var v = a[k];
      if (v == null || v === false && k !== 'value' && k !== 'checked') return;
      if (k === 'class') el.setAttribute('class', v);
      else if (k === 'text') el.textContent = v;
      else if (k.slice(0, 2) === 'on' && typeof v === 'function') el.addEventListener(k.slice(2), v);
      else if (k === 'data') Object.keys(v).forEach(function (d) { el.dataset[d] = v[d]; });
      else if (PROPS[k] && !(el instanceof SVGElement)) el[k] = v;
      else el.setAttribute(k, v === true ? '' : v);
    });
  }
  function h(tag, a) {
    var el = document.createElement(tag);
    if (a && !(a instanceof Node) && !Array.isArray(a) && typeof a === 'object') setAttrs(el, a);
    else add(el, a);
    for (var i = 2; i < arguments.length; i++) add(el, arguments[i]);
    return el;
  }
  var SVGNS = 'http://www.w3.org/2000/svg';
  function sv(tag, a) {
    var el = document.createElementNS(SVGNS, tag);
    if (a) setAttrs(el, a);
    for (var i = 2; i < arguments.length; i++) add(el, arguments[i]);
    return el;
  }
  function clear(el) { while (el.firstChild) el.removeChild(el.firstChild); return el; }
  function $(sel, root) { return (root || document).querySelector(sel); }
  function debounce(fn, ms) { var t; return function () { var a = arguments, s = this; clearTimeout(t); t = setTimeout(function () { fn.apply(s, a); }, ms); }; }

  // icons: tiny stroke paths, built as SVG nodes
  var ICONS = {
    menu: 'M4 7h16M4 12h16M4 17h16', x: 'M6 6l12 12M18 6L6 18', search: 'M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14zM20 20l-4-4',
    sun: 'M12 4V2M12 22v-2M4 12H2M22 12h-2M5.6 5.6L4.2 4.2M19.8 19.8l-1.4-1.4M5.6 18.4l-1.4 1.4M19.8 4.2l-1.4 1.4M12 17a5 5 0 1 0 0-10 5 5 0 0 0 0 10z',
    out: 'M15 4h3a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2h-3M10 17l5-5-5-5M15 12H3', lock: 'M7 11V8a5 5 0 0 1 10 0v3M5 11h14v10H5z',
    alert: 'M12 9v4M12 17h.01M10.3 3.9L1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z',
    info: 'M12 16v-4M12 8h.01M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20z', down: 'M12 4v12M6 10l6 6 6-6M4 20h16',
    plus: 'M12 5v14M5 12h14', refresh: 'M20 11a8 8 0 0 0-14.8-4M4 4v4h4M4 13a8 8 0 0 0 14.8 4M20 20v-4h-4', copy: 'M9 9h11v11H9zM5 15H4V4h11v1',
    up: 'M12 19V5M6 11l6-6 6 6', dn: 'M12 5v14M18 13l-6 6-6-6', check: 'M5 12l5 5L20 7',
    grid: 'M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z', users: 'M16 20v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2M9 10a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM22 20v-2a4 4 0 0 0-3-3.9M16 2.1a4 4 0 0 1 0 7.8',
    shield: 'M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z', list: 'M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01',
    bug: 'M8 2l1.9 1.9M16 2l-1.9 1.9M9 7.1V7a3 3 0 0 1 6 0v.1M12 20a6 6 0 0 1-6-6v-3a4 4 0 0 1 4-4h4a4 4 0 0 1 4 4v3a6 6 0 0 1-6 6zM12 20v-9M6 13H2M22 13h-4M3 21l3-3M21 21l-3-3M3 7l3 2M21 7l-3 2',
    globe: 'M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20zM2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20',
    tag: 'M20.6 13.4l-7.2 7.2a2 2 0 0 1-2.8 0L2 12V2h10l8.6 8.6a2 2 0 0 1 0 2.8zM7 7h.01', eyeoff: 'M3 3l18 18M10.6 10.6a2 2 0 0 0 2.8 2.8M9.9 5.1A10 10 0 0 1 12 5c7 0 10 7 10 7a17 17 0 0 1-3.2 4.2M6.6 6.6A17 17 0 0 0 2 12s3 7 10 7a9.7 9.7 0 0 0 5.4-1.6',
    trend: 'M22 7l-8.5 8.5-5-5L2 17M16 7h6v6', star: 'M12 2l3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z',
    filter: 'M22 3H2l8 9.5V19l4 2v-8.5z', box: 'M21 8l-9-5-9 5v8l9 5 9-5zM3 8l9 5 9-5M12 13v8', mega: 'M3 11v2a1 1 0 0 0 1 1h2l5 4V6L6 10H4a1 1 0 0 0-1 1zM15.5 8.5a5 5 0 0 1 0 7M19 5a10 10 0 0 1 0 14',
    mail: 'M4 4h16a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2zM22 6l-10 7L2 6', spark: 'M12 3l1.9 5.8L20 11l-6.1 2.2L12 19l-1.9-5.8L4 11l6.1-2.2zM19 3v4M21 5h-4',
    chat: 'M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z', file: 'M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8zM14 2v6h6M8 13h8M8 17h5',
    server: 'M3 4h18v6H3zM3 14h18v6H3zM7 7h.01M7 17h.01', key: 'M21 2l-2 2m-7.6 7.6a5.5 5.5 0 1 1-7.8 7.8 5.5 5.5 0 0 1 7.8-7.8zM15.5 7.5l3 3L22 7l-3-3',
    chart: 'M3 3v18h18M7 15l4-4 3 3 5-6', bell: 'M18 8a6 6 0 0 0-12 0c0 7-3 9-3 9h18s-3-2-3-9M13.7 21a2 2 0 0 1-3.4 0',
    flag: 'M4 22V4M4 4h13l-2.5 4L17 12H4', zap: 'M13 2L3 14h9l-1 8 10-12h-9z',
    db: 'M12 8c4.4 0 8-1.3 8-3s-3.6-3-8-3-8 1.3-8 3 3.6 3 8 3zM4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3',
    user: 'M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2M12 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8z'
  };
  function icon(name, size) {
    return sv('svg', { class: 'lba-ic', width: size || 16, height: size || 16, viewBox: '0 0 24 24', fill: 'none', stroke: 'currentColor', 'stroke-width': '1.8', 'stroke-linecap': 'round', 'stroke-linejoin': 'round', 'aria-hidden': 'true', focusable: 'false' },
      sv('path', { d: ICONS[name] || ICONS.info }));
  }

  // ---------- formatting ----------
  function num(n) { return n == null || isNaN(n) ? '0' : Number(n).toLocaleString('en-US'); }
  function compact(n) {
    n = Number(n) || 0;
    if (Math.abs(n) >= 1e6) return (n / 1e6).toFixed(n >= 1e7 ? 0 : 1).replace(/\.0$/, '') + 'M';
    if (Math.abs(n) >= 1e4) return Math.round(n / 1e3) + 'k';
    if (Math.abs(n) >= 1e3) return (n / 1e3).toFixed(1).replace(/\.0$/, '') + 'k';
    return String(Math.round(n * 100) / 100);
  }
  function pct(x, digits) { return x == null || isNaN(x) ? '0%' : (x * 100).toFixed(digits == null ? 1 : digits).replace(/\.0$/, '') + '%'; }
  function pad2(n) { return (n < 10 ? '0' : '') + n; }
  function toDate(v) { if (!v) return null; var d = typeof v === 'number' ? new Date(v < 1e12 ? v * 1000 : v) : new Date(v); return isNaN(d) ? null : d; }
  function fmtDate(v, withTime) {
    var d = toDate(v); if (!d) return 'Never';
    var s = d.getFullYear() + '-' + pad2(d.getMonth() + 1) + '-' + pad2(d.getDate());
    return withTime === false ? s : s + ' ' + pad2(d.getHours()) + ':' + pad2(d.getMinutes());
  }
  function fmtDay(v) { var d = toDate(v); return d ? d.getFullYear() + '-' + pad2(d.getMonth() + 1) + '-' + pad2(d.getDate()) : 'Never'; }
  var MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  function shortDay(s) { var d = toDate(String(s).length === 10 ? s + 'T00:00:00' : s); return d ? MON[d.getMonth()] + ' ' + d.getDate() : String(s); }
  function ago(v) {
    var d = toDate(v); if (!d) return 'Never';
    var s = (Date.now() - d.getTime()) / 1000;
    if (s < 0) { s = -s; return 'in ' + span(s); }
    if (s < 45) return 'just now';
    return span(s) + ' ago';
    function span(x) {
      if (x < 3600) return Math.max(1, Math.round(x / 60)) + ' min';
      if (x < 86400) return Math.round(x / 3600) + ' h';
      if (x < 86400 * 60) return Math.round(x / 86400) + ' d';
      if (x < 86400 * 730) return Math.round(x / 86400 / 30) + ' mo';
      return Math.round(x / 86400 / 365) + ' y';
    }
  }
  function dur(sec) {
    sec = Math.max(0, Math.round(Number(sec) || 0));
    var d = Math.floor(sec / 86400), hh = Math.floor(sec % 86400 / 3600), m = Math.floor(sec % 3600 / 60);
    return d ? d + 'd ' + hh + 'h' : hh ? hh + 'h ' + m + 'm' : m + 'm';
  }
  function time(v) { var d = toDate(v); return h('time', { datetime: d ? d.toISOString() : '', title: fmtDate(v) }, ago(v)); }
  function dateCell(v) { return toDate(v) ? h('span', { class: 'lba-mono', title: ago(v) }, fmtDate(v)) : h('span', { class: 'lba-faint' }, 'Never'); }
  function cut(s, n) { s = String(s == null ? '' : s); return s.length > n ? s.slice(0, n - 1) + '…' : s; }
  function isoLocal(v) { var d = toDate(v); if (!d) return ''; return fmtDay(d) + 'T' + pad2(d.getHours()) + ':' + pad2(d.getMinutes()); }

  // ---------- API ----------
  function apiError(status, message, data) { var e = new Error(message); e.status = status; e.data = data; return e; }
  var STATUS_TEXT = {
    400: 'The request was not valid.', 401: 'Your session has ended. Sign in again.', 403: 'Your role cannot do this.',
    404: 'Not found on the server.', 409: 'This conflicts with existing data.', 413: 'The data is too large.',
    422: 'Some values are not valid.', 429: 'Too many attempts. Wait a few minutes and try again.',
    501: 'This is not configured on the server.', 503: 'Admin API not configured. Set ADMIN_JWT_SECRET on the server and restart it.'
  };
  function errText(d, status) {
    if (status === 503 || status === 501) return STATUS_TEXT[status];
    if (d && typeof d === 'object') { var m = d.error || d.message || d.detail; if (typeof m === 'string' && m) return m; }
    return STATUS_TEXT[status] || (status >= 500 ? 'The server had an error (' + status + ').' : 'Request failed (' + status + ').');
  }
  function loadMock() {
    if (!S.mockReady) {
      S.mockReady = new Promise(function (res, rej) {
        var s = document.createElement('script');
        s.src = 'mock.js?v=283b4c1b70';
        s.onload = function () { if (window.LBMock) res(window.LBMock); else rej(new Error('mock.js did not load')); };
        s.onerror = function () { rej(new Error('Could not load mock.js')); };
        document.head.appendChild(s);
      });
    }
    return S.mockReady;
  }
  function api(method, path, body, opt) {
    opt = opt || {};
    if (MOCK) {
      return loadMock().then(function (M) { return M.request(method, path, body); })
        .catch(function (e) { if (e && e.status) throw apiError(e.status, errText({ error: e.message }, e.status), e); throw e; });
    }
    var headers = { Accept: 'application/json' };
    if (body !== undefined) headers['Content-Type'] = 'application/json';
    if (S.access && !opt.noAuth) headers.Authorization = 'Bearer ' + S.access;
    var ctl = new AbortController();
    var timer = setTimeout(function () { ctl.abort(); }, opt.timeout || 20000);
    return fetch(API + path, {
      method: method, headers: headers, body: body !== undefined ? JSON.stringify(body) : undefined,
      credentials: 'omit', cache: 'no-store', referrerPolicy: 'no-referrer', signal: ctl.signal
    }).then(function (r) {
      clearTimeout(timer);
      if (r.status === 401 && !opt.noAuth && !opt.retried && storedRefresh()) {
        return refreshTokens().then(function () {
          return api(method, path, body, Object.assign({}, opt, { retried: true }));
        }, function () {
          signOut('Your session has ended. Sign in again.', true);
          throw apiError(401, STATUS_TEXT[401]);
        });
      }
      if (opt.raw && r.ok) return r;
      return r.text().then(function (txt) {
        var d = null;
        if (txt) { try { d = JSON.parse(txt); } catch (e) { d = txt; } }
        if (!r.ok) throw apiError(r.status, errText(d, r.status), d);
        return d;
      });
    }, function (e) {
      clearTimeout(timer);
      throw apiError(0, e && e.name === 'AbortError' ? 'The server took too long to answer.' : 'Could not reach the server. Check the connection or the API address.');
    });
  }
  function enc(s) { return encodeURIComponent(s); }
  function qs(o) {
    var p = [];
    Object.keys(o).forEach(function (k) { if (o[k] !== '' && o[k] != null) p.push(enc(k) + '=' + enc(o[k])); });
    return p.length ? '?' + p.join('&') : '';
  }
  function listOf(d) {
    if (Array.isArray(d)) return { items: d, total: d.length };
    if (d && Array.isArray(d.items)) return { items: d.items, total: d.total != null ? d.total : d.items.length };
    return { items: [], total: 0 };
  }

  // ---------- auth state ----------
  function storedRefresh() { try { return sessionStorage.getItem(REFRESH_KEY); } catch (e) { return null; } }
  function jwtExp(t) {
    try { var p = JSON.parse(atob(String(t).split('.')[1].replace(/-/g, '+').replace(/_/g, '/'))); return p.exp ? p.exp * 1000 : 0; } catch (e) { return 0; }
  }
  function setTokens(access, refresh) {
    S.access = access || null;
    S.accessExp = jwtExp(access) || Date.now() + 30 * 60 * 1000;
    if (refresh) { try { sessionStorage.setItem(REFRESH_KEY, refresh); } catch (e) { /* private mode */ } }
    scheduleRefresh();
  }
  function clearTokens() {
    S.access = null; S.accessExp = 0;
    clearTimeout(S.refreshTimer);
    try { sessionStorage.removeItem(REFRESH_KEY); } catch (e) { /* ignore */ }
  }
  function scheduleRefresh() {
    clearTimeout(S.refreshTimer);
    var ms = Math.max(15000, S.accessExp - Date.now() - 120000);
    S.refreshTimer = setTimeout(function () {
      refreshTokens().catch(function () { signOut('Your session has ended. Sign in again.', true); });
    }, ms);
  }
  function refreshTokens() {
    if (S.refreshing) return S.refreshing;
    var rt = storedRefresh();
    if (!rt) return Promise.reject(apiError(401, 'No session'));
    S.refreshing = api('POST', '/auth/refresh', { refresh: rt }, { noAuth: true }).then(function (d) {
      if (!d || !d.access) throw apiError(401, 'No token in the answer');
      setTokens(d.access, d.refresh);
      S.refreshing = null;
      return d;
    }, function (e) { S.refreshing = null; clearTokens(); throw e; });
    return S.refreshing;
  }
  function role() { return S.me ? S.me.role : 'viewer'; }
  function can(min) { return (RANK[role()] || 0) >= (RANK[min] || 0); }

  function markActive() { S.lastActive = Date.now(); S.idleWarned = false; }
  function startIdleWatch() {
    ['pointerdown', 'keydown', 'wheel', 'touchstart', 'scroll'].forEach(function (ev) { window.addEventListener(ev, markActive, { passive: true, capture: true }); });
    window.addEventListener('mousemove', debounce(markActive, 1000), { passive: true });
    clearInterval(S.idleTimer);
    S.idleTimer = setInterval(function () {
      if (!S.me) return;
      var idle = Date.now() - S.lastActive;
      if (idle > IDLE_MS) signOut('You were signed out after 30 minutes without activity.');
      else if (idle > IDLE_MS - 120000 && !S.idleWarned) { S.idleWarned = true; toast('You will be signed out in 2 minutes without activity.', 'warn'); }
    }, 15000);
  }
  function signOut(msg, silent) {
    var had = !!S.me;
    if (S.access && !silent) api('POST', '/auth/logout', { refresh: storedRefresh() }).catch(function () { /* best effort */ });
    clearTokens();
    S.me = null;
    clearInterval(S.bellTimer); closeBell(); S.bell = null;
    runLeave();
    closeAllLayers();
    if (MOCK) { try { sessionStorage.setItem('lb-admin-mock-out', '1'); } catch (e) { /* ignore */ } }
    if (had || msg) showAuth('login', msg);
  }

  // ---------- toasts, layers, dialogs ----------
  function toast(msg, kind) {
    var box = $('#lba-toasts');
    var t = h('div', { class: 'lba-toast ' + (kind || 'ok'), role: kind === 'err' ? 'alert' : 'status' },
      icon(kind === 'err' ? 'alert' : kind === 'warn' ? 'info' : 'check'), h('span', null, msg),
      h('button', { class: 'lba-x', type: 'button', 'aria-label': 'Dismiss', onclick: function () { t.remove(); } }, icon('x', 14)));
    box.appendChild(t);
    setTimeout(function () { t.classList.add('out'); setTimeout(function () { t.remove(); }, 300); }, kind === 'err' ? 7000 : 4000);
  }
  function errToast(e) { toast(e && e.message ? e.message : 'Something went wrong.', 'err'); }

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && S.layers.length) { e.preventDefault(); S.layers[S.layers.length - 1].close(); }
    if (e.key === 'Tab' && S.layers.length) trapFocus(e, S.layers[S.layers.length - 1].panel);
  });
  function trapFocus(e, panel) {
    var f = Array.prototype.filter.call(panel.querySelectorAll('button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])'), function (x) { return !x.disabled && x.offsetParent !== null; });
    if (!f.length) return;
    var first = f[0], last = f[f.length - 1];
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
  }
  function layer(kind, title, opt) {
    opt = opt || {};
    var prev = document.activeElement;
    var scrim = h('div', { class: 'lba-scrim2 ' + kind });
    var titleEl = h('h2', { class: 'lba-ltitle', id: 'lt' + Date.now() }, title);
    var closeBtn = h('button', { class: 'lba-x', type: 'button', 'aria-label': 'Close' }, icon('x', 18));
    var body = h('div', { class: 'lba-lbody' });
    var foot = h('div', { class: 'lba-lfoot' });
    var head = h('div', { class: 'lba-lhead' }, h('div', { class: 'lba-lht' }, titleEl, opt.sub ? h('p', { class: 'lba-lsub' }, opt.sub) : null), closeBtn);
    var panel = h('div', { class: 'lba-' + kind + (opt.wide ? ' wide' : ''), role: 'dialog', 'aria-modal': 'true', 'aria-labelledby': titleEl.id }, head, body, foot);
    scrim.appendChild(panel);
    document.body.appendChild(scrim);
    document.body.classList.add('lba-noscroll');
    var L = {
      panel: panel, body: body, foot: foot, head: head, closed: false, onClose: null,
      close: function () {
        if (L.closed) return; L.closed = true;
        scrim.classList.add('out');
        setTimeout(function () { scrim.remove(); }, 180);
        S.layers = S.layers.filter(function (x) { return x !== L; });
        if (!S.layers.length) document.body.classList.remove('lba-noscroll');
        if (prev && prev.focus && document.contains(prev)) prev.focus();
        if (L.onClose) L.onClose();
      },
      setTitle: function (t) { titleEl.textContent = t; }
    };
    closeBtn.addEventListener('click', L.close);
    scrim.addEventListener('mousedown', function (e) { if (e.target === scrim) L.close(); });
    S.layers.push(L);
    requestAnimationFrame(function () { scrim.classList.add('in'); closeBtn.focus(); });
    return L;
  }
  function closeAllLayers() { S.layers.slice().forEach(function (l) { l.close(); }); }
  function drawer(title, opt) {
    S.layers.filter(function (l) { return l.panel.classList.contains('lba-drawer'); }).forEach(function (l) { l.close(); });
    return layer('drawer', title, opt);
  }
  function modal(title, opt) { return layer('modal', title, opt); }
  function btn(label, opt) {
    opt = opt || {};
    var b = h('button', { type: opt.submit ? 'submit' : 'button', class: 'lba-btn ' + (opt.kind || 'ghost') + (opt.small ? ' sm' : ''), disabled: !!opt.disabled, title: opt.title, 'aria-label': opt.aria },
      opt.icon ? icon(opt.icon, opt.small ? 14 : 16) : null, label ? h('span', null, label) : null);
    if (opt.onClick) b.addEventListener('click', opt.onClick);
    return b;
  }
  // run an async action on a button: disable it, show busy, toast result
  function busy(b, promise, okMsg, quiet) {
    b.disabled = true; b.classList.add('busy');
    return promise.then(function (r) { if (okMsg) toast(okMsg); return r; }, function (e) { if (!quiet) errToast(e); throw e; })
      .finally(function () { b.disabled = false; b.classList.remove('busy'); });
  }
  function confirmDlg(o) {
    return new Promise(function (resolve) {
      var m = modal(o.title || 'Are you sure?');
      var done = false;
      m.body.appendChild(h('p', { class: 'lba-ctext' }, o.text || ''));
      var input = null;
      if (o.typeText) {
        input = h('input', { class: 'lba-input', type: 'text', autocomplete: 'off', spellcheck: false, 'aria-label': 'Type to confirm' });
        m.body.appendChild(h('label', { class: 'lba-field' }, h('span', { class: 'lba-flabel' }, 'Type ', h('b', { class: 'lba-mono' }, o.typeText), ' to confirm'), input));
      }
      var ok = btn(o.ok || 'Confirm', { kind: o.danger ? 'danger' : 'primary', disabled: !!o.typeText });
      var cancel = btn('Cancel');
      if (input) input.addEventListener('input', function () { ok.disabled = input.value.trim().toLowerCase() !== String(o.typeText).toLowerCase(); });
      ok.addEventListener('click', function () { done = true; m.close(); resolve(true); });
      cancel.addEventListener('click', function () { m.close(); });
      m.onClose = function () { if (!done) resolve(false); };
      m.foot.appendChild(cancel); m.foot.appendChild(ok);
      setTimeout(function () { (input || ok).focus(); }, 30);
    });
  }

  // ---------- loading and error states ----------
  function skeleton(rows, kind) {
    var w = h('div', { class: 'lba-skel ' + (kind || ''), 'aria-busy': 'true', 'aria-label': 'Loading' });
    for (var i = 0; i < (rows || 4); i++) w.appendChild(h('div', { class: 'lba-sk' }));
    return w;
  }
  function errorState(e, retry) {
    var status = e && e.status;
    var title = status === 403 ? 'No access' : status === 501 ? 'Not configured' : status === 503 ? 'Admin API not configured' : status === 404 ? 'Not available yet' : 'Could not load this';
    return h('div', { class: 'lba-err', role: 'alert' }, icon(status === 403 ? 'lock' : 'alert', 22),
      h('div', null, h('b', null, title), h('p', null, e && e.message ? e.message : 'Unknown error.')),
      retry ? btn('Try again', { icon: 'refresh', small: true, onClick: retry }) : null);
  }
  function emptyState(text) { return h('div', { class: 'lba-empty' }, icon('info', 18), h('span', null, text || 'Nothing here yet.')); }
  // load(): Promise, render(data, el)
  function loadBlock(el, load, render, rows, kind) {
    function run() {
      clear(el); el.appendChild(skeleton(rows, kind));
      return load().then(function (d) { clear(el); render(d, el); }, function (e) { clear(el); el.appendChild(errorState(e, run)); });
    }
    run();
    return run;
  }

  // ---------- small UI pieces ----------
  function card(title, opt) {
    opt = opt || {};
    var body = h('div', { class: 'lba-cbody' });
    var actions = h('div', { class: 'lba-cact' }, opt.actions || null);
    var c = h('section', { class: 'lba-card' + (opt.cls ? ' ' + opt.cls : '') },
      title || opt.actions ? h('header', { class: 'lba-chead' }, h('div', null, title ? h('h3', null, title) : null, opt.sub ? h('p', { class: 'lba-csub' }, opt.sub) : null), actions) : null, body);
    c.body = body; c.actions = actions;
    return c;
  }
  function pill(text, kind) { return h('span', { class: 'lba-pill ' + (kind || '') }, text); }
  var STATUS_KIND = {
    visible: 'ok', hidden: 'mute', banned: 'bad', review: 'warn', new: 'info', in_progress: 'warn', done: 'ok',
    locked: 'bad', active: 'ok', open: 'warn', triaged: 'info', fixed: 'ok', wont_fix: 'mute', disclosed: 'ok',
    critical: 'bad', high: 'bad', medium: 'warn', low: 'info', info: 'mute', fixing: 'warn', wontfix: 'mute', duplicate: 'mute', login_failed: 'warn', rate_limited: 'warn', blocked: 'bad',
    owner: 'acc', admin: 'info', moderator: 'ok', viewer: 'mute', revoked: 'mute', error: 'bad', warn: 'warn', debug: 'mute'
  };
  function statusPill(s) { return pill(s === 'wontfix' ? 'will not fix' : String(s || 'unknown').replace(/_/g, ' '), STATUS_KIND[s] || 'mute'); }
  function roleBadge(r) { return h('span', { class: 'lba-role ' + r, title: 'Your role' }, r); }
  function kpi(label, value, sub, cls) {
    return h('div', { class: 'lba-kpi' + (cls ? ' ' + cls : '') }, h('span', { class: 'lba-kl' }, label), h('b', { class: 'lba-kv' }, value), sub ? h('span', { class: 'lba-ks' }, sub) : null);
  }
  function seg(options, value, onChange, label) {
    var w = h('div', { class: 'lba-seg', role: 'group', 'aria-label': label || 'Choose' });
    options.forEach(function (o) {
      var b = h('button', { type: 'button', 'aria-pressed': o[0] === value ? 'true' : 'false' }, o[1]);
      b.addEventListener('click', function () {
        Array.prototype.forEach.call(w.children, function (x) { x.setAttribute('aria-pressed', 'false'); });
        b.setAttribute('aria-pressed', 'true'); onChange(o[0]);
      });
      w.appendChild(b);
    });
    return w;
  }
  function rangePicker(value, onChange) { return seg(RANGES, value, onChange, 'Time range'); }
  function selectEl(options, value, opt) {
    opt = opt || {};
    var s = h('select', { class: 'lba-input lba-select' + (opt.small ? ' sm' : ''), 'aria-label': opt.label || 'Choose', disabled: !!opt.disabled });
    options.forEach(function (o) {
      var v = Array.isArray(o) ? o[0] : o, t = Array.isArray(o) ? o[1] : o;
      s.appendChild(h('option', { value: v, selected: String(v) === String(value) }, t));
    });
    if (opt.onChange) s.addEventListener('change', function () { opt.onChange(s.value); });
    return s;
  }
  function tabs(list, initial, onSwitch) {
    var bar = h('div', { class: 'lba-tabs', role: 'tablist' });
    var panel = h('div', { class: 'lba-tabpanel', role: 'tabpanel' });
    var wrap = h('div', { class: 'lba-tabwrap' }, bar, panel);
    var cur = null;
    function show(id) {
      var t = list.filter(function (x) { return x.id === id; })[0] || list[0];
      cur = t.id;
      Array.prototype.forEach.call(bar.children, function (b) { b.setAttribute('aria-selected', b.dataset.id === t.id ? 'true' : 'false'); b.tabIndex = b.dataset.id === t.id ? 0 : -1; });
      runLeave();
      clear(panel); t.render(panel);
      if (onSwitch) onSwitch(t.id);
    }
    list.forEach(function (t) {
      var b = h('button', { type: 'button', role: 'tab', data: { id: t.id } }, t.label, t.count != null ? h('span', { class: 'lba-tcountb' }, t.count) : null);
      b.addEventListener('click', function () { show(t.id); });
      b.addEventListener('keydown', function (e) {
        var i = list.indexOf(t);
        if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
          var n = list[(i + (e.key === 'ArrowRight' ? 1 : list.length - 1)) % list.length];
          show(n.id); bar.querySelector('[data-id="' + n.id + '"]').focus();
        }
      });
      bar.appendChild(b);
    });
    show(initial);
    wrap.show = show; wrap.current = function () { return cur; };
    return wrap;
  }
  function roNote(min) {
    return h('p', { class: 'lba-ro' }, icon('lock', 14), 'Read only. Changes need the ' + min + ' role or higher.');
  }
  function copyBtn(getText, label) {
    return btn(label || 'Copy', {
      icon: 'copy', small: true, onClick: function () {
        var t = typeof getText === 'function' ? getText() : getText;
        (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(function () { toast('Copied'); }, function () { toast('Copy failed. Select the text and copy it by hand.', 'warn'); });
      }
    });
  }
  function saveFile(name, data, type) {
    var blob = data instanceof Blob ? data : new Blob([typeof data === 'string' ? data : JSON.stringify(data, null, 2)], { type: type || 'application/json' });
    var url = URL.createObjectURL(blob);
    var a = h('a', { href: url, download: name, class: 'lba-hide' });
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 4000);
  }
  function doExport(what, range, format) {
    var path = '/export' + qs({ what: what, range: range, format: format });
    var name = 'lightbrowser-' + what + '-' + range + '-' + fmtDay(new Date()) + '.' + format;
    if (MOCK) return api('GET', path).then(function (d) { saveFile(name, d.body, d.type); });
    return api('GET', path, undefined, { raw: true }).then(function (r) { return r.blob(); }).then(function (b) { saveFile(name, b); });
  }
  function exportBtns(what, getRange) {
    var w = h('div', { class: 'lba-exp', role: 'group', 'aria-label': 'Export ' + what });
    ['csv', 'json'].forEach(function (f) {
      var b = btn(f.toUpperCase(), { icon: 'down', small: true, title: 'Export ' + what + ' as ' + f.toUpperCase() });
      b.addEventListener('click', function () { busy(b, doExport(what, getRange(), f), 'Export ready').catch(function () { /* toasted */ }); });
      w.appendChild(b);
    });
    return w;
  }

  // ---------- forms ----------
  var RX = {
    email: /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/,
    host: /^(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z][a-z0-9-]{0,62}$/i,
    version: /^\d+\.\d+(?:\.\d+)?(?:[-+][0-9A-Za-z.]+)?$/,
    country: /^[A-Z]{2}$/,
    key: /^[a-z0-9_]{2,32}$/
  };
  function validCidr(s) {
    var m = String(s).trim().match(/^([^/]+)\/(\d{1,3})$/);
    if (!m) return false;
    var ip = m[1], bits = +m[2];
    if (/^\d{1,3}(\.\d{1,3}){3}$/.test(ip)) return bits <= 32 && ip.split('.').every(function (x) { return +x <= 255; });
    if (/^[0-9a-f:]+$/i.test(ip) && ip.indexOf(':') >= 0) return bits <= 128 && (ip.match(/::/g) || []).length <= 1;
    return false;
  }
  function makeForm(fields, opt) {
    opt = opt || {};
    var inputs = {}, errs = {};
    var el = h('div', { class: 'lba-form' + (opt.cols ? ' cols' : '') });
    fields.forEach(function (f) {
      var id = 'f-' + f.name + '-' + Math.random().toString(36).slice(2, 7);
      var inp, t = f.type || 'text';
      if (t === 'textarea') inp = h('textarea', { class: 'lba-input' + (f.mono ? ' mono' : ''), rows: f.rows || 4, spellcheck: !f.mono });
      else if (t === 'select') inp = selectEl(f.options || [], f.value, { label: f.label });
      else if (t === 'checkbox') inp = h('input', { type: 'checkbox', class: 'lba-cb' });
      else inp = h('input', { class: 'lba-input' + (f.mono ? ' mono' : ''), type: t === 'tags' || t === 'host' ? 'text' : t === 'datetime' ? 'datetime-local' : t, autocomplete: f.autocomplete || 'off', spellcheck: false });
      inp.id = id;
      if (f.placeholder) inp.placeholder = f.placeholder;
      if (f.min != null) inp.min = f.min;
      if (f.max != null) inp.max = f.max;
      if (f.step != null) inp.step = f.step;
      if (f.maxlength) inp.maxLength = f.maxlength;
      if (f.disabled || opt.readOnly) inp.disabled = true;
      if (f.inputmode) inp.setAttribute('inputmode', f.inputmode);
      setVal(inp, f, f.value);
      var err = h('span', { class: 'lba-ferr', id: id + '-e', 'aria-live': 'polite' });
      inp.setAttribute('aria-describedby', id + '-e');
      inp.addEventListener('input', function () { if (err.textContent) { err.textContent = ''; inp.removeAttribute('aria-invalid'); } if (opt.onInput) opt.onInput(); });
      inp.addEventListener('change', function () { if (opt.onInput) opt.onInput(); });
      var row;
      if (t === 'checkbox') row = h('div', { class: 'lba-field check' + (f.full ? ' full' : '') }, h('label', { class: 'lba-check', htmlFor: id }, inp, h('span', null, f.label)), f.hint ? h('span', { class: 'lba-hint' }, f.hint) : null, err);
      else row = h('div', { class: 'lba-field' + (f.full || t === 'textarea' ? ' full' : '') },
        h('label', { class: 'lba-flabel', htmlFor: id }, f.label, f.required ? h('span', { class: 'lba-req', 'aria-hidden': 'true' }, ' *') : null),
        inp, f.hint ? h('span', { class: 'lba-hint' }, f.hint) : null, err);
      inputs[f.name] = inp; errs[f.name] = err;
      el.appendChild(row);
    });
    function setVal(inp, f, v) {
      var t = f.type || 'text';
      if (t === 'checkbox') inp.checked = !!v;
      else if (t === 'tags') inp.value = Array.isArray(v) ? v.join(', ') : v || '';
      else if (t === 'datetime') inp.value = v ? isoLocal(v) : '';
      else inp.value = v == null ? '' : v;
    }
    function getVal(f) {
      var inp = inputs[f.name], t = f.type || 'text';
      if (t === 'checkbox') return inp.checked;
      if (t === 'number') return inp.value === '' ? null : Number(inp.value);
      if (t === 'tags') return inp.value.split(',').map(function (x) { return x.trim(); }).filter(Boolean);
      if (t === 'datetime') { if (!inp.value) return null; var d = new Date(inp.value); return isNaN(d) ? 'invalid' : d.toISOString(); }
      if (t === 'password') return inp.value;
      return inp.value.trim();
    }
    function values() { var o = {}; fields.forEach(function (f) { o[f.name] = getVal(f); }); return o; }
    function check(f, v, all) {
      var t = f.type || 'text', empty = v == null || v === '' || (Array.isArray(v) && !v.length);
      if (f.required && (empty || (t === 'checkbox' && !v))) return 'Required.';
      if (empty) return f.validate ? f.validate(v, all) : '';
      if (t === 'email' && !RX.email.test(v)) return 'Enter a valid email address.';
      if (t === 'host' && !RX.host.test(v)) return 'Enter a domain like example.com, without http or a path.';
      if (t === 'number') { if (isNaN(v)) return 'Enter a number.'; if (f.min != null && v < f.min) return 'Must be ' + f.min + ' or more.'; if (f.max != null && v > f.max) return 'Must be ' + f.max + ' or less.'; }
      if (t === 'datetime' && v === 'invalid') return 'Enter a valid date and time.';
      if (f.minlength && String(v).length < f.minlength) return 'Use at least ' + f.minlength + ' characters.';
      if (f.maxlength && String(v).length > f.maxlength) return 'Use at most ' + f.maxlength + ' characters.';
      if (f.pattern && !f.pattern.test(v)) return f.patternMsg || 'The format is not valid.';
      return f.validate ? f.validate(v, all) || '' : '';
    }
    function validate() {
      var all = values(), ok = true;
      fields.forEach(function (f) {
        var m = check(f, all[f.name], all);
        errs[f.name].textContent = m || '';
        if (m) { inputs[f.name].setAttribute('aria-invalid', 'true'); if (ok) inputs[f.name].focus(); ok = false; }
        else inputs[f.name].removeAttribute('aria-invalid');
      });
      return ok;
    }
    return {
      el: el, values: values, validate: validate, input: function (n) { return inputs[n]; },
      set: function (n, v) { var f = fields.filter(function (x) { return x.name === n; })[0]; if (f) setVal(inputs[n], f, v); },
      error: function (n, m) { if (errs[n]) { errs[n].textContent = m; inputs[n].setAttribute('aria-invalid', 'true'); inputs[n].focus(); } }
    };
  }
  // modal with a form: onSubmit(values) returns a Promise
  function formModal(title, fields, onSubmit, opt) {
    opt = opt || {};
    var m = modal(title, { sub: opt.sub, wide: opt.wide });
    var f = makeForm(fields, { cols: opt.cols });
    var formEl = h('form', { novalidate: true, class: 'lba-mform' }, f.el);
    m.body.appendChild(formEl);
    if (opt.extra) m.body.appendChild(opt.extra(f));
    var ok = btn(opt.ok || 'Save', { kind: opt.danger ? 'danger' : 'primary' });
    var cancel = btn('Cancel', { onClick: m.close });
    function submit(e) {
      if (e) e.preventDefault();
      if (!f.validate()) return;
      busy(ok, Promise.resolve(onSubmit(f.values(), f, m)), opt.okMsg).then(function (r) { if (r !== false) m.close(); }, function (err) {
        if (err && err.data && err.data.field) f.error(err.data.field, err.message);
      });
    }
    formEl.addEventListener('submit', submit);
    ok.addEventListener('click', submit);
    m.foot.appendChild(cancel); m.foot.appendChild(ok);
    setTimeout(function () { var i = m.body.querySelector('input:not([disabled]), textarea, select'); if (i) i.focus(); }, 40);
    return { modal: m, form: f };
  }

  // ---------- data table ----------
  /* o.columns: [{key, label, num, sort (true for client, 'name' for server), render(row), text(row)}]
     o.load(params) -> Promise of array or {items,total}. o.server: paging, search and sort happen on the server. */
  function dataTable(o) {
    var st = { q: '', sort: o.sort ? o.sort[0] : null, dir: o.sort ? o.sort[1] : 'desc', page: 0, size: o.pageSize || 25, all: [], total: 0, items: [], loading: false, seq: 0 };
    var root = h('div', { class: 'lba-table' });
    var search = o.search === false ? null : h('input', { type: 'search', class: 'lba-input lba-search', placeholder: o.placeholder || 'Search', 'aria-label': o.placeholder || 'Search' });
    var count = h('span', { class: 'lba-tcount' });
    var bar = h('div', { class: 'lba-tbar' }, search ? h('div', { class: 'lba-sbox' }, icon('search', 15), search) : null, o.toolbar || null, h('span', { class: 'lba-grow' }), count, o.actions || null);
    var thead = h('thead'), tbody = h('tbody');
    var tbl = h('table', { class: 'lba-t' + (o.compact ? ' compact' : '') }, o.caption ? h('caption', { class: 'lba-sr' }, o.caption) : null, thead, tbody);
    var pager = h('div', { class: 'lba-pager' });
    if (search || o.toolbar || o.actions) root.appendChild(bar);
    root.appendChild(h('div', { class: 'lba-twrap' }, tbl));
    root.appendChild(pager);

    function head() {
      clear(thead);
      var tr = h('tr');
      o.columns.forEach(function (c) {
        var th = h('th', { class: (c.num ? 'num' : '') + (c.cls ? ' ' + c.cls : ''), scope: 'col' });
        if (c.sort) {
          var active = st.sort === (c.sort === true ? c.key : c.sort);
          th.setAttribute('aria-sort', active ? (st.dir === 'asc' ? 'ascending' : 'descending') : 'none');
          var b = h('button', { type: 'button', class: 'lba-sortb' + (active ? ' on' : '') }, c.label, h('span', { class: 'lba-sarr', 'aria-hidden': 'true' }, active ? (st.dir === 'asc' ? '▲' : '▼') : '⇅'));
          b.addEventListener('click', function () {
            var k = c.sort === true ? c.key : c.sort;
            if (st.sort === k) st.dir = st.dir === 'asc' ? 'desc' : 'asc'; else { st.sort = k; st.dir = c.num || c.date ? 'desc' : 'asc'; }
            st.page = 0; head();
            if (o.server) fetchData(); else view();
          });
          th.appendChild(b);
        } else th.textContent = c.label;
        tr.appendChild(th);
      });
      thead.appendChild(tr);
    }
    function textOf(c, r) { if (c.text) return String(c.text(r)); var v = r[c.key]; return v == null ? '' : String(v); }
    function sortVal(c, r) { if (c.value) return c.value(r); var v = r[c.key]; if (c.date) { var d = toDate(v); return d ? d.getTime() : 0; } return v == null ? '' : v; }
    function view() {
      var items;
      if (o.server) items = st.items;
      else {
        var q = st.q.toLowerCase();
        var rows = q ? st.all.filter(function (r) { return o.columns.some(function (c) { return textOf(c, r).toLowerCase().indexOf(q) >= 0; }) || (o.searchText && o.searchText(r).toLowerCase().indexOf(q) >= 0); }) : st.all.slice();
        if (o.filter) rows = rows.filter(o.filter);
        if (st.sort) {
          var col = o.columns.filter(function (c) { return (c.sort === true ? c.key : c.sort) === st.sort; })[0];
          if (col) rows.sort(function (a, b) {
            var x = sortVal(col, a), y = sortVal(col, b);
            var r = typeof x === 'number' && typeof y === 'number' ? x - y : String(x).localeCompare(String(y), 'en', { numeric: true });
            return st.dir === 'asc' ? r : -r;
          });
        }
        st.total = rows.length;
        if (st.page * st.size >= st.total) st.page = Math.max(0, Math.ceil(st.total / st.size) - 1);
        items = rows.slice(st.page * st.size, st.page * st.size + st.size);
      }
      clear(tbody);
      if (!items.length) {
        tbody.appendChild(h('tr', null, h('td', { colSpan: o.columns.length, class: 'lba-tdempty' }, emptyState(st.q ? 'No results for this search.' : o.empty || 'Nothing here yet.'))));
      }
      items.forEach(function (r) {
        var tr = h('tr', { class: o.rowClass ? o.rowClass(r) : '' });
        if (o.onRow) {
          tr.classList.add('click'); tr.tabIndex = 0;
          tr.addEventListener('click', function (e) { if (e.target.closest('button, a, input, select, label')) return; o.onRow(r, self); });
          tr.addEventListener('keydown', function (e) { if (e.key === 'Enter' && e.target === tr) o.onRow(r, self); });
        }
        o.columns.forEach(function (c) {
          var td = h('td', { class: (c.num ? 'num' : '') + (c.cls ? ' ' + c.cls : '') });
          td.setAttribute('data-label', c.label);
          add(td, c.render ? c.render(r, self) : textOf(c, r));
          tr.appendChild(td);
        });
        tbody.appendChild(tr);
      });
      renderPager();
    }
    function renderPager() {
      clear(pager);
      var from = st.total ? st.page * st.size + 1 : 0, to = Math.min(st.total, (st.page + 1) * st.size);
      count.textContent = num(st.total) + (st.total === 1 ? ' row' : ' rows');
      var pages = Math.max(1, Math.ceil(st.total / st.size));
      pager.appendChild(h('span', { class: 'lba-pinfo' }, num(from) + ' to ' + num(to) + ' of ' + num(st.total)));
      pager.appendChild(h('span', { class: 'lba-grow' }));
      pager.appendChild(h('label', { class: 'lba-psize' }, 'Rows', selectEl([10, 25, 50, 100], st.size, { small: true, label: 'Rows per page', onChange: function (v) { st.size = +v; st.page = 0; if (o.server) fetchData(); else view(); } })));
      var prev = btn('', { icon: 'up', small: true, aria: 'Previous page', disabled: st.page === 0 });
      prev.classList.add('rot');
      var next = btn('', { icon: 'dn', small: true, aria: 'Next page', disabled: st.page >= pages - 1 });
      next.classList.add('rot');
      prev.addEventListener('click', function () { st.page--; if (o.server) fetchData(); else view(); });
      next.addEventListener('click', function () { st.page++; if (o.server) fetchData(); else view(); });
      pager.appendChild(prev);
      pager.appendChild(h('span', { class: 'lba-pnum' }, 'Page ' + (st.page + 1) + ' of ' + pages));
      pager.appendChild(next);
    }
    function skeletonRows() {
      clear(tbody);
      for (var i = 0; i < Math.min(st.size, 8); i++) {
        var tr = h('tr', { class: 'lba-skrow' });
        o.columns.forEach(function () { tr.appendChild(h('td', null, h('span', { class: 'lba-skc' }))); });
        tbody.appendChild(tr);
      }
    }
    function fetchData() {
      var my = ++st.seq;
      skeletonRows();
      tbl.setAttribute('aria-busy', 'true');
      var params = { q: st.q, sort: st.sort, dir: st.dir, limit: st.size, offset: st.page * st.size };
      return Promise.resolve().then(function () { return o.load(params); }).then(function (d) {
        if (my !== st.seq) return;
        tbl.removeAttribute('aria-busy');
        var L = listOf(d);
        if (o.server) { st.items = L.items; st.total = L.total; } else { st.all = L.items; }
        view();
      }, function (e) {
        if (my !== st.seq) return;
        tbl.removeAttribute('aria-busy');
        clear(tbody); clear(pager); count.textContent = '';
        tbody.appendChild(h('tr', null, h('td', { colSpan: o.columns.length, class: 'lba-tdempty' }, errorState(e, fetchData))));
      });
    }
    if (search) search.addEventListener('input', debounce(function () { st.q = search.value.trim(); st.page = 0; if (o.server) fetchData(); else view(); }, o.server ? 350 : 120));
    var self = {
      el: root, reload: fetchData, refresh: view,
      rows: function () { return st.all; },
      update: function (pred, patch) { (o.server ? st.items : st.all).forEach(function (r) { if (pred(r)) Object.assign(r, patch); }); view(); },
      remove: function (pred) { st.all = st.all.filter(function (r) { return !pred(r); }); st.items = st.items.filter(function (r) { return !pred(r); }); if (o.server) st.total = Math.max(0, st.total - 1); view(); },
      resetPage: function () { st.page = 0; }
    };
    head();
    fetchData();
    return self;
  }

  // ---------- charts (hand-written SVG) ----------
  function niceMax(v) {
    v = Math.max(1, v);
    var mag = Math.pow(10, Math.floor(Math.log(v) / Math.LN10)), steps = [1, 2, 2.5, 5, 10];
    for (var m = mag / 10; m <= mag * 10; m *= 10) for (var j = 0; j < steps.length; j++) {
      var step = steps[j] * m, n = Math.ceil(v / step - 1e-9);
      if (n >= 3 && n <= 5 && (step >= 1 || v < 3)) return [n * step, step];
    }
    return [v, v / 4];
  }
  function chartWrap(svg, legend) {
    var tip = h('div', { class: 'lba-tip', role: 'status', hidden: true });
    var w = h('div', { class: 'lba-chart' }, legend || null, h('div', { class: 'lba-cplot' }, svg, tip));
    w.tip = tip;
    return w;
  }
  function legendEl(series) {
    return h('ul', { class: 'lba-legend' }, series.map(function (s) { return h('li', null, h('i', { class: 'sw s-' + (s.cls || 'lb') }), s.name); }));
  }
  function showTip(wrap, plot, x, y, nodes) {
    var tip = wrap.tip;
    clear(tip); add(tip, nodes); tip.hidden = false;
    var pw = plot.clientWidth, tw = tip.offsetWidth;
    var left = Math.min(Math.max(4, x + 14), pw - tw - 4);
    if (x + 14 + tw > pw) left = Math.max(4, x - tw - 14);
    tip.style.left = left + 'px';
    tip.style.top = Math.max(0, y - 10) + 'px';
  }
  /* line chart: o.labels (days), o.series [{name, cls, values}], o.fmt, o.height */
  function lineChart(o) { return responsive(lineChart0, o); }
  function columnChart(o) { return responsive(columnChart0, o); }
  function barChart(o) { return responsive(barChart0, o); }
  function heatmap(c) { return responsive(heatmap0, c); }
  function responsive(fn, o) {
    var box = h('div', { class: 'lba-chartbox' }), lastW = 0;
    function draw(w) { if (Math.abs(w - lastW) < 6) return; lastW = w; clear(box); box.appendChild(fn(o, w)); }
    if (window.ResizeObserver) new ResizeObserver(function (es) { var w = Math.floor(es[0].contentRect.width); if (w > 0) draw(w); }).observe(box);
    else draw(600);
    return box;
  }
  function lineChart0(o, cw) {
    var W = Math.max(260, cw || 600), H = o.height || 230, L = 44, R = 22, T = 12, B = 28;
    var n = o.labels.length, pw = W - L - R, ph = H - T - B;
    var mx = 0;
    o.series.forEach(function (s) { s.values.forEach(function (v) { if (v > mx) mx = v; }); });
    var nm = niceMax(mx), top = nm[0], step = nm[1], fmt = o.fmt || compact;
    function X(i) { return L + (n <= 1 ? pw / 2 : i * pw / (n - 1)); }
    function Y(v) { return T + ph - (v / top) * ph; }
    var svg = sv('svg', { class: 'lba-svg', viewBox: '0 0 ' + W + ' ' + H, role: 'img', 'aria-label': o.label || 'Line chart' });
    for (var g = 0; g <= top + 1e-9; g += step) {
      svg.appendChild(sv('line', { class: 'g', x1: L, x2: W - R, y1: Y(g), y2: Y(g) }));
      svg.appendChild(sv('text', { class: 'yt', x: L - 8, y: Y(g) + 4 }, fmt(g)));
    }
    var ticks = Math.min(n, W < 500 ? 4 : 7);
    for (var t = 0; t < ticks; t++) {
      var i = ticks === 1 ? 0 : Math.round(t * (n - 1) / (ticks - 1));
      svg.appendChild(sv('text', { class: 'xt', x: X(i), y: H - 8 }, o.xfmt ? o.xfmt(o.labels[i]) : shortDay(o.labels[i])));
    }
    o.series.forEach(function (s, si) {
      var d = s.values.map(function (v, i) { return (i ? 'L' : 'M') + X(i).toFixed(1) + ' ' + Y(v).toFixed(1); }).join(' ');
      if (o.area && si === 0 && n > 1) svg.appendChild(sv('path', { class: 'area s-' + s.cls, d: d + ' L' + X(n - 1) + ' ' + Y(0) + ' L' + X(0) + ' ' + Y(0) + ' Z' }));
      svg.appendChild(sv('path', { class: 'ln s-' + s.cls, d: d, fill: 'none' }));
    });
    var guide = sv('line', { class: 'guide', y1: T, y2: T + ph, x1: 0, x2: 0, visibility: 'hidden' });
    svg.appendChild(guide);
    var dots = o.series.map(function (s) { var c = sv('circle', { class: 'dot s-' + s.cls, r: 4, cx: 0, cy: 0, visibility: 'hidden' }); svg.appendChild(c); return c; });
    var hit = sv('rect', { class: 'hit', x: L, y: T, width: pw, height: ph, tabindex: 0, 'aria-label': 'Chart values. Use arrow keys.' });
    svg.appendChild(hit);
    var wrap = chartWrap(svg, o.legend === false ? null : legendEl(o.series));
    var cur = -1;
    function at(i) {
      if (i < 0 || i >= n) return;
      cur = i;
      guide.setAttribute('x1', X(i)); guide.setAttribute('x2', X(i)); guide.setAttribute('visibility', 'visible');
      o.series.forEach(function (s, k) { dots[k].setAttribute('cx', X(i)); dots[k].setAttribute('cy', Y(s.values[i] || 0)); dots[k].setAttribute('visibility', 'visible'); });
      var plot = svg.parentNode, sc = plot.clientWidth / W;
      showTip(wrap, plot, X(i) * sc, Y(Math.max.apply(null, o.series.map(function (s) { return s.values[i] || 0; }))) * sc,
        [h('b', null, o.tipLabel ? o.tipLabel(o.labels[i]) : fmtDay(o.labels[i] + (String(o.labels[i]).length === 10 ? 'T00:00:00' : ''))),
          o.series.map(function (s) { return h('span', { class: 'tr' }, h('i', { class: 'sw s-' + s.cls }), s.name, h('em', null, (o.tipFmt || num)(s.values[i] || 0))); }), o.tipExtra ? o.tipExtra(i) : null]);
    }
    function hide() { guide.setAttribute('visibility', 'hidden'); dots.forEach(function (d) { d.setAttribute('visibility', 'hidden'); }); wrap.tip.hidden = true; }
    hit.addEventListener('pointermove', function (e) {
      var r = svg.getBoundingClientRect(), x = (e.clientX - r.left) * W / r.width;
      at(Math.round((x - L) / (pw / Math.max(1, n - 1))));
    });
    hit.addEventListener('pointerleave', hide);
    hit.addEventListener('blur', hide);
    hit.addEventListener('focus', function () { at(cur < 0 ? n - 1 : cur); });
    hit.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') { e.preventDefault(); at(Math.max(0, cur - 1)); }
      if (e.key === 'ArrowRight') { e.preventDefault(); at(Math.min(n - 1, cur + 1)); }
    });
    return wrap;
  }
  /* vertical columns: o.labels, o.values, o.cls */
  function columnChart0(o, cw) {
    var W = Math.max(260, cw || 600), H = o.height || 190, L = 44, R = 22, T = 12, B = 28;
    var n = o.labels.length, pw = W - L - R, ph = H - T - B;
    var nm = niceMax(Math.max.apply(null, o.values.concat([1]))), top = nm[0], step = nm[1];
    var svg = sv('svg', { class: 'lba-svg', viewBox: '0 0 ' + W + ' ' + H, role: 'img', 'aria-label': o.label || 'Column chart' });
    function Y(v) { return T + ph - v / top * ph; }
    for (var g = 0; g <= top + 1e-9; g += step) {
      svg.appendChild(sv('line', { class: 'g', x1: L, x2: W - R, y1: Y(g), y2: Y(g) }));
      svg.appendChild(sv('text', { class: 'yt', x: L - 8, y: Y(g) + 4 }, compact(g)));
    }
    var bw = pw / n, gap = Math.min(4, bw * 0.25);
    var wrap = chartWrap(svg, o.legendName && !o.noLegend ? legendEl([{ name: o.legendName, cls: o.cls }]) : null);
    var ticks = Math.min(n, 7);
    for (var t = 0; t < ticks; t++) {
      var ti = ticks === 1 ? 0 : Math.round(t * (n - 1) / (ticks - 1));
      svg.appendChild(sv('text', { class: 'xt', x: L + ti * bw + bw / 2, y: H - 8 }, o.xfmt ? o.xfmt(o.labels[ti]) : shortDay(o.labels[ti])));
    }
    o.values.forEach(function (v, i) {
      var x = L + i * bw + gap / 2, y = Y(v);
      var gEl = sv('g', { class: 'col', tabindex: n <= 60 ? 0 : -1 });
      gEl.appendChild(sv('rect', { class: 'colbg', x: L + i * bw, y: T, width: bw, height: ph }));
      gEl.appendChild(sv('rect', { class: 'bar s-' + (o.cls || 'lb'), x: x, y: y, width: Math.max(1, bw - gap), height: Math.max(0, T + ph - y), rx: Math.min(3, bw / 4) }));
      function show() {
        var plot = svg.parentNode, sc = plot.clientWidth / W;
        showTip(wrap, plot, (x + bw / 2) * sc, y * sc, [h('b', null, o.tipLabel ? o.tipLabel(o.labels[i]) : fmtDay(o.labels[i] + 'T00:00:00')), h('span', { class: 'tr' }, h('i', { class: 'sw s-' + (o.cls || 'lb') }), o.legendName || o.name || 'Value', h('em', null, num(v)))]);
      }
      gEl.addEventListener('pointerenter', show);
      gEl.addEventListener('focus', show);
      gEl.addEventListener('pointerleave', function () { wrap.tip.hidden = true; });
      gEl.addEventListener('blur', function () { wrap.tip.hidden = true; });
      svg.appendChild(gEl);
    });
    return wrap;
  }
  /* horizontal bars: o.items [{label, value}], o.cls or o.cycle */
  function barChart0(o, cw) {
    var items = o.items.slice(0, o.max || 10);
    var W = Math.max(240, cw || 360), rowH = 26, L = o.labelW || 96, R = 50, H = Math.max(rowH, items.length * rowH) + 4;
    var mx = Math.max.apply(null, items.map(function (x) { return x.value; }).concat([1]));
    var total = o.total || items.reduce(function (s, x) { return s + x.value; }, 0) || 1;
    var svg = sv('svg', { class: 'lba-svg bars', viewBox: '0 0 ' + W + ' ' + H, role: 'img', 'aria-label': o.label || 'Bar chart' });
    var wrap = chartWrap(svg, null);
    var cyc = ['lb', 'a', 'b', 'ink'];
    items.forEach(function (it, i) {
      var y = i * rowH + 4, bw = Math.max(2, (W - L - R) * it.value / mx), cls = o.cycle ? cyc[i % cyc.length] : o.cls || 'lb';
      var g = sv('g', { class: 'hb', tabindex: 0 });
      g.appendChild(sv('rect', { class: 'colbg', x: 0, y: y - 2, width: W, height: rowH }));
      g.appendChild(sv('text', { class: 'bl', x: 0, y: y + 15 }, cut(it.label, 17)));
      g.appendChild(sv('rect', { class: 'bar s-' + cls, x: L, y: y + 4, width: bw, height: rowH - 14, rx: 3 }));
      g.appendChild(sv('text', { class: 'bv', x: L + bw + 8, y: y + 15 }, compact(it.value)));
      function show() {
        var plot = svg.parentNode, sc = plot.clientWidth / W;
        showTip(wrap, plot, (L + bw) * sc, y * sc, [h('b', null, it.label), h('span', { class: 'tr' }, h('i', { class: 'sw s-' + cls }), o.unit || 'Users', h('em', null, num(it.value))), h('span', { class: 'tr' }, 'Share', h('em', null, pct(it.value / total)))]);
      }
      g.addEventListener('pointerenter', show); g.addEventListener('focus', show);
      g.addEventListener('pointerleave', function () { wrap.tip.hidden = true; }); g.addEventListener('blur', function () { wrap.tip.hidden = true; });
      svg.appendChild(g);
    });
    if (!items.length) return emptyState('No data for this range.');
    return wrap;
  }
  /* retention heatmap: cohorts [{week, size, d1, d7, d30}] */
  function heatmap0(cohorts, cw) {
    var cols = [['d1', 'Day 1'], ['d7', 'Day 7'], ['d30', 'Day 30']];
    var W = Math.max(260, Math.min(cw || 380, 560)), L = 112, T = 24, cw = (W - L) / cols.length, rh = 26, H = T + cohorts.length * rh + 2;
    var svg = sv('svg', { class: 'lba-svg heat', viewBox: '0 0 ' + W + ' ' + H, role: 'img', 'aria-label': 'Retention by weekly cohort' });
    var wrap = chartWrap(svg, null);
    svg.appendChild(sv('text', { class: 'hh', x: 0, y: 14 }, 'Cohort'));
    cols.forEach(function (c, j) { svg.appendChild(sv('text', { class: 'hh mid', x: L + j * cw + cw / 2, y: 14 }, c[1])); });
    function rate(c, k) { var v = c[k]; if (v == null) return null; return c.size ? Math.min(1, v / c.size) : 0; }
    cohorts.forEach(function (c, i) {
      var y = T + i * rh;
      svg.appendChild(sv('text', { class: 'bl', x: 0, y: y + 17 }, shortDay(c.week)));
      svg.appendChild(sv('text', { class: 'bl dim', x: 58, y: y + 17 }, compact(c.size)));
      cols.forEach(function (col, j) {
        var r = rate(c, col[0]);
        var g = sv('g', { class: 'hc', tabindex: 0 });
        var x = L + j * cw;
        if (r == null) {
          g.appendChild(sv('rect', { class: 'cell none', x: x + 1, y: y + 1, width: cw - 2, height: rh - 2, rx: 3 }));
        } else {
          g.appendChild(sv('rect', { class: 'cell', x: x + 1, y: y + 1, width: cw - 2, height: rh - 2, rx: 3, 'fill-opacity': (0.12 + Math.min(1, r / 0.6) * 0.88).toFixed(2) }));
          g.appendChild(sv('text', { class: 'cv' + (r > 0.33 ? ' on' : ''), x: x + cw / 2, y: y + 17 }, pct(r, 0)));
        }
        function show() {
          var plot = svg.parentNode, sc = plot.clientWidth / W;
          showTip(wrap, plot, (x + cw / 2) * sc, y * sc, [h('b', null, 'Week of ' + fmtDay(c.week + 'T00:00:00')), h('span', { class: 'tr' }, 'Signups', h('em', null, num(c.size))), h('span', { class: 'tr' }, col[1] + ' retained', h('em', null, r == null ? 'Not yet' : pct(r)))]);
        }
        g.addEventListener('pointerenter', show); g.addEventListener('focus', show);
        g.addEventListener('pointerleave', function () { wrap.tip.hidden = true; }); g.addEventListener('blur', function () { wrap.tip.hidden = true; });
        svg.appendChild(g);
      });
    });
    return wrap;
  }
  /* stacked columns: o.labels, o.pos [{name, cls, values}] stack up from 0, o.neg {name, cls, values} stacks down */
  function stackChart(o) { return responsive(stackChart0, o); }
  function stackChart0(o, cw) {
    var W = Math.max(260, cw || 600), H = o.height || 230, L = 44, R = 12, T = 12, B = 28;
    var n = o.labels.length, pw = W - L - R, ph = H - T - B;
    var posSum = o.labels.map(function (_, i) { return o.pos.reduce(function (s, x) { return s + (x.values[i] || 0); }, 0); });
    var negMax = o.neg ? Math.max.apply(null, o.neg.values.concat([0])) : 0;
    var nm = niceMax(Math.max.apply(null, posSum.concat([1]))), top = nm[0], step = nm[1];
    var bot = negMax ? Math.ceil(negMax / step - 1e-9) * step : 0, span = top + bot;
    function Y(v) { return T + (top - v) / span * ph; }
    var svg = sv('svg', { class: 'lba-svg', viewBox: '0 0 ' + W + ' ' + H, role: 'img', 'aria-label': o.label || 'Stacked column chart' });
    for (var g = -bot; g <= top + 1e-9; g += step) {
      svg.appendChild(sv('line', { class: Math.abs(g) < 1e-9 ? 'g zero' : 'g', x1: L, x2: W - R, y1: Y(g), y2: Y(g) }));
      svg.appendChild(sv('text', { class: 'yt', x: L - 8, y: Y(g) + 4 }, g < 0 ? '-' + compact(-g) : compact(g)));
    }
    var all = o.pos.concat(o.neg ? [o.neg] : []);
    var wrap = chartWrap(svg, legendEl(all));
    var bw = pw / n, gap = Math.max(2, Math.min(14, bw * 0.32)), barW = Math.max(2, bw - gap);
    var every = Math.max(1, Math.ceil(n / (W < 500 ? 4 : 7)));
    for (var ti = (n - 1) % every; ti < n; ti += every) {
      svg.appendChild(sv('text', { class: 'xt', x: L + ti * bw + bw / 2, y: H - 8 }, o.xfmt ? o.xfmt(o.labels[ti]) : shortDay(o.labels[ti])));
    }
    o.labels.forEach(function (lab, i) {
      var x = L + i * bw + gap / 2, gEl = sv('g', { class: 'col', tabindex: 0 });
      gEl.appendChild(sv('rect', { class: 'colbg', x: L + i * bw, y: T, width: bw, height: ph }));
      var acc = 0;
      o.pos.forEach(function (s) {
        var v = s.values[i] || 0; if (v <= 0) return;
        var y1 = Y(acc + v), y0 = Y(acc) - (acc ? 2 : 0);
        gEl.appendChild(sv('rect', { class: 'bar s-' + s.cls, x: x, y: y1, width: barW, height: Math.max(1, y0 - y1), rx: 2 }));
        acc += v;
      });
      if (o.neg && o.neg.values[i] > 0) {
        var yz = Y(0) + 2, yn = Y(-o.neg.values[i]);
        gEl.appendChild(sv('rect', { class: 'bar s-' + o.neg.cls, x: x, y: yz, width: barW, height: Math.max(1, yn - yz), rx: 2 }));
      }
      function show() {
        var plot = svg.parentNode, sc = plot.clientWidth / W;
        showTip(wrap, plot, (x + barW / 2) * sc, Y(posSum[i]) * sc, [h('b', null, o.tipLabel ? o.tipLabel(lab) : 'Week of ' + fmtDay(String(lab).length === 10 ? lab + 'T00:00:00' : lab)),
          all.map(function (s) { var v = s.values[i] || 0; return h('span', { class: 'tr' }, h('i', { class: 'sw s-' + s.cls }), s.name, h('em', null, (s === o.neg && v ? '-' : '') + num(v))); })]);
      }
      gEl.addEventListener('pointerenter', show); gEl.addEventListener('focus', show);
      gEl.addEventListener('pointerleave', function () { wrap.tip.hidden = true; }); gEl.addEventListener('blur', function () { wrap.tip.hidden = true; });
      svg.appendChild(gEl);
    });
    return wrap;
  }

  // ---------- auth screens ----------
  function authShell(title, sub) {
    var app = clear($('#app'));
    app.className = 'lba-app auth';
    var box = h('div', { class: 'lba-authbox' });
    app.appendChild(h('div', { class: 'lba-auth' },
      h('div', { class: 'lba-authbrand' }, h('img', { src: '/logo.svg', alt: '', width: 28, height: 28 }), h('span', null, 'Light Browser'), h('span', { class: 'lba-pill acc' }, 'Admin')),
      h('h1', null, title), sub ? h('p', { class: 'lba-authsub' }, sub) : null, box,
      MOCK ? h('p', { class: 'lba-mocknote' }, icon('info', 14), 'Demo mode with fake data. Any password and any 6 digit code work. Emails that start with viewer, mod or admin sign in with that role.') : null,
      h('p', { class: 'lba-authfoot' }, 'Protected area. Every action is logged.')));
    return box;
  }
  function msgBox(el, text, kind) { clear(el); if (text) el.appendChild(h('div', { class: 'lba-amsg ' + (kind || 'err'), role: 'alert' }, icon(kind === 'ok' ? 'check' : 'alert', 15), h('span', null, text))); }
  function showAuth(which, msg) {
    S.me = null;
    var box = authShell('Sign in', 'Use your admin email and password. A code from your authenticator app comes next.');
    var m = h('div');
    var f = makeForm([
      { name: 'email', label: 'Email', type: 'email', required: true, autocomplete: 'username', value: MOCK ? 'owner@lightbrowser.net' : '' },
      { name: 'password', label: 'Password', type: 'password', required: true, autocomplete: 'current-password', value: MOCK ? 'demo password' : '' }
    ]);
    var go = btn('Continue', { kind: 'primary', submit: true });
    var form = h('form', { novalidate: true }, m, f.el, h('div', { class: 'lba-arow' }, go));
    box.appendChild(form);
    if (msg) msgBox(m, msg, 'warn');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!f.validate()) return;
      var v = f.values();
      msgBox(m, '');
      busy(go, api('POST', '/auth/login', { email: v.email, password: v.password }, { noAuth: true }), null, true).then(function (d) {
        if (!d || !d.mfa_token) throw apiError(500, 'The server did not ask for a code. Check the backend.');
        showMfa(d.mfa_token, v.email);
      }).catch(function (e) { msgBox(m, e.status === 401 ? 'Email or password is wrong.' : e.status === 503 ? 'Admin API not configured. The server needs ADMIN_JWT_SECRET before anyone can sign in.' : e.message); });
    });
    setTimeout(function () { f.input(MOCK ? 'password' : 'email').focus(); }, 30);
  }
  function codeInput() {
    return h('input', { class: 'lba-input lba-code6', type: 'text', inputmode: 'numeric', autocomplete: 'one-time-code', maxLength: 6, pattern: '[0-9]{6}', placeholder: '000000', 'aria-label': '6 digit code', spellcheck: false });
  }
  function showMfa(token, email, setupInfo) {
    var box = setupInfo ? null : authShell('Enter your code', 'Open your authenticator app and type the 6 digit code for ' + email + '.');
    var target = setupInfo || box;
    var m = h('div');
    var inp = codeInput();
    var go = btn(setupInfo ? 'Confirm and sign in' : 'Sign in', { kind: 'primary', submit: true });
    var form = h('form', { novalidate: true, class: 'lba-mfa' }, m, h('label', { class: 'lba-field' }, h('span', { class: 'lba-flabel' }, 'Code from the app'), inp), h('div', { class: 'lba-arow' }, setupInfo ? null : btn('Back', { onClick: function () { showAuth('login'); } }), go));
    target.appendChild(form);
    inp.addEventListener('input', function () { inp.value = inp.value.replace(/\D/g, '').slice(0, 6); if (inp.value.length === 6) form.requestSubmit(); });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!/^\d{6}$/.test(inp.value)) { msgBox(m, 'The code has 6 digits.'); inp.focus(); return; }
      busy(go, api('POST', '/auth/mfa', { mfa_token: token, code: inp.value }, { noAuth: true }), null, true).then(function (d) {
        finishLogin(d, email);
      }).catch(function (er) { inp.value = ''; inp.focus(); msgBox(m, er.status === 401 ? 'The code is wrong or expired. Try the next code.' : er.status === 503 ? STATUS_TEXT[503] : er.message); });
    });
    if (!setupInfo) target.appendChild(altSignIn(token, email, m, form));
    setTimeout(function () { inp.focus(); }, 30);
  }
  function finishLogin(d, email) {
    if (!d || !d.access) throw apiError(500, 'No session in the answer.');
    setTokens(d.access, d.refresh);
    try { sessionStorage.removeItem('lb-admin-mock-out'); } catch (er) { /* ignore */ }
    startSession(d.admin || { email: email, role: 'viewer' });
    if (location.hash === '#setup' || location.hash === '#login') location.hash = '#dashboard';
  }
  // other ways past the code step: a one time recovery code, or a passkey
  function altSignIn(token, email, m, codeForm) {
    var recForm = null;
    var recB = h('button', { type: 'button', class: 'lba-textbtn' }, icon('key', 14), h('span', null, 'Use a recovery code'));
    var pkB = btn('Use a passkey', { icon: 'lock', small: true });
    recB.addEventListener('click', function () {
      if (recForm) { recForm.querySelector('input').focus(); return; }
      var inp = h('input', { class: 'lba-input lba-reccode', type: 'text', autocomplete: 'off', spellcheck: false, maxLength: 14, placeholder: 'xxxx-xxxx-xx', 'aria-label': 'Recovery code' });
      var go = btn('Sign in with recovery code', { kind: 'primary', submit: true });
      recForm = h('form', { novalidate: true, class: 'lba-mfa' }, h('label', { class: 'lba-field' }, h('span', { class: 'lba-flabel' }, 'Recovery code'), inp,
        h('span', { class: 'lba-hint' }, 'One of the 10 codes you saved. Each code works once.')), h('div', { class: 'lba-arow' }, btn('Use the app code', { onClick: function () { recForm.remove(); recForm = null; codeForm.hidden = false; codeForm.querySelector('input').focus(); } }), go));
      codeForm.hidden = true;
      codeForm.parentNode.insertBefore(recForm, codeForm.nextSibling);
      recForm.addEventListener('submit', function (e) {
        e.preventDefault();
        var v = inp.value.trim().toLowerCase().replace(/\s+/g, '');
        if (/^[a-z2-7]{10}$/.test(v)) v = v.slice(0, 4) + '-' + v.slice(4, 8) + '-' + v.slice(8);
        if (!/^[a-z2-7]{4}-[a-z2-7]{4}-[a-z2-7]{2}$/.test(v)) { msgBox(m, 'A recovery code looks like abcd-efgh-23.'); inp.focus(); return; }
        msgBox(m, '');
        busy(go, api('POST', '/auth/mfa', { mfa_token: token, recovery_code: v }, { noAuth: true }), null, true).then(function (d) { finishLogin(d, email); })
          .catch(function (er) { inp.select(); msgBox(m, er.status === 401 ? 'This recovery code is wrong or was used before.' : er.message); });
      });
      inp.focus();
    });
    pkB.addEventListener('click', function () {
      msgBox(m, '');
      busy(pkB, api('POST', '/auth/passkey/options', { mfa_token: token }, { noAuth: true }).then(passkeyGet).then(function (resp) {
        return api('POST', '/auth/passkey', { mfa_token: token, response: resp }, { noAuth: true });
      }), null, true).then(function (d) { finishLogin(d, email); })
        .catch(function (er) { msgBox(m, er.status === 401 ? 'The passkey was not accepted. Use your code instead.' : er.status === 404 ? 'No passkey is set up for this account.' : er.message); });
    });
    return h('div', { class: 'lba-altauth' }, h('span', { class: 'lba-faint lba-small' }, 'No phone with you?'), recB, pkB);
  }

  // ---------- passkeys (WebAuthn, JSON in @simplewebauthn format) ----------
  function b64uToBuf(s) {
    s = String(s).replace(/-/g, '+').replace(/_/g, '/'); while (s.length % 4) s += '=';
    var bin = atob(s), u = new Uint8Array(bin.length);
    for (var i = 0; i < bin.length; i++) u[i] = bin.charCodeAt(i);
    return u.buffer;
  }
  function bufToB64u(b) {
    var u = new Uint8Array(b), s = '';
    for (var i = 0; i < u.length; i++) s += String.fromCharCode(u[i]);
    return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
  }
  function credList(list) { return (list || []).map(function (c) { return Object.assign({}, c, { id: b64uToBuf(c.id) }); }); }
  function creationOpts(j) {
    var P = window.PublicKeyCredential;
    if (P && P.parseCreationOptionsFromJSON) { try { return P.parseCreationOptionsFromJSON(j); } catch (e) { /* manual below */ } }
    return Object.assign({}, j, { challenge: b64uToBuf(j.challenge), user: Object.assign({}, j.user, { id: b64uToBuf(j.user.id) }), excludeCredentials: credList(j.excludeCredentials) });
  }
  function requestOpts(j) {
    var P = window.PublicKeyCredential;
    if (P && P.parseRequestOptionsFromJSON) { try { return P.parseRequestOptionsFromJSON(j); } catch (e) { /* manual below */ } }
    return Object.assign({}, j, { challenge: b64uToBuf(j.challenge), allowCredentials: credList(j.allowCredentials) });
  }
  function credJSON(c) {
    if (typeof c.toJSON === 'function') { try { return c.toJSON(); } catch (e) { /* manual below */ } }
    var r = c.response, out = { id: c.id, rawId: bufToB64u(c.rawId), type: c.type, clientExtensionResults: c.getClientExtensionResults ? c.getClientExtensionResults() : {}, response: { clientDataJSON: bufToB64u(r.clientDataJSON) } };
    if (c.authenticatorAttachment) out.authenticatorAttachment = c.authenticatorAttachment;
    if (r.attestationObject) { out.response.attestationObject = bufToB64u(r.attestationObject); if (r.getTransports) out.response.transports = r.getTransports(); }
    if (r.authenticatorData) {
      out.response.authenticatorData = bufToB64u(r.authenticatorData); out.response.signature = bufToB64u(r.signature);
      if (r.userHandle) out.response.userHandle = bufToB64u(r.userHandle);
    }
    return out;
  }
  function waError(e) {
    var n = e && e.name;
    if (n === 'NotAllowedError') return apiError(0, 'The passkey prompt was closed or timed out.');
    if (n === 'InvalidStateError') return apiError(0, 'This passkey is already registered.');
    if (n === 'SecurityError') return apiError(0, 'Passkeys only work on lightbrowser.net or localhost over a secure connection.');
    return e && e.status != null ? e : apiError(0, e && e.message ? e.message : 'The passkey did not work.');
  }
  function waReady() {
    if (!window.PublicKeyCredential || !navigator.credentials) return Promise.reject(apiError(0, 'This browser does not support passkeys.'));
    return Promise.resolve();
  }
  function passkeyCreate(d) {
    if (MOCK) return Promise.resolve({ id: 'mock-' + Date.now().toString(36), rawId: 'bW9jaw', type: 'public-key', response: { clientDataJSON: 'e30', attestationObject: 'bW9jaw', transports: ['internal'] }, clientExtensionResults: {} });
    return waReady().then(function () { return navigator.credentials.create({ publicKey: creationOpts(d && d.options ? d.options : d) }); })
      .then(function (c) { if (!c) throw apiError(0, 'No passkey was created.'); return credJSON(c); }, function (e) { throw waError(e); });
  }
  function passkeyGet(d) {
    if (MOCK) return Promise.resolve({ id: 'mock-key', rawId: 'bW9jaw', type: 'public-key', response: { clientDataJSON: 'e30', authenticatorData: 'bW9jaw', signature: 'bW9jaw' }, clientExtensionResults: {} });
    return waReady().then(function () { return navigator.credentials.get({ publicKey: requestOpts(d && d.options ? d.options : d) }); })
      .then(function (c) { if (!c) throw apiError(0, 'No passkey was chosen.'); return credJSON(c); }, function (e) { throw waError(e); });
  }
  // ---------- shell and routing ----------
  var SECTIONS = [
    { group: 'Overview', id: 'dashboard', label: 'Dashboard', icon: 'grid', render: secDashboard },
    { group: 'Overview', id: 'analytics', label: 'Analytics', icon: 'chart', render: secAnalytics },
    { group: 'Overview', id: 'alerts', label: 'Alerts', icon: 'bell', render: secAlerts },
    { group: 'People', id: 'users', label: 'Users', icon: 'users', render: secUsers },
    { group: 'People', id: 'security', label: 'Security', icon: 'shield', render: secSecurity },
    { group: 'People', id: 'audit', label: 'Audit log', icon: 'list', render: secAudit },
    { group: 'People', id: 'reports', label: 'Vulnerability reports', icon: 'bug', render: secReports },
    { group: 'Sites', id: 'sites', label: 'Site pool', icon: 'globe', render: secSites },
    { group: 'Sites', id: 'categories', label: 'Categories', icon: 'tag', render: secCategories },
    { group: 'Sites', id: 'sensitive', label: 'Sensitive domains', icon: 'eyeoff', render: secSensitive },
    { group: 'Sites', id: 'report', label: 'Report', icon: 'chart', render: secReport },
    { group: 'Sites', id: 'trends', label: 'Trends', icon: 'trend', render: secTrends },
    { group: 'Sites', id: 'newtab', label: 'Recommendations / New tab', icon: 'star', render: secNewtab },
    { group: 'Browser', id: 'filters', label: 'Filters', icon: 'filter', render: secFilters },
    { group: 'Browser', id: 'releases', label: 'Releases & updates', icon: 'box', render: secReleases },
    { group: 'Browser', id: 'crashes', label: 'Crashes', icon: 'zap', render: secCrashes },
    { group: 'Browser', id: 'flags', label: 'Feature flags', icon: 'flag', render: secFlags },
    { group: 'Browser', id: 'announcements', label: 'Announcements', icon: 'mega', render: secAnnouncements },
    { group: 'Browser', id: 'email', label: 'Email', icon: 'mail', render: secEmail, min: 'admin' },
    { group: 'Browser', id: 'ai', label: 'AI & MCP', icon: 'spark', render: secAi },
    { group: 'Support', id: 'feedback', label: 'Feedback', icon: 'chat', render: secFeedback },
    { group: 'Support', id: 'content', label: 'Website content', icon: 'file', render: secContent },
    { group: 'System', id: 'server', label: 'Server', icon: 'server', render: secServer },
    { group: 'System', id: 'backups', label: 'Backups', icon: 'db', render: secBackups, min: 'owner' },
    { group: 'System', id: 'admins', label: 'Admins', icon: 'key', render: secAdmins, min: 'owner' },
    { group: 'System', id: 'account', label: 'My account', icon: 'user', render: secAccount }
  ];
  function runLeave() { var l = S.leave; S.leave = []; l.forEach(function (f) { try { f(); } catch (e) { /* ignore */ } }); }
  function onLeave(fn) { S.leave.push(fn); }

  function startSession(me) {
    S.me = { id: me.id, email: me.email, role: RANK[me.role] != null ? me.role : 'viewer', last_login: me.last_login };
    markActive();
    renderShell();
    route();
  }
  function renderShell() {
    var app = clear($('#app'));
    app.className = 'lba-app';
    var nav = h('nav', { class: 'lba-nav', 'aria-label': 'Sections' });
    var lastGroup = null, ul = null;
    SECTIONS.forEach(function (s) {
      if (s.group !== lastGroup) { lastGroup = s.group; nav.appendChild(h('p', { class: 'lba-ng' }, s.group)); ul = h('ul'); nav.appendChild(ul); }
      var locked = s.min && !can(s.min);
      ul.appendChild(h('li', null, h('a', { href: '#' + s.id, data: { id: s.id }, class: locked ? 'locked' : '', title: locked ? 'Needs the ' + s.min + ' role' : null },
        icon(s.icon), h('span', null, s.label), locked ? icon('lock', 13) : null)));
    });
    var side = h('aside', { class: 'lba-side', id: 'lba-side' },
      h('a', { class: 'lba-brand', href: '#dashboard' }, h('img', { src: '/logo.svg', alt: '', width: 24, height: 24 }), h('span', null, 'Light Browser'), h('span', { class: 'lba-pill acc' }, 'Admin')),
      nav,
      h('div', { class: 'lba-sfoot' }, h('div', { class: 'lba-me' }, h('span', { class: 'lba-meemail', title: S.me.email }, S.me.email), roleBadge(S.me.role)),
        btn('', { icon: 'out', small: true, aria: 'Sign out', title: 'Sign out', onClick: function () { signOut('You are signed out.'); } })));
    var menu = h('button', { class: 'lba-menu', type: 'button', 'aria-label': 'Open menu', 'aria-controls': 'lba-side', 'aria-expanded': 'false' }, icon('menu', 20));
    var scrim = h('div', { class: 'lba-sscrim' });
    function setMenu(open) { app.classList.toggle('menu-open', open); menu.setAttribute('aria-expanded', open ? 'true' : 'false'); }
    menu.addEventListener('click', function () { setMenu(!app.classList.contains('menu-open')); });
    scrim.addEventListener('click', function () { setMenu(false); });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
    var theme = btn('', { icon: 'sun', small: true, aria: 'Switch light or dark theme', title: 'Theme', onClick: toggleTheme });
    var cmd = h('button', { type: 'button', class: 'lba-cmdbtn', 'aria-label': 'Open command palette', 'aria-keyshortcuts': 'Control+K', title: 'Search sections, actions and users' },
      icon('search', 15), h('span', null, 'Search'), h('kbd', null, 'Ctrl K'));
    cmd.addEventListener('click', openPalette);
    var bar = h('header', { class: 'lba-bar' }, menu, h('h1', { id: 'lba-title' }, ''), h('span', { class: 'lba-grow' }), cmd,
      MOCK ? h('span', { class: 'lba-pill warn', title: 'Data comes from mock.js' }, 'Demo data') : null,
      h('span', { class: 'lba-barrole' }, roleBadge(S.me.role)), bellButton(), theme);
    var main = h('main', { class: 'lba-main', id: 'lba-main', tabindex: -1 }, bar, h('div', { class: 'lba-content', id: 'lba-content' }));
    app.appendChild(h('div', { class: 'lba-shell' }, side, scrim, main));
    clearInterval(S.bellTimer);
    S.bellTimer = setInterval(refreshBell, 60000);
    refreshBell();
  }
  function toggleTheme() {
    var cur = document.documentElement.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
    document.documentElement.setAttribute('data-theme', cur);
    try { localStorage.setItem('lb-admin-theme', cur); } catch (e) { /* ignore */ }
  }
  function route() {
    if (!S.me) return;
    var raw = location.hash.replace(/^#/, ''), parts = raw.split('/');
    var sec = SECTIONS.filter(function (s) { return s.id === parts[0]; })[0] || SECTIONS[0];
    runLeave();
    closeAllLayers();
    closeBell();
    S.section = sec.id;
    Array.prototype.forEach.call(document.querySelectorAll('.lba-nav a'), function (a) { if (a.dataset.id === sec.id) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
    $('#lba-title').textContent = sec.label;
    document.title = sec.label + ' | Light Browser admin';
    var content = clear($('#lba-content'));
    if (sec.min && !can(sec.min)) {
      content.appendChild(h('div', { class: 'lba-locked' }, icon('lock', 28), h('h2', null, 'Only the ' + sec.min + ' can open this'), h('p', null, 'Your role is ' + role() + '. Ask the owner if you need access.')));
      return;
    }
    try { sec.render(content, parts[1] || ''); } catch (e) { content.appendChild(errorState(e)); if (window.console) console.error(e); }
    var after = S.after; S.after = null;
    if (after) setTimeout(after, 0);
    var main = $('#lba-main'); if (main) main.scrollTop = 0;
    window.scrollTo(0, 0);
  }
  function setSub(id) {
    var base = location.hash.replace(/^#/, '').split('/')[0] || S.section;
    var next = '#' + base + (id ? '/' + id : '');
    if (location.hash !== next) history.replaceState(null, '', next);
  }
  function grid(cls) { var g = h('div', { class: 'lba-grid ' + (cls || '') }); for (var i = 1; i < arguments.length; i++) add(g, arguments[i]); return g; }
  function toolbar() { var t = h('div', { class: 'lba-pagebar' }); for (var i = 0; i < arguments.length; i++) add(t, arguments[i]); return t; }

  // ---------- Dashboard ----------
  function secDashboard(root) {
    var range = '30d';
    var body = h('div', { class: 'lba-stack' });
    root.appendChild(weeklyCard());
    root.appendChild(toolbar(rangePicker(range, function (r) { range = r; reload(); }), h('span', { class: 'lba-grow' }),
      h('span', { class: 'lba-faint lba-small' }, 'Export'), exportBtns('users_daily', function () { return range; })));
    root.appendChild(body);
    var reload = function () {
      loadBlock(body, function () { return api('GET', '/dashboard' + qs({ range: range })); }, function (d) { renderDash(body, d, range); }, 6, 'cards');
    };
    reload();
  }
  function renderDash(body, d, range) {
    var u = d.users || {}, srv = d.server || {}, com = d.community || {}, daily = d.daily || [];
    if (d.alerts && d.alerts.length) {
      body.appendChild(h('div', { class: 'lba-alerts' }, d.alerts.map(function (a) {
        return h('div', { class: 'lba-alert ' + (a.level || 'info') }, icon(a.level === 'info' ? 'info' : 'alert', 16), h('span', null, a.text), a.since ? h('span', { class: 'lba-faint' }, 'since ', time(a.since)) : null);
      })));
    }
    var pushes = daily.reduce(function (s, x) { return s + (x.sync_pushes || 0); }, 0);
    body.appendChild(h('div', { class: 'lba-kpis' },
      kpi('Total users', num(u.total)), kpi('New in range', num(u.new)), kpi('Active today', num(u.active_1d)),
      kpi('Active 7 days', num(u.active_7d)), kpi('Active 30 days', num(u.active_30d), u.total ? pct(u.active_30d / u.total) + ' of all' : null),
      kpi('Sync pushes', compact(pushes), 'in range')));
    var c1 = card('Signups and active users', { sub: 'Per day', actions: exportBtns('daily', function () { return range; }) });
    c1.body.appendChild(daily.length ? lineChart({
      labels: daily.map(function (x) { return x.day; }), area: true, label: 'Signups and active users per day',
      series: [{ name: 'Active', cls: 'lb', values: daily.map(function (x) { return x.active || 0; }) }, { name: 'Signups', cls: 'a', values: daily.map(function (x) { return x.signups || 0; }) }]
    }) : emptyState('No days in this range.'));
    var c2 = card('Sync pushes', { sub: 'Encrypted item uploads per day' });
    c2.body.appendChild(daily.length ? columnChart({ labels: daily.map(function (x) { return x.day; }), values: daily.map(function (x) { return x.sync_pushes || 0; }), cls: 'b', legendName: 'Pushes', height: 180 }) : emptyState());
    var c3 = card('Versions', { sub: 'Users by browser version' });
    c3.body.appendChild(barChart({ items: (d.versions || []).map(function (x) { return { label: x.version, value: x.users }; }), cls: 'lb', label: 'Users by version' }));
    var c4 = card('Platforms', { sub: 'Users by operating system' });
    c4.body.appendChild(barChart({ items: (d.platforms || []).map(function (x) { return { label: x.platform, value: x.users }; }), cycle: true, label: 'Users by platform' }));
    var c5 = card('Retention', { sub: 'Share of each weekly signup cohort that synced again' });
    loadBlock(c5.body, function () { return api('GET', '/users/retention'); }, function (r) {
      var list = Array.isArray(r) ? r : r && (r.cohorts || r.items) || [];
      c5.body.appendChild(list.length ? heatmap(list) : emptyState('Not enough signups yet.'));
    }, 6);
    var c6 = card('Server', { actions: h('a', { href: '#server', class: 'lba-link' }, 'Open server page') });
    c6.body.appendChild(h('dl', { class: 'lba-dl' },
      dlRow('Uptime', dur(srv.uptime_s)), dlRow('Latency p50', (srv.p50_ms || 0) + ' ms'), dlRow('Latency p95', (srv.p95_ms || 0) + ' ms'),
      dlRow('Error rate', pct(srv.error_rate, 2)), dlRow('Database', (srv.db_mb || 0) + ' MB'), dlRow('Node', srv.node || 'unknown'),
      dlRow('Commit', h('code', null, String(srv.commit || 'unknown').slice(0, 10))), dlRow('Migrations', srv.migrations_ok ? statusPill('done') : pill('pending', 'bad'))));
    var c7 = card('Community data', { sub: 'Aggregates only, never joined to users', actions: h('a', { href: '#trends', class: 'lba-link' }, 'Open trends') });
    c7.body.appendChild(h('div', { class: 'lba-kpis lba-kmini' }, kpi('Site reports', compact(com.reports)), kpi('New sites', num(com.new_sites)), kpi('Countries', num(com.countries))));
    body.appendChild(grid('two', c1, c2));
    body.appendChild(grid('three', c3, c4, c5));
    body.appendChild(grid('two', c6, c7));
  }
  function dlRow(k, v) { return [h('dt', null, k), h('dd', null, v)]; }

  // ---------- Users ----------
  function secUsers(root) {
    var t = dataTable({
      server: true, placeholder: 'Search by email or id', sort: ['created', 'desc'], caption: 'Users',
      actions: can('admin') ? h('span', { class: 'lba-btnrow' }, csvBtn('users', { title: 'Download users as CSV, without emails' }),
        can('owner') ? csvBtn('users', { label: 'CSV with emails', params: function () { return { email: 1 }; }, title: 'Owner only. The download is audited.' }) : null) : null,
      columns: [
        { key: 'email', label: 'Email', render: function (r) { return h('span', { class: 'lba-strong' }, r.email); } },
        { key: 'created_at', label: 'Created', sort: 'created', date: true, render: function (r) { return dateCell(r.created_at); } },
        { key: 'last_sync', label: 'Last sync', sort: 'last_sync', date: true, render: function (r) { return r.last_sync ? time(r.last_sync) : h('span', { class: 'lba-faint' }, 'Never'); } },
        { key: 'devices', label: 'Devices', num: true },
        { key: 'locked', label: 'Status', render: function (r) { return r.locked ? statusPill('locked') : statusPill('active'); } }
      ],
      load: function (p) { return api('GET', '/users' + qs({ q: p.q, sort: p.sort, dir: p.dir, limit: p.limit, offset: p.offset })); },
      onRow: function (r) { openUser(r.id, function (patch) { if (patch === 'deleted') t.reload(); else t.update(function (x) { return x.id === r.id; }, patch); }); }
    });
    root.appendChild(h('p', { class: 'lba-note' }, icon('lock', 14), 'Synced data is end to end encrypted. Nobody here can read passwords, bookmarks or history, only counts.'));
    root.appendChild(card(null, { cls: 'flush' })).body.appendChild(t.el);
  }
  function openUser(id, onChange) {
    var d = drawer('User', { sub: 'Account metadata only' });
    loadBlock(d.body, function () { return api('GET', '/users/' + enc(id)); }, function (u) { renderUser(d, u, onChange || function () {}); }, 8);
  }
  function renderUser(d, u, onChange) {
    d.setTitle(u.email);
    var body = clear(d.body), foot = clear(d.foot), w = can('admin');
    body.appendChild(h('div', { class: 'lba-uhead' }, u.locked ? statusPill('locked') : statusPill('active'), h('code', { class: 'lba-faint' }, 'id ' + u.id)));
    body.appendChild(h('dl', { class: 'lba-dl' }, dlRow('Created', fmtDate(u.created_at)), dlRow('Last sync', u.last_sync ? fmtDate(u.last_sync) + ' (' + ago(u.last_sync) + ')' : 'Never')));
    var c = u.counts || {};
    body.appendChild(h('h4', { class: 'lba-h4' }, 'Encrypted items'));
    body.appendChild(h('div', { class: 'lba-counts' }, ['passwords', 'bookmarks', 'history', 'prefs', 'autofill', 'extensions'].map(function (k) {
      return h('div', null, h('b', null, num(c[k])), h('span', null, k));
    })));
    body.appendChild(h('h4', { class: 'lba-h4' }, 'Active sessions'));
    var devs = (u.devices || []).filter(function (x) { return !x.revoked; });
    if (!devs.length) body.appendChild(emptyState('No active sessions.'));
    else body.appendChild(h('div', { class: 'lba-twrap' }, h('table', { class: 'lba-t compact' },
      h('thead', null, h('tr', null, h('th', null, 'Device'), h('th', null, 'Version'), h('th', null, 'Last seen'), h('th', null, ''))),
      h('tbody', null, devs.map(function (dv) {
        var rb = w && !dv.revoked ? btn('Revoke', { small: true, kind: 'danger-ghost' }) : null;
        if (rb) rb.addEventListener('click', function () {
          confirmDlg({ title: 'Revoke this device?', text: dv.device + ' will be signed out and must sign in again.', ok: 'Revoke', danger: true }).then(function (yes) {
            if (!yes) return;
            busy(rb, api('POST', '/users/' + enc(u.id) + '/revoke-device', { device_id: dv.id }), 'Session revoked').then(function () { u.devices = (u.devices || []).filter(function (x) { return x !== dv; }); renderUser(d, u, onChange); }).catch(function () {});
          });
        });
        return h('tr', null, h('td', null, dv.device || 'Unknown device', dv.platform ? h('span', { class: 'lba-faint' }, ' ' + dv.platform) : null), h('td', { class: 'lba-mono' }, dv.version || ''), h('td', null, time(dv.last_seen)), h('td', { class: 'num' }, rb));
      })))));
    if (!w) { body.appendChild(roNote('admin')); return; }
    var lockB = btn(u.locked ? 'Unlock' : 'Lock', { icon: 'lock' });
    lockB.addEventListener('click', function () {
      var action = u.locked ? 'unlock' : 'lock';
      var p = u.locked ? Promise.resolve(true) : confirmDlg({ title: 'Lock this account?', text: 'The user cannot sign in or sync until you unlock the account.', ok: 'Lock', danger: true });
      p.then(function (yes) {
        if (!yes) return;
        busy(lockB, api('POST', '/users/' + enc(u.id) + '/' + action), action === 'lock' ? 'Account locked' : 'Account unlocked').then(function () { u.locked = action === 'lock'; onChange({ locked: u.locked }); renderUser(d, u, onChange); }).catch(function () {});
      });
    });
    var allB = btn('Sign out everywhere', { icon: 'out' });
    allB.addEventListener('click', function () {
      confirmDlg({ title: 'Sign out all devices?', text: 'Every device of ' + u.email + ' must sign in again.', ok: 'Sign out all', danger: true }).then(function (yes) {
        if (!yes) return;
        busy(allB, api('POST', '/users/' + enc(u.id) + '/revoke-all'), 'All devices signed out').then(function () { u.devices = []; renderUser(d, u, onChange); }).catch(function () {});
      });
    });
    var expB = btn('Export metadata', { icon: 'down', title: 'GDPR access request. No encrypted contents.' });
    expB.addEventListener('click', function () {
      busy(expB, api('POST', '/users/' + enc(u.id) + '/export'), 'Export ready').then(function (data) { saveFile('lightbrowser-user-' + u.id + '.json', data); }).catch(function () {});
    });
    var delB = btn('Delete account', { kind: 'danger', icon: 'x' });
    delB.addEventListener('click', function () {
      confirmDlg({ title: 'Delete this account?', text: 'This deletes the account and all its encrypted items for good. It cannot be undone.', ok: 'Delete account', danger: true, typeText: u.email }).then(function (yes) {
        if (!yes) return;
        busy(delB, api('DELETE', '/users/' + enc(u.id), { confirm_email: u.email }), 'Account deleted').then(function () { d.close(); onChange('deleted'); }).catch(function () {});
      });
    });
    foot.appendChild(h('div', { class: 'lba-lfrow' }, lockB, allB, expB, h('span', { class: 'lba-grow' }), delB));
  }

  // ---------- Security ----------
  function secSecurity(root, sub) {
    root.appendChild(tabs([
      { id: 'events', label: 'Events', render: secEvents },
      { id: 'blocks', label: 'IP blocks', render: secBlocks },
      { id: 'suspicious', label: 'Suspicious accounts', render: secSuspicious }
    ], sub, setSub));
  }
  function secEvents(p) {
    var type = '';
    var t = dataTable({
      placeholder: 'Search events', sort: ['at', 'desc'], caption: 'Security events',
      toolbar: selectEl([['', 'All types'], ['login_failed', 'Failed logins'], ['rate_limited', 'Rate limited'], ['blocked', 'Blocked']], '', { label: 'Event type', onChange: function (v) { type = v; t.reload(); } }),
      columns: [
        { key: 'at', label: 'Time', sort: true, date: true, render: function (r) { return dateCell(r.at); } },
        { key: 'type', label: 'Type', sort: true, render: function (r) { return statusPill(r.type); } },
        { key: 'ip_prefix', label: 'IP prefix', sort: true, cls: 'lba-mono' },
        { key: 'email_hash', label: 'Email hash', render: function (r) { return r.email_hash ? h('code', { title: r.email_hash }, String(r.email_hash).slice(0, 12)) : h('span', { class: 'lba-faint' }, 'none'); } },
        { key: 'detail', label: 'Detail' }
      ],
      load: function () { return api('GET', '/security/events' + qs({ type: type, limit: 500 })); }
    });
    p.appendChild(h('p', { class: 'lba-note' }, icon('info', 14), 'IP addresses are cut to /24 for IPv4 and /48 for IPv6. Emails are hashed.'));
    p.appendChild(card(null, { cls: 'flush' })).body.appendChild(t.el);
  }
  function secBlocks(p) {
    var w = can('admin');
    var addB = w ? btn('Block a range', { kind: 'primary', icon: 'plus' }) : null;
    var t = dataTable({
      placeholder: 'Search blocks', sort: ['until', 'asc'], caption: 'IP blocks', actions: addB,
      columns: [
        { key: 'cidr', label: 'Range', sort: true, cls: 'lba-mono' },
        { key: 'reason', label: 'Reason', sort: true },
        { key: 'until', label: 'Until', sort: true, date: true, render: function (r) { return r.until ? dateCell(r.until) : pill('permanent', 'bad'); } },
        { key: 'x', label: '', render: function (r) {
          if (!w) return null;
          var b = btn('Remove', { small: true, kind: 'danger-ghost' });
          b.addEventListener('click', function () {
            confirmDlg({ title: 'Remove this block?', text: 'Requests from ' + r.cidr + ' will be allowed again.', ok: 'Remove', danger: true }).then(function (y) {
              if (y) busy(b, api('DELETE', '/security/blocks/' + enc(r.id), { id: r.id }), 'Block removed').then(function () { t.remove(function (x) { return x.id === r.id; }); }).catch(function () {});
            });
          });
          return b;
        } }
      ],
      load: function () { return api('GET', '/security/blocks'); }
    });
    if (addB) addB.addEventListener('click', function () { blockForm('', '', function () { t.reload(); }); });
    if (!w) p.appendChild(roNote('admin'));
    p.appendChild(card(null, { cls: 'flush' })).body.appendChild(t.el);
  }
  // GET /security/suspicious -> {many_devices, failed_logins_by_email_hash, failures_by_ip_prefix}
  function secSuspicious(p) {
    var box = h('div', { class: 'lba-stack' });
    p.appendChild(h('p', { class: 'lba-note' }, icon('info', 14), 'Accounts with 5 or more active sessions, and failed logins from the last 7 days.'));
    p.appendChild(box);
    loadBlock(box, function () { return api('GET', '/security/suspicious'); }, function (d) {
      d = d || {};
      var c1 = card('Many active sessions', { cls: 'flush', sub: 'Click an account to see its sessions' });
      c1.body.appendChild(dataTable({
        placeholder: 'Search accounts', sort: ['devices', 'desc'], pageSize: 10, compact: true, empty: 'No account has 5 or more sessions.',
        columns: [
          { key: 'email', label: 'Account', sort: true, render: function (r) { return h('span', { class: 'lba-strong' }, r.email || ('id ' + r.id)); } },
          { key: 'devices', label: 'Sessions', num: true, sort: true }
        ],
        load: function () { return d.many_devices || []; },
        onRow: function (r) { openUser(r.id || r.user_id); }
      }).el);
      var c2 = card('Failed logins by email', { cls: 'flush', sub: 'Emails are hashed. 5 or more failures' });
      c2.body.appendChild(dataTable({
        placeholder: 'Search hashes', sort: ['failures', 'desc'], pageSize: 10, compact: true, empty: 'No email with 5 or more failures.',
        columns: [
          { key: 'email_hash', label: 'Email hash', sort: true, render: function (r) { return h('code', { title: r.email_hash }, cut(r.email_hash, 24)); } },
          { key: 'failures', label: 'Failures', num: true, sort: true }
        ],
        load: function () { return d.failed_logins_by_email_hash || []; }
      }).el);
      var c3 = card('Failures by IP range', { cls: 'flush', sub: 'Failed or rate limited logins. 10 or more' });
      c3.body.appendChild(dataTable({
        placeholder: 'Search ranges', sort: ['failures', 'desc'], pageSize: 10, compact: true, empty: 'No range with 10 or more failures.',
        columns: [
          { key: 'ip_prefix', label: 'Range', sort: true, cls: 'lba-mono' },
          { key: 'failures', label: 'Failures', num: true, sort: true },
          { key: 'x', label: '', render: function (r) {
            if (!can('admin') || !validCidr(r.ip_prefix)) return null;
            return btn('Block', { small: true, kind: 'danger-ghost', onClick: function () { blockForm(r.ip_prefix, 'Many failed logins'); } });
          } }
        ],
        load: function () { return d.failures_by_ip_prefix || []; }
      }).el);
      box.appendChild(c1);
      box.appendChild(grid('two', c2, c3));
    }, 6);
  }
  function blockForm(cidr, reason, onDone) {
    formModal('Block an IP range', [
      { name: 'cidr', label: 'IP or range (CIDR)', required: true, mono: true, value: cidr, placeholder: '203.0.113.0/24', validate: function (v) {
        if (v.indexOf('/') < 0) v += v.indexOf(':') >= 0 ? '/128' : '/32';
        if (!validCidr(v)) return 'Use an IP, or CIDR form like 203.0.113.0/24 or 2001:db8::/48.';
        var bits = +v.split('/')[1];
        return v.indexOf(':') >= 0 ? (bits < 16 ? 'Too wide. Use /16 or narrower for IPv6.' : '') : (bits < 8 ? 'Too wide. Use /8 or narrower.' : '');
      } },
      { name: 'reason', label: 'Reason', required: true, maxlength: 255, value: reason },
      { name: 'until', label: 'Until', type: 'datetime', hint: 'Leave empty for a permanent block.', validate: function (v) { return v && v !== 'invalid' && new Date(v) < new Date() ? 'Pick a time in the future.' : ''; } }
    ], function (v) { return api('POST', '/security/blocks', v).then(function () { if (onDone) onDone(); }); }, { ok: 'Block', okMsg: 'Range blocked' });
  }

  // ---------- Audit ----------
  function secAudit(root) {
    var t = dataTable({
      placeholder: 'Search the latest 1,000 entries', caption: 'Audit log', pageSize: 50, sort: ['at', 'desc'], actions: can('admin') ? csvBtn('audit') : null,
      columns: [
        { key: 'at', label: 'Time', sort: true, date: true, render: function (r) { return dateCell(r.at); } },
        { key: 'admin_email', label: 'Admin', sort: true },
        { key: 'action', label: 'Action', sort: true, render: function (r) { return h('code', { class: 'lba-act' }, r.action); } },
        { key: 'target', label: 'Target', cls: 'lba-mono' },
        { key: 'detail', label: 'Detail', render: function (r) { return h('span', { class: 'lba-wrap' }, typeof r.detail === 'object' && r.detail ? JSON.stringify(r.detail) : r.detail || ''); } }
      ],
      load: function () { return api('GET', '/audit' + qs({ limit: 1000, offset: 0 })); }
    });
    root.appendChild(h('p', { class: 'lba-note' }, icon('lock', 14), 'The audit log is append only. Nobody can edit or delete entries.'));
    root.appendChild(card(null, { cls: 'flush' })).body.appendChild(t.el);
  }

  // ---------- Vulnerability reports ----------
  var SEVERITIES = ['critical', 'high', 'medium', 'low'];
  var REPORT_STATUS = [['new', 'New'], ['triaged', 'Triaged'], ['fixing', 'Fixing'], ['fixed', 'Fixed'], ['wontfix', 'Will not fix'], ['duplicate', 'Duplicate']];
  function secReports(root) {
    var w = can('moderator');
    var addB = w ? btn('Add report', { kind: 'primary', icon: 'plus' }) : null;
    var t = dataTable({
      placeholder: 'Search reports', sort: ['due_at', 'asc'], caption: 'Vulnerability reports', actions: addB,
      rowClass: function (r) { return isOverdue(r) ? 'warnrow' : ''; },
      columns: [
        { key: 'title', label: 'Title', sort: true, render: function (r) { return h('span', { class: 'lba-strong' }, r.title); } },
        { key: 'severity', label: 'Severity', sort: true, value: function (r) { return SEVERITIES.indexOf(r.severity); }, render: function (r) { return statusPill(r.severity); } },
        { key: 'status', label: 'Status', sort: true, render: function (r) { return statusPill(r.status); } },
        { key: 'received_at', label: 'Received', sort: true, date: true, render: function (r) { return dateCell(r.received_at); } },
        { key: 'due_at', label: 'Due', sort: true, date: true, render: function (r) { return h('span', { class: isOverdue(r) ? 'lba-bad' : '' }, fmtDate(r.due_at, false), isOverdue(r) ? ' overdue' : ''); } }
      ],
      load: function () { return api('GET', '/reports'); },
      onRow: function (r) { editReport(r, t); }
    });
    if (addB) addB.addEventListener('click', function () { editReport(null, t); });
    root.appendChild(h('p', { class: 'lba-note' }, icon('info', 14), 'Reports from security.txt and the disclosure page. Due dates follow severity: critical 7 days, high 30, medium 60, low 90.'));
    if (!w) root.appendChild(roNote('moderator'));
    root.appendChild(card(null, { cls: 'flush' })).body.appendChild(t.el);
  }
  function isOverdue(r) { var d = toDate(r.due_at); return d && d < new Date() && ['fixed', 'wontfix', 'duplicate'].indexOf(r.status) < 0; }
  function editReport(r, t) {
    var w = can('moderator'), isNew = !r;
    var d = drawer(isNew ? 'New report' : r.title, { sub: isNew ? 'Log a report you received' : 'Received ' + fmtDate(r.received_at) });
    var f = makeForm([
      { name: 'title', label: 'Title', required: true, maxlength: 200, value: r && r.title },
      { name: 'severity', label: 'Severity', type: 'select', options: SEVERITIES.map(function (s) { return [s, s[0].toUpperCase() + s.slice(1)]; }), value: r ? r.severity : 'medium' },
      { name: 'status', label: 'Status', type: 'select', options: REPORT_STATUS, value: r ? r.status : 'new' },
      { name: 'received_at', label: 'Received', type: 'datetime', required: true, value: r ? r.received_at : new Date().toISOString() },
      { name: 'due_at', label: 'Fix due', type: 'datetime', value: r ? r.due_at : null, hint: isNew ? 'Empty: set from severity. Critical 7 days, high 30, medium 60, low 90.' : null },
      { name: 'notes', label: 'Notes', type: 'textarea', rows: 7, maxlength: 10000, value: r && r.notes, hint: 'Do not paste exploit code or secrets here.' }
    ], { cols: true, readOnly: !w });
    d.body.appendChild(f.el);
    if (!w) { d.body.appendChild(roNote('moderator')); return; }
    var save = btn(isNew ? 'Add report' : 'Save changes', { kind: 'primary' });
    save.addEventListener('click', function () {
      if (!f.validate()) return;
      var v = f.values();
      if (isNew) { delete v.status; if (!v.due_at) delete v.due_at; }
      busy(save, isNew ? api('POST', '/reports', v) : api('PATCH', '/reports/' + enc(r.id), v), isNew ? 'Report added' : 'Report saved').then(function () { d.close(); t.reload(); }).catch(function () {});
    });
    d.foot.appendChild(h('div', { class: 'lba-lfrow' }, btn('Cancel', { onClick: d.close }), h('span', { class: 'lba-grow' }), save));
  }

  // ---------- Site pool ----------
  var CATS = null;
  function categories() { if (!CATS) CATS = api('GET', '/categories').then(function (d) { return listOf(d).items; }, function (e) { CATS = null; throw e; }); return CATS; }
  function secSites(root, sub) {
    // No review queue: every site is approved automatically. Workplace hosts, link wrappers
    // and sites with too few reports are kept out of public lists by the server instead.
    root.appendChild(h('p', { class: 'lba-note' }, icon('info', 14), 'Sites are approved automatically. Workplace hosts, link wrappers and sites with fewer than 5 reports stay out of public lists on their own; hide or ban anything else here.'));
    sitesAll(root);
  }
  function sitesAll(p) {
    var w = can('moderator'), cat = '', status = 'all';
    var catSel = selectEl([['', 'All categories']], '', { label: 'Category', onChange: function (v) { cat = v; t.resetPage(); t.reload(); } });
    categories().then(function (cs) { cs.forEach(function (c) { catSel.appendChild(h('option', { value: c.key }, c.label_en || c.key)); }); }).catch(function () {});
    var stSel = selectEl([['all', 'Any status'], ['visible', 'Visible'], ['hidden', 'Hidden'], ['banned', 'Banned']], 'all', { label: 'Status', onChange: function (v) { status = v; t.resetPage(); t.reload(); } });
    var mergeB = w ? btn('Merge sites', { icon: 'copy' }) : null;
    var t = dataTable({
      server: true, placeholder: 'Search host or title', sort: ['reports', 'desc'], caption: 'Site pool', toolbar: [catSel, stSel], actions: mergeB,
      columns: [
        { key: 'host', label: 'Host', sort: 'host', render: function (r) { return h('span', { class: 'lba-host' }, h('b', null, r.host), r.title ? h('span', null, r.title) : null); } },
        { key: 'category', label: 'Category', render: function (r) { return r.category ? pill(r.category, 'mute') : h('span', { class: 'lba-faint' }, 'none'); } },
        { key: 'status', label: 'Status', render: function (r) { return statusPill(r.status); } },
        { key: 'reports', label: 'Reports', num: true, sort: 'reports', render: function (r) { return num(r.reports); } },
        { key: 'growth', label: 'Growth', num: true, sort: 'growth', render: function (r) { return growthCell(r.growth); } },
        { key: 'first_seen', label: 'First seen', sort: 'new', date: true, render: function (r) { return h('span', { class: 'lba-mono' }, fmtDay(r.first_seen)); } }
      ],
      load: function (q) { return api('GET', '/sites' + qs({ q: q.q, category: cat, status: status, sort: q.sort, dir: q.dir, limit: q.limit, offset: q.offset })); },
      onRow: function (r) { editSite(r, function (patch) { t.update(function (x) { return x.host === r.host; }, patch); }); }
    });
    if (mergeB) mergeB.addEventListener('click', function () {
      formModal('Merge two sites', [
        { name: 'from', label: 'Merge this host', type: 'host', required: true, placeholder: 'm.example.com' },
        { name: 'into', label: 'Into this host', type: 'host', required: true, placeholder: 'example.com', validate: function (v, all) { return v === all.from ? 'Pick two different hosts.' : ''; } }
      ], function (v) {
        return confirmDlg({ title: 'Merge ' + v.from + '?', text: 'All counts of ' + v.from + ' move to ' + v.into + ' and ' + v.from + ' disappears from the pool.', ok: 'Merge', danger: true }).then(function (y) {
          if (!y) return false;
          return api('POST', '/sites/merge', { from: v.from.toLowerCase(), into: v.into.toLowerCase() }).then(function () { toast('Sites merged'); t.reload(); });
        });
      }, { ok: 'Merge' });
    });
    if (!w) p.appendChild(roNote('moderator'));
    p.appendChild(card(null, { cls: 'flush' })).body.appendChild(t.el);
  }
  function growthCell(g) {
    if (g == null) return h('span', { class: 'lba-faint' }, 'new');
    var up = g >= 1;
    return h('span', { class: up ? 'lba-up' : 'lba-down' }, (up ? '+' : '') + Math.round((g - 1) * 100) + '%');
  }
  function editSite(r, onChange) {
    var w = can('moderator');
    var d = drawer(r.host, { sub: 'First seen ' + fmtDay(r.first_seen) + ', ' + num(r.reports) + ' reports' });
    var holder = h('div');
    d.body.appendChild(holder);
    loadBlock(holder, categories, function (cs) {
      var f = makeForm([
        { name: 'title', label: 'Title', maxlength: 120, value: r.title },
        { name: 'category', label: 'Category', type: 'select', options: [['', 'Keep current']].concat(cs.map(function (c) { return [c.key, c.label_en || c.key]; })), value: r.category || '' },
        { name: 'tags', label: 'Tags', type: 'tags', value: r.tags, hint: 'Comma separated, for search.' },
        { name: 'status', label: 'Status', type: 'select', options: [['visible', 'Visible'], ['hidden', 'Hidden from public lists'], ['banned', 'Banned']], value: r.status === 'review' ? 'visible' : r.status },
        { name: 'reason', label: 'Reason', maxlength: 255, value: r.reason, hint: 'Required when hiding or banning. Goes to the audit log.', validate: function (v, all) { return all.status !== 'visible' && all.status !== r.status && !v ? 'Say why.' : ''; } }
      ], { readOnly: !w });
      holder.appendChild(f.el);
      holder.appendChild(h('dl', { class: 'lba-dl' }, dlRow('Reports in range', num(r.reports)), dlRow('Growth', growthCell(r.growth)), dlRow('Current status', statusPill(r.status))));
      if (!w) { holder.appendChild(roNote('moderator')); return; }
      var save = btn('Save changes', { kind: 'primary' });
      save.addEventListener('click', function () {
        if (!f.validate()) return;
        var v = f.values();
        if (!v.category) delete v.category;
        var go = function () {
          busy(save, api('PATCH', '/sites/' + enc(r.host), v), 'Site saved').then(function () { onChange({ title: v.title, category: v.category, tags: v.tags, status: v.status }); d.close(); }).catch(function () {});
        };
        if (v.status === 'banned' && r.status !== 'banned') confirmDlg({ title: 'Ban ' + r.host + '?', text: 'Banned sites never show in trends or recommendations.', ok: 'Ban', danger: true }).then(function (y) { if (y) go(); });
        else go();
      });
      d.foot.appendChild(h('div', { class: 'lba-lfrow' }, btn('Cancel', { onClick: d.close }), h('span', { class: 'lba-grow' }), save));
    }, 5);
  }
  // ---------- Categories ----------
  function secCategories(root) {
    var w = can('moderator');
    var addB = w ? btn('Add category', { kind: 'primary', icon: 'plus' }) : null;
    var t = dataTable({
      placeholder: 'Search categories', sort: ['key', 'asc'], caption: 'Categories', actions: addB,
      columns: [
        { key: 'key', label: 'Key', sort: true, render: function (r) { return h('span', null, h('code', null, r.key), r.builtin ? h('span', { class: 'lba-pill mute lba-ml' }, 'built in') : null); } },
        { key: 'label_en', label: 'English', sort: true },
        { key: 'label_ka', label: 'Georgian' },
        { key: 'label_ru', label: 'Russian' },
        { key: 'keywords', label: 'Keywords', text: function (r) { return (r.keywords || []).join(', '); }, render: function (r) { return h('span', { class: 'lba-faint lba-wrap' }, cut((r.keywords || []).join(', '), 60)); } }
      ],
      load: function () { return api('GET', '/categories'); },
      onRow: w ? function (r) { editCategory(r, t); } : null
    });
    if (addB) addB.addEventListener('click', function () { editCategory(null, t); });
    root.appendChild(h('p', { class: 'lba-note' }, icon('info', 14), 'Built in categories come with the server. Editing one saves an override, and removing the override brings back the defaults.'));
    if (!w) root.appendChild(roNote('moderator'));
    root.appendChild(card(null, { cls: 'flush' })).body.appendChild(t.el);
  }
  function editCategory(r, t) {
    var isNew = !r;
    var fm = formModal(isNew ? 'Add category' : 'Edit ' + r.key, [
      { name: 'key', label: 'Key', required: true, mono: true, value: r && r.key, disabled: !isNew, pattern: /^[a-z][a-z0-9_-]{1,23}$/, patternMsg: 'Start with a letter, then 1 to 23 lowercase letters, digits, _ or -.',
        validate: function (v) { return v === 'other' ? 'The key other is reserved.' : ''; } },
      { name: 'label_en', label: 'Label in English', required: true, maxlength: 64, value: r && r.label_en },
      { name: 'label_ka', label: 'Label in Georgian', maxlength: 64, value: r && r.label_ka },
      { name: 'label_ru', label: 'Label in Russian', maxlength: 64, value: r && r.label_ru },
      { name: 'keywords', label: 'Keywords', type: 'tags', full: true, value: r && r.keywords, hint: 'Comma separated, 3 to 40 characters each. Matched on the host of new sites.',
        validate: function (v) { var bad = (v || []).filter(function (k) { return k.length < 3 || k.length > 40; }); return bad.length ? 'Too short or too long: ' + bad.slice(0, 3).join(', ') : ''; } }
    ], function (v) {
      CATS = null;
      if (!isNew) delete v.key;
      return (isNew ? api('POST', '/categories', v) : api('PATCH', '/categories/' + enc(r.key), v)).then(function () { t.reload(); });
    }, { cols: true, wide: true, okMsg: isNew ? 'Category added' : 'Category saved' });
    if (!isNew) {
      var del = btn(r.builtin ? 'Reset to default' : 'Delete', { kind: 'danger-ghost' });
      del.classList.add('left');
      del.addEventListener('click', function () {
        confirmDlg(r.builtin
          ? { title: 'Reset ' + r.key + '?', text: 'Labels and keywords go back to the built in defaults.', ok: 'Reset', danger: true }
          : { title: 'Delete ' + r.key + '?', text: 'Sites in this category become uncategorised.', ok: 'Delete', danger: true }).then(function (y) {
          if (y) busy(del, api('DELETE', '/categories/' + enc(r.key)), r.builtin ? 'Category reset' : 'Category deleted').then(function () { CATS = null; fm.modal.close(); t.reload(); }).catch(function () {});
        });
      });
      fm.modal.foot.insertBefore(del, fm.modal.foot.firstChild);
    }
  }

  // ---------- Sensitive domains ----------
  function secSensitive(root) {
    var w = can('moderator');
    var addB = w ? btn('Add pattern', { kind: 'primary', icon: 'plus' }) : null;
    var t = dataTable({
      placeholder: 'Search patterns', sort: ['pattern', 'asc'], caption: 'Sensitive domains', actions: addB,
      columns: [
        { key: 'pattern', label: 'Pattern', sort: true, render: function (r) { return h('code', null, r.pattern); } },
        { key: 'reason', label: 'Reason', sort: true },
        { key: 'created_at', label: 'Added', sort: true, date: true, render: function (r) { return r.created_at ? dateCell(r.created_at) : h('span', { class: 'lba-faint' }, 'unknown'); } },
        { key: 'x', label: '', render: function (r) {
          if (!w) return null;
          var b = btn('Remove', { small: true, kind: 'danger-ghost' });
          b.addEventListener('click', function () {
            confirmDlg({ title: 'Remove ' + r.pattern + '?', text: 'Matching sites could be accepted into the pool again.', ok: 'Remove', danger: true }).then(function (y) {
              if (!y) return;
              var req = r.id != null ? api('DELETE', '/sensitive-domains/' + enc(r.id), { id: r.id }) : api('DELETE', '/sensitive-domains', { pattern: r.pattern });
              busy(b, req, 'Pattern removed').then(function () { t.remove(function (x) { return x.pattern === r.pattern; }); }).catch(function () {});
            });
          });
          return b;
        } }
      ],
      load: function () { return api('GET', '/sensitive-domains'); }
    });
    if (addB) addB.addEventListener('click', function () {
      formModal('Add sensitive pattern', [
        { name: 'pattern', label: 'Pattern', required: true, mono: true, placeholder: '*.example.com', hint: 'A domain, *. in front for all subdomains, or re: followed by a regular expression.',
          validate: function (v) {
            if (/^re:/i.test(v)) { try { new RegExp(v.slice(3)); return v.length > 253 ? 'Too long.' : ''; } catch (e) { return 'The regular expression does not compile.'; } }
            return RX.host.test(v.replace(/^\*\./, '')) ? '' : 'Use example.com, *.example.com or re:pattern.';
          } },
        { name: 'reason', label: 'Reason', required: true, maxlength: 200, placeholder: 'Health, adult, dating, religion' }
      ], function (v) { v.pattern = v.pattern.toLowerCase(); return api('POST', '/sensitive-domains', v).then(function () { t.reload(); }); }, { ok: 'Add', okMsg: 'Pattern added' });
    });
    root.appendChild(h('p', { class: 'lba-note' }, icon('eyeoff', 14), 'Sites that match these patterns are never accepted at ingest, so they never reach any count or list.'));
    if (!w) root.appendChild(roNote('moderator'));
    root.appendChild(card(null, { cls: 'flush' })).body.appendChild(t.el);
  }


  // ---------- Site report ----------
  // Hours arrive in UTC; they are shown in the viewer's time zone (whole hours).
  var TZ_SHIFT = Math.round(-new Date().getTimezoneOffset() / 60);
  function tzName() { return 'UTC' + (TZ_SHIFT >= 0 ? '+' : '') + TZ_SHIFT; }
  function localHour(u) { return ((u + TZ_SHIFT) % 24 + 24) % 24; }
  function hourLabel(u) { return pad2(localHour(u)) + ':00'; }
  function toLocal(arr) { var o = Array(24).fill(0); arr.forEach(function (v, u) { o[localHour(u)] = v; }); return o; }
  function sugText(t) { return String(t).replace(/\{h(\d+)\}/g, function (_, n) { return hourLabel(+n); }); }
  function secReport(root) {
    var range = '7d';
    var body = h('div', { class: 'lba-stack' });
    root.appendChild(toolbar(seg([['1d', 'Today'], ['7d', '7 days'], ['30d', '30 days']], range, function (r) { range = r; reload(); }, 'Time range'), h('span', { class: 'lba-grow' }),
      h('span', { class: 'lba-pill mute', title: 'Hours are shown in your time zone' }, 'Times in ' + tzName())));
    root.appendChild(body);
    var reload = function () { loadBlock(body, function () { return api('GET', '/report' + qs({ range: range })); }, function (d) { renderReport(body, d); }, 6, 'cards'); };
    reload();
  }
  function renderReport(body, d) {
    var hours = toLocal(d.hourly || []), hrTotal = hours.reduce(function (a, b) { return a + b; }, 0);
    var peak = hrTotal ? hours.indexOf(Math.max.apply(null, hours)) : -1;
    var top = d.top_sites || [];
    body.appendChild(h('div', { class: 'lba-kpis' }, kpi('Reports', compact(d.total || 0), d.from + ' to ' + d.to), kpi('Top site', top[0] ? top[0].host : 'None'),
      kpi('Busiest hour', peak >= 0 ? pad2(peak) + ':00' : 'No data', peak >= 0 ? tzName() : (d.hourly_since ? '' : 'counting starts now')),
      kpi('Hourly data since', d.hourly_since ? fmtDay(d.hourly_since + 'T00:00:00') : 'Not yet')));

    var sc = card('Suggestions', { sub: 'Rules over this report. Each one says what to do next.' });
    var sugs = d.suggestions || [];
    sc.body.appendChild(sugs.length ? h('ul', { class: 'lba-sug' }, sugs.map(function (x) {
      return h('li', { class: 'lba-sug-' + x.level }, h('b', null, x.title), h('p', null, sugText(x.text)),
        x.hosts ? h('div', { class: 'lba-sugh' }, x.hosts.map(function (t) { return h('code', null, t); })) : null);
    })) : emptyState('Nothing to suggest for this range.'));
    body.appendChild(sc);

    var hc = card('Reports by hour', { sub: 'All sites, ' + tzName() });
    hc.body.appendChild(hrTotal ? columnChart({ labels: hours.map(function (_, i) { return i; }), values: hours, cls: 'lb', legendName: 'Reports',
      xfmt: function (i) { return pad2(i); }, tipLabel: function (i) { return pad2(i) + ':00 to ' + pad2((i + 1) % 24) + ':00'; } }) : emptyState('No hourly data yet. Counting started with this update.'));
    var wd = d.weekday || [], wdn = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
    var wc = card('Reports by weekday', { sub: 'UTC days' });
    wc.body.appendChild(wd.some(function (v) { return v; }) ? columnChart({ labels: wdn, values: wd, cls: 'a', legendName: 'Reports', xfmt: function (x) { return x; }, tipLabel: function (x) { return x; } }) : emptyState());
    body.appendChild(grid('wide', hc, wc));

    var heat = d.heat || [];
    var tc = card('Top sites by hour', { sub: 'Darker means busier for that site. ' + tzName() });
    if (heat.some(function (r) { return r.hours.some(function (v) { return v; }); })) {
      var g = h('div', { class: 'lba-hgrid', role: 'table', 'aria-label': 'Reports per hour for the top sites' });
      g.appendChild(h('span', { class: 'lba-hl' }, ''));
      for (var i = 0; i < 24; i++) g.appendChild(h('span', { class: 'lba-hh' }, i % 3 === 0 ? pad2(i) : ''));
      heat.forEach(function (r) {
        var loc = toLocal(r.hours), mx = Math.max.apply(null, loc.concat([1]));
        g.appendChild(h('span', { class: 'lba-hl', title: r.host }, r.host));
        loc.forEach(function (v, i) {
          g.appendChild(h('span', { class: 'lba-hc' + (v ? '' : ' none'), style: v ? 'opacity:' + (0.15 + 0.85 * v / mx).toFixed(2) : '', title: r.host + ', ' + pad2(i) + ':00: ' + num(v) + ' reports' }));
        });
      });
      tc.body.appendChild(g);
    } else tc.body.appendChild(emptyState('No hourly data yet.'));
    body.appendChild(tc);

    var lc = card('Top visited sites');
    lc.classList.add('flush');
    lc.body.appendChild(dataTable({
      placeholder: 'Filter sites', sort: ['reports', 'desc'], pageSize: 15, compact: true,
      columns: [
        { key: 'host', label: 'Host', sort: true, render: function (r) { return h('span', { class: 'lba-host' }, h('b', null, r.host), r.title ? h('span', null, r.title) : null); } },
        { key: 'category', label: 'Category', sort: true },
        { key: 'reports', label: 'Reports', num: true, sort: true, render: function (r) { return num(r.reports); } },
        { key: 'growth', label: 'vs before', num: true, sort: true, value: function (r) { return r.growth == null ? 1e9 : r.growth; },
          render: function (r) { return r.growth == null ? pill('new', 'info') : h('span', { class: r.growth >= 0 ? 'lba-up' : 'lba-down' }, (r.growth >= 0 ? '+' : '') + r.growth + '%'); } },
        { key: 'peak_hour', label: 'Peak hour', num: true, sort: true, value: function (r) { return r.peak_hour == null ? -1 : localHour(r.peak_hour); },
          render: function (r) { return r.peak_hour == null ? h('span', { class: 'lba-faint' }, '-') : h('span', { class: 'lba-mono' }, hourLabel(r.peak_hour)); } },
        { key: 'status', label: 'Status', render: function (r) { return statusPill(r.status); } }
      ],
      load: function () { return top; }
    }).el);
    var cc = card('Categories');
    cc.body.appendChild(barChart({ items: (d.categories || []).map(function (c) { return { label: c.category, value: c.reports }; }), unit: 'Reports', cls: 'a', max: 12 }));
    body.appendChild(grid('wide', lc, cc));
  }

  // ---------- Trends ----------
  function secTrends(root) {
    var range = '30d';
    var body = h('div', { class: 'lba-stack' });
    root.appendChild(toolbar(rangePicker(range, function (r) { range = r; reload(); }), h('span', { class: 'lba-grow' }),
      h('span', { class: 'lba-pill warn', title: 'Includes hidden and adult sites, with no minimum counts' }, 'Admin view, unfiltered')));
    root.appendChild(h('p', { class: 'lba-note' }, icon('eyeoff', 14), 'Includes hidden and adult sites, with no k anonymity limits. Do not share these numbers as they are.'));
    root.appendChild(body);
    var reload = function () { loadBlock(body, function () { return api('GET', '/trends/overview' + qs({ range: range })); }, function (d) { renderTrends(body, d, function () { return range; }); }, 6, 'cards'); };
    reload();
  }
  function renderTrends(body, d, getRange) {
    var t = d.totals || {}, daily = d.daily || [];
    body.appendChild(h('div', { class: 'lba-kpis' }, kpi('Sites', num(t.sites)), kpi('Reports', compact(t.reports)), kpi('New sites', num(t.new_sites)), kpi('Countries', num(t.countries))));
    var c1 = card('Reports per day', { actions: exportBtns('daily', getRange) });
    c1.body.appendChild(daily.length ? lineChart({ labels: daily.map(function (x) { return x.day; }), series: [{ name: 'Reports', cls: 'lb', values: daily.map(function (x) { return x.reports || 0; }) }], area: true }) : emptyState());
    var c2 = card('New sites per day');
    c2.body.appendChild(daily.length ? columnChart({ labels: daily.map(function (x) { return x.day; }), values: daily.map(function (x) { return x.new_sites || 0; }), cls: 'b', legendName: 'New sites' }) : emptyState());
    body.appendChild(grid('two', c1, c2));
    var c3 = card('Top sites', { actions: exportBtns('sites', getRange) });
    c3.classList.add('flush');
    c3.body.appendChild(dataTable({
      placeholder: 'Filter sites', sort: ['reports', 'desc'], pageSize: 10, compact: true,
      columns: [
        { key: 'host', label: 'Host', sort: true, render: function (r) { return h('span', { class: 'lba-host' }, h('b', null, r.host), r.title ? h('span', null, r.title) : null); } },
        { key: 'category', label: 'Category', sort: true },
        { key: 'reports', label: 'Reports', num: true, sort: true, render: function (r) { return num(r.reports); } },
        { key: 'growth', label: 'Growth', num: true, sort: true, value: function (r) { return r.growth || 0; }, render: function (r) { return growthCell(r.growth); } }
      ],
      load: function () { return d.top_sites || []; }
    }).el);
    var c4 = card('Categories');
    c4.body.appendChild(barChart({ items: (d.categories || []).map(function (c) { return { label: c.category, value: c.reports }; }), unit: 'Reports', cls: 'a', max: 12 }));
    body.appendChild(grid('wide', c3, c4));
    var c5 = card('Countries', { sub: 'Click a country for its top sites', actions: exportBtns('countries', getRange) });
    c5.classList.add('flush');
    var totalR = (d.countries || []).reduce(function (s, c) { return s + c.reports; }, 0) || 1;
    c5.body.appendChild(dataTable({
      placeholder: 'Filter countries', sort: ['reports', 'desc'], pageSize: 10, compact: true,
      columns: [
        { key: 'country', label: 'Country', sort: true, render: function (r) { return h('span', null, h('code', null, r.country), ' ', countryName(r.country)); }, text: function (r) { return r.country + ' ' + countryName(r.country); } },
        { key: 'reports', label: 'Reports', num: true, sort: true, render: function (r) { return num(r.reports); } },
        { key: 'share', label: 'Share', num: true, value: function (r) { return r.reports; }, render: function (r) { return pct(r.reports / totalR); } }
      ],
      load: function () { return d.countries || []; },
      onRow: function (r) { openCountry(r.country, getRange()); }
    }).el);
    var c6 = card('Rising');
    c6.body.appendChild(miniList(d.trending || [], function (s) { return growthCell(s.growth); }));
    var c7 = card('Newest');
    c7.body.appendChild(miniList(d.newest || [], function (s) { return h('span', { class: 'lba-mono lba-faint' }, fmtDay(s.first_seen)); }));
    body.appendChild(grid('three', c5, c6, c7));
  }
  function miniList(items, right) {
    if (!items.length) return emptyState('Nothing in this range.');
    return h('ol', { class: 'lba-mini' }, items.map(function (s) { return h('li', null, h('span', { class: 'lba-host' }, h('b', null, s.host), h('span', null, s.category || '')), right(s)); }));
  }
  var CN = { GE: 'Georgia', US: 'United States', DE: 'Germany', RU: 'Russia', TR: 'Turkey', AM: 'Armenia', AZ: 'Azerbaijan', UA: 'Ukraine', GB: 'United Kingdom', FR: 'France', PL: 'Poland', IL: 'Israel', NL: 'Netherlands', IT: 'Italy', ES: 'Spain', KZ: 'Kazakhstan', CA: 'Canada', ZZ: 'Unknown' };
  function countryName(c) { return CN[c] || ''; }
  function openCountry(cc, range) {
    var d = drawer(countryName(cc) || cc, { sub: 'Country ' + cc + ', range ' + range });
    loadBlock(d.body, function () { return api('GET', '/trends/country/' + enc(cc) + qs({ range: range })); }, function (x) {
      d.body.appendChild(h('div', { class: 'lba-kpis lba-kmini' }, kpi('Reports', num(x.reports)), kpi('Sites', num((x.top_sites || []).length))));
      d.body.appendChild(h('h4', { class: 'lba-h4' }, 'Top sites'));
      d.body.appendChild(barChart({ items: (x.top_sites || []).map(function (s) { return { label: s.host, value: s.reports }; }), unit: 'Reports', max: 15, labelW: 150 }));
      d.body.appendChild(h('h4', { class: 'lba-h4' }, 'Categories'));
      d.body.appendChild(barChart({ items: (x.categories || []).map(function (c) { return { label: c.category, value: c.reports }; }), unit: 'Reports', cls: 'a' }));
    }, 6);
  }

  // ---------- Recommendations / new tab ----------
  function secNewtab(root, sub) {
    root.appendChild(tabs([
      { id: 'featured', label: 'Featured sites', render: featuredTab },
      { id: 'defaults', label: 'New tab defaults', render: defaultsTab }
    ], sub, setSub));
  }
  function featuredTab(p) {
    var w = can('admin');
    var addB = w ? btn('Add featured site', { kind: 'primary', icon: 'plus' }) : null;
    var t = dataTable({
      placeholder: 'Search featured', sort: ['position', 'asc'], caption: 'Featured sites', actions: addB, pageSize: 50,
      columns: [
        { key: 'position', label: 'Pos', num: true, sort: true },
        { key: 'host', label: 'Host', sort: true, render: function (r) { return h('b', null, r.host); } },
        { key: 'category', label: 'Category', sort: true },
        { key: 'country', label: 'Country', render: function (r) { return r.country ? h('code', null, r.country) : h('span', { class: 'lba-faint' }, 'all'); } },
        { key: 'lang', label: 'Lang', render: function (r) { return r.lang ? h('code', null, r.lang) : h('span', { class: 'lba-faint' }, 'all'); } },
        { key: 'pinned', label: 'Pinned', render: function (r) { return toggleCell(r, 'pinned', t, w); } },
        { key: 'hidden', label: 'Hidden', render: function (r) { return toggleCell(r, 'hidden', t, w); } },
        { key: 'mv', label: '', render: function (r) {
          if (!w) return null;
          var up = btn('', { icon: 'up', small: true, aria: 'Move up' }), dn = btn('', { icon: 'dn', small: true, aria: 'Move down' });
          up.addEventListener('click', function () { move(r, -1, up); }); dn.addEventListener('click', function () { move(r, 1, dn); });
          return h('span', { class: 'lba-btnrow' }, up, dn);
        } }
      ],
      load: function () { return api('GET', '/featured'); },
      onRow: w ? function (r) { editFeatured(r, t); } : null
    });
    function move(r, dir, b) {
      var np = Math.max(1, (r.position || 1) + dir);
      busy(b, api('PATCH', '/featured/' + enc(r.id), { position: np })).then(function () { t.reload(); }).catch(function () {});
    }
    if (addB) addB.addEventListener('click', function () { editFeatured(null, t); });
    p.appendChild(h('p', { class: 'lba-note' }, icon('info', 14), 'Served to browsers at /v1/featured with country and language filters.'));
    if (!w) p.appendChild(roNote('admin'));
    p.appendChild(card(null, { cls: 'flush' })).body.appendChild(t.el);
  }
  function toggleCell(r, key, t, w) {
    var cb = h('input', { type: 'checkbox', class: 'lba-switch', checked: !!r[key], disabled: !w, 'aria-label': key + ' ' + r.host });
    cb.addEventListener('change', function () {
      var v = cb.checked; cb.disabled = true;
      var patch = {}; patch[key] = v;
      api('PATCH', '/featured/' + enc(r.id), patch).then(function () { r[key] = v; toast(r.host + (v ? ' is ' : ' is not ') + key); }, function (e) { cb.checked = !v; errToast(e); }).finally(function () { cb.disabled = false; });
    });
    return cb;
  }
  function editFeatured(r, t) {
    var isNew = !r;
    var fm = formModal(isNew ? 'Add featured site' : 'Edit ' + r.host, [
      { name: 'host', label: 'Host', type: 'host', required: true, value: r && r.host, placeholder: 'example.com' },
      { name: 'category', label: 'Category', required: true, value: r && r.category, maxlength: 32 },
      { name: 'country', label: 'Country', placeholder: 'GE', value: r && r.country, maxlength: 2, hint: 'Two letters. Empty means all countries.', validate: function (v) { return v && !RX.country.test(v.toUpperCase()) ? 'Use a two letter country code.' : ''; } },
      { name: 'lang', label: 'Language', type: 'select', options: [['', 'All languages'], ['en', 'English'], ['ka', 'Georgian'], ['ru', 'Russian']], value: r ? r.lang || '' : '' },
      { name: 'position', label: 'Position', type: 'number', required: true, min: 1, max: 999, value: r ? r.position : 1 },
      { name: 'pinned', label: 'Pinned', type: 'checkbox', value: r && r.pinned },
      { name: 'hidden', label: 'Hidden', type: 'checkbox', value: r && r.hidden }
    ], function (v) {
      v.host = v.host.toLowerCase(); v.country = v.country ? v.country.toUpperCase() : null; v.lang = v.lang || null;
      return (isNew ? api('POST', '/featured', v) : api('PATCH', '/featured/' + enc(r.id), v)).then(function () { t.reload(); });
    }, { cols: true, wide: true, okMsg: isNew ? 'Featured site added' : 'Saved' });
    if (!isNew) {
      var del = btn('Delete', { kind: 'danger-ghost' });
      del.classList.add('left');
      del.addEventListener('click', function () {
        confirmDlg({ title: 'Remove ' + r.host + ' from featured?', text: 'Browsers stop showing it at the next refresh.', ok: 'Remove', danger: true }).then(function (y) {
          if (y) busy(del, api('DELETE', '/featured/' + enc(r.id)), 'Removed').then(function () { fm.modal.close(); t.reload(); }).catch(function () {});
        });
      });
      fm.modal.foot.insertBefore(del, fm.modal.foot.firstChild);
    }
  }
  var ENGINES = [['google', 'Google'], ['bing', 'Bing'], ['duckduckgo', 'DuckDuckGo'], ['brave', 'Brave Search'], ['startpage', 'Startpage'], ['ecosia', 'Ecosia'], ['yandex', 'Yandex']];
  function defaultsTab(p) {
    var w = can('admin');
    var box = h('div');
    p.appendChild(h('p', { class: 'lba-note' }, icon('info', 14), 'Served at /v1/newtab-defaults. New installs use these tiles and search engines.'));
    if (!w) p.appendChild(roNote('admin'));
    p.appendChild(box);
    loadBlock(box, function () { return api('GET', '/newtab-defaults'); }, function (d) {
      var langs = d.lang || {};
      ['en', 'ka', 'ru'].forEach(function (l) { if (!langs[l]) langs[l] = { tiles: [] }; });
      var tiles = {};
      var c1 = card('Default tiles', { sub: 'One host per line, in order' });
      var tg = h('div', { class: 'lba-grid three tight' });
      Object.keys(langs).forEach(function (l) {
        var ta = h('textarea', { class: 'lba-input mono', rows: 10, spellcheck: false, disabled: !w, 'aria-label': 'Tiles for ' + l });
        ta.value = (langs[l].tiles || []).join('\n');
        var err = h('span', { class: 'lba-ferr' });
        tiles[l] = { ta: ta, err: err };
        tg.appendChild(h('div', { class: 'lba-field' }, h('label', { class: 'lba-flabel' }, { en: 'English', ka: 'Georgian', ru: 'Russian' }[l] || l, ' ', h('code', null, l)), ta, err));
      });
      c1.body.appendChild(tg);
      var rows = Object.keys(d.search_engine_by_country || {}).sort().map(function (cc) { return { cc: cc, engine: d.search_engine_by_country[cc] }; });
      var c2 = card('Search engine by country', { sub: 'Countries not listed use Google' });
      var list = h('div', { class: 'lba-kvlist' });
      function drawRows() {
        clear(list);
        rows.forEach(function (r, i) {
          var cc = h('input', { class: 'lba-input mono', value: r.cc, maxLength: 2, 'aria-label': 'Country code', disabled: !w });
          cc.addEventListener('input', function () { r.cc = cc.value.toUpperCase(); });
          var en = selectEl(ENGINES, r.engine, { label: 'Search engine', disabled: !w, onChange: function (v) { r.engine = v; } });
          var rm = w ? btn('', { icon: 'x', small: true, aria: 'Remove row', onClick: function () { rows.splice(i, 1); drawRows(); } }) : null;
          list.appendChild(h('div', { class: 'lba-kvrow' }, cc, en, rm));
        });
        if (!rows.length) list.appendChild(emptyState('No country rules.'));
      }
      drawRows();
      c2.body.appendChild(list);
      if (w) c2.body.appendChild(btn('Add country', { icon: 'plus', small: true, onClick: function () { rows.push({ cc: '', engine: 'google' }); drawRows(); } }));
      box.appendChild(grid('wide', c1, c2));
      if (!w) return;
      var save = btn('Save defaults', { kind: 'primary' });
      save.addEventListener('click', function () {
        var ok = true, out = { lang: {}, search_engine_by_country: {} };
        Object.keys(tiles).forEach(function (l) {
          var hosts = tiles[l].ta.value.split('\n').map(function (x) { return x.trim().toLowerCase(); }).filter(Boolean);
          var bad = hosts.filter(function (x) { return !RX.host.test(x); });
          tiles[l].err.textContent = bad.length ? 'Not a host: ' + bad.slice(0, 3).join(', ') : hosts.length > 24 ? 'Use 24 tiles or fewer.' : '';
          if (tiles[l].err.textContent) ok = false;
          out.lang[l] = { tiles: hosts };
        });
        var seen = {};
        rows.forEach(function (r) {
          if (!RX.country.test(r.cc) || seen[r.cc]) ok = false;
          seen[r.cc] = 1; out.search_engine_by_country[r.cc] = r.engine;
        });
        if (!ok) { toast('Fix the marked fields. Country codes must be two letters and unique.', 'err'); return; }
        busy(save, api('PUT', '/newtab-defaults', out), 'New tab defaults saved').catch(function () {});
      });
      box.appendChild(h('div', { class: 'lba-savebar' }, save));
    }, 6);
  }

  // ---------- Filters ----------
  var NET_OPTS = 'script image stylesheet css object xmlhttprequest xhr subdocument frame ping websocket webrtc document doc elemhide ehide generichide ghide genericblock specifichide shide popup popunder font media other third-party 3p first-party 1p strict1p strict3p match-case collapse domain from to denyallow csp redirect redirect-rule removeparam important all badfilter rewrite sitekey header method inline-script inline-font empty mp4 cname permissions replace urltransform'.split(' ');
  function lintFilters(text) {
    var out = [], seen = {}, lines = text.split('\n');
    lines.forEach(function (raw, i) {
      var n = i + 1, line = raw.replace(/\r$/, '');
      if (!line.trim()) return;
      if (line !== line.trim()) out.push({ line: n, level: 'warn', msg: 'Space at the start or end of the line.' });
      var l = line.trim();
      if (l[0] === '!' || /^\[Adblock/i.test(l)) return;
      if (seen[l]) out.push({ line: n, level: 'warn', msg: 'Duplicate of line ' + seen[l] + '.' }); else seen[l] = n;
      var cos = l.match(/^([^#]*)(##|#@#|#\?#|#\$#|#@\?#|#%#)(.*)$/);
      if (cos) {
        var doms = cos[1], sel = cos[3];
        if (!sel.trim()) out.push({ line: n, level: 'error', msg: 'Element hiding rule without a selector.' });
        if (doms) doms.split(',').forEach(function (dm) { dm = dm.replace(/^~/, '').trim(); if (dm && !/^[a-z0-9.*-]+$/i.test(dm)) out.push({ line: n, level: 'error', msg: 'Domain "' + cut(dm, 30) + '" is not valid.' }); });
        if (!balanced(sel)) out.push({ line: n, level: 'error', msg: 'Brackets or quotes in the selector are not balanced.' });
        return;
      }
      var rule = l.replace(/^@@/, '');
      var rx = rule.match(/^\/(.+)\/(?:\$([^/]*))?$/);
      if (rx) {
        try { new RegExp(rx[1]); } catch (e) { out.push({ line: n, level: 'error', msg: 'Regular expression does not compile.' }); }
        if (rx[2] != null) checkOpts(rx[2], n);
        return;
      }
      var dollar = rule.lastIndexOf('$'), pat = rule, opts = '';
      if (dollar >= 0 && !/^\/.*\/$/.test(rule)) { pat = rule.slice(0, dollar); opts = rule.slice(dollar + 1); }
      if (/\s/.test(pat)) out.push({ line: n, level: 'error', msg: 'Network rule contains a space.' });
      if (/^\|\|[^a-z0-9*]/i.test(pat)) out.push({ line: n, level: 'error', msg: '|| must be followed by a domain.' });
      if (pat.replace(/[|^*]/g, '').length < 3 && !opts) out.push({ line: n, level: 'warn', msg: 'Very short rule. It can block far too much.' });
      if (opts) checkOpts(opts, n);
    });
    function checkOpts(opts, n) {
      opts.split(',').forEach(function (o) {
        var name = o.trim().replace(/^~/, '').split('=')[0].toLowerCase();
        if (!name) { out.push({ line: n, level: 'error', msg: 'Empty option after $.' }); return; }
        if (NET_OPTS.indexOf(name) < 0) out.push({ line: n, level: 'warn', msg: 'Unknown option "' + cut(name, 24) + '".' });
        if (name === 'domain' || name === 'from' || name === 'to') {
          var v = o.split('=')[1] || '';
          if (!v) out.push({ line: n, level: 'error', msg: name + '= needs at least one domain.' });
          v.split('|').forEach(function (dm) { dm = dm.replace(/^~/, ''); if (v && !/^[a-z0-9.*-]+$/i.test(dm)) out.push({ line: n, level: 'error', msg: 'Domain "' + cut(dm, 30) + '" in ' + name + '= is not valid.' }); });
        }
      });
    }
    function balanced(s) {
      var st = [], pairs = { ')': '(', ']': '[', '}': '{' }, q = null;
      for (var i = 0; i < s.length; i++) {
        var c = s[i];
        if (q) { if (c === '\\') i++; else if (c === q) q = null; continue; }
        if (c === '"' || c === '\'') q = c;
        else if (c === '(' || c === '[' || c === '{') st.push(c);
        else if (pairs[c]) { if (st.pop() !== pairs[c]) return false; }
      }
      return !st.length && !q;
    }
    return out;
  }
  // line diff: common prefix and suffix, then LCS on the middle part when it is small enough
  function diffLines(a, b) {
    var A = a.split('\n'), B = b.split('\n'), pre = 0, suf = 0;
    while (pre < A.length && pre < B.length && A[pre] === B[pre]) pre++;
    while (suf < A.length - pre && suf < B.length - pre && A[A.length - 1 - suf] === B[B.length - 1 - suf]) suf++;
    var a2 = A.slice(pre, A.length - suf), b2 = B.slice(pre, B.length - suf), ops = [], i, j;
    for (i = 0; i < pre; i++) ops.push({ t: '=', s: A[i], a: i + 1, b: i + 1 });
    if (a2.length * b2.length <= 4e6) {
      var n = a2.length, m = b2.length, L = [];
      for (i = 0; i <= n; i++) L.push(new Uint32Array(m + 1));
      for (i = n - 1; i >= 0; i--) for (j = m - 1; j >= 0; j--) L[i][j] = a2[i] === b2[j] ? L[i + 1][j + 1] + 1 : Math.max(L[i + 1][j], L[i][j + 1]);
      i = 0; j = 0;
      while (i < n || j < m) {
        if (i < n && j < m && a2[i] === b2[j]) { ops.push({ t: '=', s: a2[i], a: pre + i + 1, b: pre + j + 1 }); i++; j++; }
        else if (j < m && (i >= n || L[i][j + 1] > L[i + 1][j])) { ops.push({ t: '+', s: b2[j], b: pre + j + 1 }); j++; }
        else { ops.push({ t: '-', s: a2[i], a: pre + i + 1 }); i++; }
      }
    } else {
      a2.forEach(function (s, k) { ops.push({ t: '-', s: s, a: pre + k + 1 }); });
      b2.forEach(function (s, k) { ops.push({ t: '+', s: s, b: pre + k + 1 }); });
    }
    for (i = 0; i < suf; i++) ops.push({ t: '=', s: A[A.length - suf + i], a: A.length - suf + i + 1, b: B.length - suf + i + 1 });
    return ops;
  }
  function diffView(ops) {
    var add = 0, del = 0;
    ops.forEach(function (o) { if (o.t === '+') add++; if (o.t === '-') del++; });
    var box = h('div', { class: 'lba-diff', role: 'table', 'aria-label': 'Changes' });
    var keep = ops.map(function () { return false; });
    ops.forEach(function (o, i) { if (o.t !== '=') for (var k = Math.max(0, i - 3); k <= Math.min(ops.length - 1, i + 3); k++) keep[k] = true; });
    var skipped = 0;
    function flush() { if (skipped) { box.appendChild(h('div', { class: 'lba-dskip' }, skipped + ' unchanged lines')); skipped = 0; } }
    ops.forEach(function (o, i) {
      if (!keep[i]) { skipped++; return; }
      flush();
      box.appendChild(h('div', { class: 'lba-dline ' + (o.t === '+' ? 'add' : o.t === '-' ? 'del' : '') },
        h('span', { class: 'lba-dn' }, o.a || ''), h('span', { class: 'lba-dn' }, o.b || ''), h('span', { class: 'lba-dm' }, o.t === '=' ? ' ' : o.t), h('span', { class: 'lba-ds' }, o.s || ' ')));
    });
    flush();
    if (!add && !del) box.appendChild(emptyState('No changes.'));
    return { el: box, add: add, del: del };
  }
  function secFilters(root, sub) {
    root.appendChild(tabs([
      { id: 'editor', label: 'Editor', render: filtersEditor },
      { id: 'history', label: 'History', render: filtersHistory },
      { id: 'reports', label: 'Broken site reports', render: filterReports }
    ], sub, setSub));
  }
  function filtersEditor(p) {
    var w = can('admin');
    var box = h('div');
    p.appendChild(box);
    loadBlock(box, function () { return api('GET', '/filters'); }, function (d) {
      var original = String(d.text || '');
      var ta = h('textarea', { class: 'lba-codeta', spellcheck: false, wrap: 'off', readOnly: !w, 'aria-label': 'Filter list', autocomplete: 'off' });
      ta.setAttribute('autocapitalize', 'off');
      ta.value = original;
      var gutter = h('div', { class: 'lba-gutter', 'aria-hidden': 'true' });
      var editor = h('div', { class: 'lba-code' }, gutter, ta);
      var stat = h('span', { class: 'lba-faint lba-small' });
      var lintBox = h('div', { class: 'lba-lint', 'aria-live': 'polite' });
      var save = w ? btn('Review and save', { kind: 'primary', disabled: true }) : null;
      var revert = w ? btn('Undo changes', { disabled: true }) : null;
      var issues = [];
      function lines() { var n = 1; for (var i = 0; i < ta.value.length; i++) if (ta.value.charCodeAt(i) === 10) n++; return n; }
      function drawGutter() {
        var n = lines(), bad = {};
        issues.forEach(function (x) { bad[x.line] = bad[x.line] === 'error' ? 'error' : x.level; });
        if (gutter.childNodes.length !== n || gutter.dataset.sig !== JSON.stringify(bad)) {
          clear(gutter);
          var frag = document.createDocumentFragment();
          for (var i = 1; i <= n; i++) frag.appendChild(h('div', { class: bad[i] ? 'ln ' + bad[i] : 'ln' }, String(i)));
          gutter.appendChild(frag);
          gutter.dataset.sig = JSON.stringify(bad);
        }
        gutter.scrollTop = ta.scrollTop;
      }
      function gotoLine(n) {
        var pos = 0, cur = 1;
        while (cur < n && pos >= 0) { pos = ta.value.indexOf('\n', pos) + 1; cur++; if (pos === 0) break; }
        ta.focus(); ta.setSelectionRange(pos, ta.value.indexOf('\n', pos) < 0 ? ta.value.length : ta.value.indexOf('\n', pos));
        var lh = parseFloat(getComputedStyle(ta).lineHeight) || 20;
        ta.scrollTop = Math.max(0, (n - 4) * lh);
      }
      function relint() {
        issues = lintFilters(ta.value);
        var errs = issues.filter(function (x) { return x.level === 'error'; }).length, warns = issues.length - errs;
        clear(lintBox);
        lintBox.appendChild(h('div', { class: 'lba-linthead' }, errs || warns ? [errs ? pill(errs + (errs === 1 ? ' error' : ' errors'), 'bad') : null, warns ? pill(warns + (warns === 1 ? ' warning' : ' warnings'), 'warn') : null] : pill('No problems found', 'ok'),
          h('span', { class: 'lba-faint lba-small' }, 'Basic EasyList checks in your browser. The server validates again on save.')));
        if (issues.length) lintBox.appendChild(h('ul', null, issues.slice(0, 100).map(function (x) {
          return h('li', null, h('button', { type: 'button', class: 'lba-lintb ' + x.level, onclick: function () { gotoLine(x.line); } }, h('span', { class: 'lba-mono' }, 'Line ' + x.line), x.msg));
        }), issues.length > 100 ? h('li', { class: 'lba-faint' }, (issues.length - 100) + ' more') : null));
        var rules = ta.value.split('\n').filter(function (l) { l = l.trim(); return l && l[0] !== '!' && l[0] !== '['; }).length;
        stat.textContent = num(lines()) + ' lines, ' + num(rules) + ' rules';
        var changed = ta.value !== original;
        if (save) { save.disabled = !changed; revert.disabled = !changed; }
        drawGutter();
      }
      var slow = debounce(relint, 250);
      ta.addEventListener('input', function () { drawGutter(); slow(); });
      ta.addEventListener('scroll', function () { gutter.scrollTop = ta.scrollTop; });
      ta.addEventListener('keydown', function (e) {
        if (e.key === 'Tab' && !e.shiftKey && w) { e.preventDefault(); var s = ta.selectionStart; ta.setRangeText('\t', s, ta.selectionEnd, 'end'); slow(); }
      });
      var head = h('div', { class: 'lba-edhead' }, h('span', { class: 'lba-pill acc' }, 'Version ' + (d.version || 0)), stat, h('span', { class: 'lba-grow' }),
        h('a', { href: 'https://back.lightbrowser.net/v1/filters/adblock.txt', target: '_blank', rel: 'noopener noreferrer', class: 'lba-link lba-small' }, 'Public list'), revert, save);
      box.appendChild(card(null, { cls: 'ed' })).body.appendChild(h('div', null, head, editor, lintBox));
      if (!w) box.appendChild(roNote('admin'));
      relint();
      if (!w) return;
      revert.addEventListener('click', function () { confirmDlg({ title: 'Undo all changes?', text: 'The editor goes back to version ' + d.version + '.', ok: 'Undo changes', danger: true }).then(function (y) { if (y) { ta.value = original; relint(); } }); });
      save.addEventListener('click', function () {
        var errs = issues.filter(function (x) { return x.level === 'error'; });
        if (errs.length) { toast('Fix ' + errs.length + ' error' + (errs.length > 1 ? 's' : '') + ' first.', 'err'); gotoLine(errs[0].line); return; }
        var dv = diffView(diffLines(original, ta.value));
        var m = modal('Review changes', { sub: '+' + dv.add + ' lines, -' + dv.del + ' lines against version ' + d.version, wide: true });
        m.body.appendChild(dv.el);
        var ok = btn('Save as version ' + ((d.version || 0) + 1), { kind: 'primary' });
        ok.addEventListener('click', function () {
          busy(ok, api('PUT', '/filters', { text: ta.value }), 'Filters saved. Browsers get them at the next update.').then(function (r) {
            m.close();
            original = ta.value;
            d.version = r && r.version ? r.version : (d.version || 0) + 1;
            head.querySelector('.lba-pill').textContent = 'Version ' + d.version;
            relint();
          }).catch(function (e) {
            if (e.data && Array.isArray(e.data.errors)) { m.close(); toast('The server found ' + e.data.errors.length + ' problems.', 'err'); }
          });
        });
        m.foot.appendChild(btn('Keep editing', { onClick: m.close }));
        m.foot.appendChild(ok);
      });
    }, 10);
  }
  function filtersHistory(p) {
    var w = can('admin');
    var cur = 0;
    var t = dataTable({
      placeholder: 'Search history', sort: ['version', 'desc'], caption: 'Filter history', search: false,
      columns: [
        { key: 'version', label: 'Version', num: true, sort: true, render: function (r) { return h('span', null, String(r.version), r.version === cur ? h('span', { class: 'lba-pill acc lba-ml' }, 'current') : null); } },
        { key: 'at', label: 'Saved', sort: true, date: true, render: function (r) { return dateCell(r.at); } },
        { key: 'admin', label: 'By' },
        { key: 'lines', label: 'Lines', num: true, sort: true, render: function (r) { return num(r.lines); } },
        { key: 'x', label: '', render: function (r) {
          var cmp = btn('Compare', { small: true });
          cmp.addEventListener('click', function () { compareVersion(r.version, cur, cmp); });
          var vw = btn('View', { small: true });
          vw.addEventListener('click', function () { viewVersion(r.version, vw); });
          var rb = w && r.version !== cur ? btn('Roll back', { small: true, kind: 'danger-ghost' }) : null;
          if (rb) rb.addEventListener('click', function () {
            confirmDlg({ title: 'Roll back to version ' + r.version + '?', text: 'This saves the text of version ' + r.version + ' as a new version. Browsers get it at the next update.', ok: 'Roll back', danger: true }).then(function (y) {
              if (y) busy(rb, api('POST', '/filters/rollback', { version: r.version }), 'Rolled back to version ' + r.version).then(function () { t.reload(); }).catch(function () {});
            });
          });
          return h('span', { class: 'lba-btnrow' }, vw, r.version !== cur ? cmp : null, rb);
        } }
      ],
      load: function () { return api('GET', '/filters').then(function (d) { cur = d.version; return d.history || []; }); }
    });
    if (!w) p.appendChild(roNote('admin'));
    p.appendChild(card(null, { cls: 'flush' })).body.appendChild(t.el);
  }
  function compareVersion(v, cur, b) {
    busy(b, Promise.all([getFilterVersion(v), api('GET', '/filters')])).then(function (r) {
      var dv = diffView(diffLines(String(r[0].text || ''), String(r[1].text || '')));
      var m = modal('Version ' + v + ' against version ' + cur, { sub: '+' + dv.add + ' lines, -' + dv.del + ' lines', wide: true });
      m.body.appendChild(dv.el);
      m.foot.appendChild(btn('Close', { onClick: m.close }));
    }).catch(function () {});
  }
  function filterReports(p) {
    var w = can('moderator');
    var t = dataTable({
      placeholder: 'Search reports', sort: ['at', 'desc'], caption: 'Broken site reports',
      columns: [
        { key: 'at', label: 'Time', sort: true, date: true, render: function (r) { return dateCell(r.at); } },
        { key: 'host', label: 'Site', sort: true, render: function (r) { return h('b', null, r.host || r.url); } },
        { key: 'note', label: 'What broke', text: function (r) { return (r.note || r.text || '') + ' ' + (r.admin_note || ''); }, render: function (r) { return h('span', { class: 'lba-wrap' }, cut(r.note || r.text || 'No note', 120), r.admin_note ? h('span', { class: 'lba-faint' }, ' Admin note: ' + cut(r.admin_note, 60)) : null); } },
        { key: 'version', label: 'Version', cls: 'lba-mono' },
        { key: 'status', label: 'Status', sort: true, render: function (r) {
          if (!w) return statusPill(r.status);
          return selectEl([['new', 'New'], ['in_progress', 'In progress'], ['done', 'Done']], r.status, { small: true, label: 'Status for ' + r.host, onChange: function (v) {
            api('PATCH', '/filter-reports/' + enc(r.id), { status: v }).then(function () { r.status = v; toast('Status saved'); }, errToast);
          } });
        } },
        { key: 'x', label: '', render: function (r) {
          if (!can('admin') || r.status === 'done') return null;
          return btn('Add exception', { small: true, icon: 'plus', title: 'Stop blocking on this site', onClick: function () { addException(r, t); } });
        } }
      ],
      onRow: w ? function (r) {
        formModal('Note for ' + r.host, [{ name: 'admin_note', label: 'Admin note', type: 'textarea', rows: 5, maxlength: 5000, value: r.admin_note }],
          function (v) { return api('PATCH', '/filter-reports/' + enc(r.id), v).then(function () { r.admin_note = v.admin_note; t.refresh(); }); }, { okMsg: 'Note saved' });
      } : null,
      load: function () { return api('GET', '/filter-reports' + qs({ limit: 1000 })); }
    });
    p.appendChild(card(null, { cls: 'flush' })).body.appendChild(t.el);
  }

  // ---------- Releases ----------
  function secReleases(root, sub) {
    root.appendChild(tabs([
      { id: 'health', label: 'Adoption', render: releaseHealth },
      { id: 'list', label: 'Releases', render: releasesList },
      { id: 'policy', label: 'Update policy', render: updatePolicy }
    ], sub, setSub));
  }
  function relDownloads(r) {
    if (r.downloads != null) return r.downloads;
    return (r.assets || []).reduce(function (s, a) { return s + (a.downloads || a.download_count || 0); }, 0);
  }
  function releasesList(p) {
    var t = dataTable({
      placeholder: 'Search releases', sort: ['published_at', 'desc'], caption: 'Releases',
      columns: [
        { key: 'tag', label: 'Tag', sort: true, text: function (r) { return r.tag || r.tag_name || ''; }, render: function (r) { return h('b', { class: 'lba-mono' }, r.tag || r.tag_name); } },
        { key: 'name', label: 'Name', sort: true },
        { key: 'published_at', label: 'Published', sort: true, date: true, render: function (r) { return dateCell(r.published_at); } },
        { key: 'channel', label: 'Channel', render: function (r) { return r.prerelease ? pill('beta', 'warn') : pill('stable', 'ok'); } },
        { key: 'downloads', label: 'Downloads', num: true, sort: true, value: relDownloads, render: function (r) { return num(relDownloads(r)); } }
      ],
      load: function () { return api('GET', '/releases'); },
      onRow: function (r) {
        var d = drawer(r.tag || r.tag_name, { sub: (r.name || '') + ', published ' + fmtDate(r.published_at) });
        d.body.appendChild(h('div', { class: 'lba-kpis lba-kmini' }, kpi('Downloads', num(relDownloads(r))), kpi('Files', num((r.assets || []).length))));
        var assets = (r.assets || []).map(function (a) { return { label: a.name, value: a.downloads || a.download_count || 0 }; }).sort(function (a, b) { return b.value - a.value; });
        d.body.appendChild(h('h4', { class: 'lba-h4' }, 'Downloads by file'));
        d.body.appendChild(barChart({ items: assets, unit: 'Downloads', labelW: 170, max: 20 }));
        if (r.html_url || r.url) d.body.appendChild(h('p', null, h('a', { class: 'lba-link', href: safeUrl(r.html_url || r.url), target: '_blank', rel: 'noopener noreferrer' }, 'Open on GitHub')));
      }
    });
    p.appendChild(h('p', { class: 'lba-note' }, icon('info', 14), 'From the GitHub releases API, cached on the server for 10 minutes.'));
    p.appendChild(card(null, { cls: 'flush' })).body.appendChild(t.el);
  }
  function safeUrl(u) { try { var x = new URL(u); return x.protocol === 'https:' ? x.href : '#'; } catch (e) { return '#'; } }
  function updatePolicy(p) {
    var w = can('admin');
    var box = h('div');
    if (!w) p.appendChild(roNote('admin'));
    p.appendChild(box);
    loadBlock(box, function () { return api('GET', '/update-policy'); }, function (d) {
      var ch = d.channels || {};
      ['stable', 'beta'].forEach(function (k) { if (!ch[k]) ch[k] = { rollout_percent: 100, paused: false, min_version: '' }; });
      var forms = {};
      var g = h('div', { class: 'lba-grid two' });
      Object.keys(ch).forEach(function (k) {
        var c = ch[k];
        var c1 = card(k[0].toUpperCase() + k.slice(1) + ' channel', { sub: c.paused ? 'Paused' : 'Live' });
        var range = h('input', { type: 'range', min: 0, max: 100, step: 1, value: c.rollout_percent, class: 'lba-range', disabled: !w, 'aria-label': 'Rollout percent' });
        var out = h('output', { class: 'lba-rangeo' }, c.rollout_percent + '%');
        function upd() { out.textContent = range.value + '%'; }
        range.addEventListener('input', upd);
        var f = makeForm([
          { name: 'min_version', label: 'Minimum version', mono: true, value: c.min_version, placeholder: '1.2.0', hint: 'Older versions must update. The API marks that as required.', validate: function (v) { return v && !RX.version.test(v) ? 'Use a version like 1.4.2.' : ''; } },
          { name: 'paused', label: 'Pause updates on this channel', type: 'checkbox', value: c.paused }
        ], { readOnly: !w });
        c1.body.appendChild(h('div', { class: 'lba-field' }, h('span', { class: 'lba-flabel' }, 'Rollout'), h('div', { class: 'lba-rangerow' }, range, out), h('span', { class: 'lba-hint' }, 'Share of users on this channel that get the newest version now.')));
        c1.body.appendChild(f.el);
        upd();
        forms[k] = { f: f, range: range };
        g.appendChild(c1);
      });
      box.appendChild(g);
      box.appendChild(h('p', { class: 'lba-note' }, icon('info', 14), 'Browsers ask /v1/update/policy before they update. Versions below the minimum get required: true and always update, even while the channel is paused.'));
      if (!w) return;
      var save = btn('Save policy', { kind: 'primary' });
      save.addEventListener('click', function () {
        var out = { channels: {} }, ok = true, pausing = [];
        Object.keys(forms).forEach(function (k) {
          if (!forms[k].f.validate()) ok = false;
          var v = forms[k].f.values();
          out.channels[k] = { rollout_percent: +forms[k].range.value, paused: v.paused, min_version: v.min_version || '' };
          if (v.paused && !ch[k].paused) pausing.push(k);
        });
        if (!ok) return;
        var p2 = pausing.length ? confirmDlg({ title: 'Pause ' + pausing.join(' and ') + '?', text: 'No browser on this channel gets updates until you resume it.', ok: 'Pause and save', danger: true }) : Promise.resolve(true);
        p2.then(function (y) { if (y) busy(save, api('PUT', '/update-policy', out), 'Update policy saved').then(function () { Object.keys(out.channels).forEach(function (k) { ch[k] = out.channels[k]; }); }).catch(function () {}); });
      });
      box.appendChild(h('div', { class: 'lba-savebar' }, save));
    }, 6);
  }

  // ---------- Announcements ----------
  var LANGS = [['en', 'English'], ['ka', 'Georgian'], ['ru', 'Russian']];
  function secAnnouncements(root) {
    var w = can('admin');
    var addB = w ? btn('New announcement', { kind: 'primary', icon: 'plus' }) : null;
    if (addB) addB.dataset.act = 'new-announcement';
    var t = dataTable({
      placeholder: 'Search announcements', sort: ['starts_at', 'desc'], caption: 'Announcements', actions: addB,
      columns: [
        { key: 'text_en', label: 'Text', sort: true, render: function (r) { return h('span', { class: 'lba-wrap' }, cut(r.text_en, 90)); } },
        { key: 'where', label: 'Where', sort: true, render: function (r) { return pill(r.where === 'about' ? 'About page' : 'New tab', 'mute'); } },
        { key: 'target', label: 'Target', text: function (r) { return targetText(r); }, render: function (r) { return h('span', { class: 'lba-small' }, targetText(r)); } },
        { key: 'starts_at', label: 'Starts', sort: true, date: true, render: function (r) { return dateCell(r.starts_at); } },
        { key: 'ends_at', label: 'Ends', sort: true, date: true, render: function (r) { return dateCell(r.ends_at); } },
        { key: 'active', label: 'State', sort: true, render: function (r) { return annState(r); } }
      ],
      load: function () { return api('GET', '/announcements'); },
      onRow: function (r) { editAnnouncement(r, t); }
    });
    if (addB) addB.addEventListener('click', function () { editAnnouncement(null, t); });
    root.appendChild(h('p', { class: 'lba-note' }, icon('info', 14), 'Browsers fetch /v1/announcements with their version, language and country, and show the banner that matches.'));
    if (!w) root.appendChild(roNote('admin'));
    root.appendChild(card(null, { cls: 'flush' })).body.appendChild(t.el);
  }
  function targetText(r) {
    var p = [];
    if (r.min_version || r.max_version) p.push('v' + (r.min_version || 'any') + ' to ' + (r.max_version || 'any'));
    if (r.country) p.push(r.country);
    return p.length ? p.join(', ') : 'Everyone';
  }
  function annState(r) {
    var now = new Date(), s = toDate(r.starts_at), e = toDate(r.ends_at);
    if (!r.active) return pill('off', 'mute');
    if (s && s > now) return pill('scheduled', 'info');
    if (e && e < now) return pill('ended', 'mute');
    return pill('live', 'ok');
  }
  function bannerPreview() {
    var text = h('p', { class: 'lba-bntext' });
    var x = h('span', { class: 'lba-bnx', 'aria-hidden': 'true' }, icon('x', 14));
    var banner = h('div', { class: 'lba-bn' }, h('span', { class: 'lba-bni' }, icon('info', 16)), text, x);
    var frame = h('div', { class: 'lba-pv newtab' },
      h('div', { class: 'lba-pvbar' }, h('i'), h('i'), h('i'), h('span', null, 'New tab')),
      h('div', { class: 'lba-pvbody' }, banner, h('div', { class: 'lba-pvsearch' }, 'Search or type a site'), h('div', { class: 'lba-pvtiles' }, [1, 2, 3, 4, 5, 6].map(function () { return h('span'); }))));
    return {
      el: frame,
      update: function (v, lang) {
        var s = v['text_' + lang] || '';
        text.textContent = s || (v.text_en ? v.text_en : 'Your announcement text shows here.');
        text.classList.toggle('ph', !s);
        text.setAttribute('lang', s ? lang : 'en');
        x.hidden = !v.dismissible;
        frame.className = 'lba-pv ' + (v.where === 'about' ? 'about' : 'newtab');
        frame.querySelector('.lba-pvbar span').textContent = v.where === 'about' ? 'About Light Browser' : 'New tab';
      }
    };
  }
  function editAnnouncement(r, t) {
    var w = can('admin'), isNew = !r;
    r = r || { where: 'newtab', dismissible: true, active: false, starts_at: new Date().toISOString(), ends_at: new Date(Date.now() + 14 * 864e5).toISOString() };
    var d = drawer(isNew ? 'New announcement' : 'Edit announcement', { sub: 'Banner shown inside the browser', wide: true });
    var lang = 'en';
    var texts = {};
    var tabBar = h('div', { class: 'lba-tabs small', role: 'tablist' });
    var taWrap = h('div');
    var pv = bannerPreview();
    var count = h('span', { class: 'lba-hint' });
    LANGS.forEach(function (l) {
      var ta = h('textarea', { class: 'lba-input', rows: 3, maxLength: 280, lang: l[0], disabled: !w, 'aria-label': 'Text in ' + l[1] });
      ta.value = r['text_' + l[0]] || '';
      ta.hidden = l[0] !== 'en';
      ta.addEventListener('input', update);
      texts[l[0]] = ta;
      taWrap.appendChild(ta);
      var b = h('button', { type: 'button', role: 'tab', 'aria-selected': l[0] === 'en' ? 'true' : 'false', data: { id: l[0] } }, l[1], l[0] === 'en' ? h('span', { class: 'lba-req' }, ' *') : null);
      b.addEventListener('click', function () {
        lang = l[0];
        Array.prototype.forEach.call(tabBar.children, function (x) { x.setAttribute('aria-selected', x.dataset.id === lang ? 'true' : 'false'); });
        Object.keys(texts).forEach(function (k) { texts[k].hidden = k !== lang; });
        update(); texts[lang].focus();
      });
      tabBar.appendChild(b);
    });
    var err = h('span', { class: 'lba-ferr' });
    var f = makeForm([
      { name: 'where', label: 'Where', type: 'select', options: [['newtab', 'New tab page'], ['about', 'About page']], value: r.where },
      { name: 'country', label: 'Country', maxlength: 2, placeholder: 'All', value: r.country, validate: function (v) { return v && !RX.country.test(v.toUpperCase()) ? 'Use a two letter code.' : ''; } },
      { name: 'min_version', label: 'From version', mono: true, value: r.min_version, placeholder: 'Any', validate: function (v) { return v && !RX.version.test(v) ? 'Use a version like 1.4.0.' : ''; } },
      { name: 'max_version', label: 'Up to version', mono: true, value: r.max_version, placeholder: 'Any', validate: function (v) { return v && !RX.version.test(v) ? 'Use a version like 1.4.0.' : ''; } },
      { name: 'starts_at', label: 'Starts', type: 'datetime', required: true, value: r.starts_at },
      { name: 'ends_at', label: 'Ends', type: 'datetime', required: true, value: r.ends_at, validate: function (v, all) { return v && all.starts_at && new Date(v) <= new Date(all.starts_at) ? 'Must be after the start.' : ''; } },
      { name: 'dismissible', label: 'People can close it', type: 'checkbox', value: r.dismissible },
      { name: 'active', label: 'Active', type: 'checkbox', value: r.active, hint: 'Only active announcements are served.' }
    ], { cols: true, readOnly: !w, onInput: update });
    function vals() { var v = f.values(); LANGS.forEach(function (l) { v['text_' + l[0]] = texts[l[0]].value.trim(); }); return v; }
    function update() {
      var v = vals();
      pv.update(v, lang);
      count.textContent = texts[lang].value.length + ' of 280 characters' + (lang !== 'en' && !texts[lang].value ? '. Empty falls back to English.' : '');
      if (texts.en.value.trim()) err.textContent = '';
    }
    d.body.appendChild(h('div', { class: 'lba-field full' }, h('span', { class: 'lba-flabel' }, 'Text'), tabBar, taWrap, count, err));
    d.body.appendChild(h('div', { class: 'lba-field full' }, h('span', { class: 'lba-flabel' }, 'Live preview'), pv.el));
    d.body.appendChild(f.el);
    update();
    if (!w) { d.body.appendChild(roNote('admin')); return; }
    var save = btn(isNew ? 'Create' : 'Save changes', { kind: 'primary' });
    save.addEventListener('click', function () {
      var ok = f.validate();
      if (!texts.en.value.trim()) { err.textContent = 'English text is required.'; if (lang !== 'en') tabBar.firstChild.click(); ok = false; }
      if (!ok) return;
      var v = vals();
      v.country = v.country ? v.country.toUpperCase() : null; v.min_version = v.min_version || null; v.max_version = v.max_version || null;
      busy(save, isNew ? api('POST', '/announcements', v) : api('PATCH', '/announcements/' + enc(r.id), v), isNew ? 'Announcement created' : 'Announcement saved').then(function () { d.close(); t.reload(); }).catch(function () {});
    });
    var del = null;
    if (!isNew) {
      del = btn('Delete', { kind: 'danger-ghost' });
      del.addEventListener('click', function () {
        confirmDlg({ title: 'Delete this announcement?', text: 'Browsers stop showing it at their next check.', ok: 'Delete', danger: true }).then(function (y) {
          if (y) busy(del, api('DELETE', '/announcements/' + enc(r.id)), 'Announcement deleted').then(function () { d.close(); t.reload(); }).catch(function () {});
        });
      });
    }
    d.foot.appendChild(h('div', { class: 'lba-lfrow' }, del, h('span', { class: 'lba-grow' }), btn('Cancel', { onClick: d.close }), save));
  }

  // ---------- Email ----------
  function secEmail(root) {
    var segs = [['all', 'All users who did not unsubscribe'], ['active_7d', 'Active in the last 7 days'], ['active_30d', 'Active in the last 30 days'], ['inactive_30d', 'Not active for 30 days']];
    var lang = 'en';
    var bodies = {};
    var c = card('Send an email', { sub: 'Each email carries an unsubscribe link. Users who unsubscribed are skipped.' });
    var f = makeForm([
      { name: 'segment', label: 'Who gets it', type: 'select', options: segs, value: 'active_30d', full: true, hint: 'Locked accounts and users who unsubscribed are always skipped.' },
      { name: 'subject', label: 'Subject', required: true, maxlength: 120, full: true }
    ]);
    var tabBar = h('div', { class: 'lba-tabs small', role: 'tablist' });
    var taWrap = h('div');
    var err = h('span', { class: 'lba-ferr' });
    var preview = h('div', { class: 'lba-mailpv' });
    LANGS.forEach(function (l) {
      var ta = h('textarea', { class: 'lba-input', rows: 10, maxLength: 20000, lang: l[0], 'aria-label': 'Body in ' + l[1] });
      ta.hidden = l[0] !== 'en';
      ta.addEventListener('input', draw);
      bodies[l[0]] = ta; taWrap.appendChild(ta);
      var b = h('button', { type: 'button', role: 'tab', 'aria-selected': l[0] === 'en' ? 'true' : 'false', data: { id: l[0] } }, l[1]);
      b.addEventListener('click', function () {
        lang = l[0];
        Array.prototype.forEach.call(tabBar.children, function (x) { x.setAttribute('aria-selected', x.dataset.id === lang ? 'true' : 'false'); });
        Object.keys(bodies).forEach(function (k) { bodies[k].hidden = k !== lang; });
        draw();
      });
      tabBar.appendChild(b);
    });
    f.input('subject').addEventListener('input', draw);
    function draw() {
      clear(preview);
      var body = bodies[lang].value || bodies.en.value;
      preview.appendChild(h('div', { class: 'lba-mailh' }, h('span', null, 'From Light Browser'), h('b', null, f.input('subject').value || 'Subject')));
      var p = h('div', { class: 'lba-mailb', lang: bodies[lang].value ? lang : 'en' });
      (body || 'The email text shows here. Plain text, one empty line between paragraphs.').split(/\n{2,}/).forEach(function (para) { p.appendChild(h('p', null, para)); });
      preview.appendChild(p);
      preview.appendChild(h('p', { class: 'lba-mailf' }, 'You get this because you have a Light Browser account. Unsubscribe'));
    }
    var send = btn('Send email', { kind: 'primary', icon: 'mail' });
    var status = h('div');
    send.addEventListener('click', function () {
      var ok = f.validate();
      if (!bodies.en.value.trim()) { err.textContent = 'English text is required.'; ok = false; } else err.textContent = '';
      if (!ok) return;
      var v = f.values(), segName = segs.filter(function (s) { return s[0] === v.segment; })[0][1];
      confirmDlg({ title: 'Send this email?', text: 'Recipients: ' + segName + '. Sent emails cannot be called back.', ok: 'Send now', danger: true }).then(function (y) {
        if (!y) return;
        send.disabled = true; send.classList.add('busy');
        api('POST', '/email/send', { segment: v.segment, subject: v.subject, body_en: bodies.en.value, body_ka: bodies.ka.value, body_ru: bodies.ru.value }).then(function (r) {
          var n = r && (r.queued != null ? r.queued : r.recipients);
          toast('Email queued' + (n != null ? ' for ' + num(n) + (n === 1 ? ' person' : ' people') : ''));
          clear(status);
        }, function (e) {
          clear(status);
          if (e.status === 501) status.appendChild(notConfigured());
          else errToast(e);
        }).finally(function () { send.disabled = false; send.classList.remove('busy'); });
      });
    });
    c.body.appendChild(h('div', { class: 'lba-grid two tight' },
      h('div', null, f.el, h('div', { class: 'lba-field full' }, h('span', { class: 'lba-flabel' }, 'Text', h('span', { class: 'lba-req' }, ' *')), tabBar, taWrap, h('span', { class: 'lba-hint' }, 'Plain text only. Georgian and Russian fall back to English when empty.'), err)),
      h('div', null, h('span', { class: 'lba-flabel' }, 'Preview'), preview)));
    c.body.appendChild(status);
    c.body.appendChild(h('div', { class: 'lba-savebar' }, send));
    root.appendChild(c);
    draw();
  }

  function notConfigured() {
    return h('div', { class: 'lba-alert warn lba-nc', role: 'alert' }, icon('mail', 18),
      h('span', null, h('b', null, 'Email is not configured on the server. '), 'Nothing was sent. Set SMTP_URL in the server environment and restart the API, then try again.'));
  }

  // ---------- AI & MCP ----------
  function secAi(root) {
    var range = '30d';
    var top = h('div', { class: 'lba-stack' });
    root.appendChild(toolbar(rangePicker(range, function (r) { range = r; reload(); }), h('span', { class: 'lba-grow' }), h('span', { class: 'lba-faint lba-small' }, 'Anonymous counters from browsers that opt in')));
    root.appendChild(top);
    var reload = function () {
      loadBlock(top, function () { return api('GET', '/ai/stats' + qs({ range: range })); }, function (d) {
        var daily = d.daily || [], t = d.totals || {};
        top.appendChild(h('div', { class: 'lba-kpis' }, kpi('Assistant sessions', num(t.sessions)), kpi('MCP connects', num(t.mcp_connects)), t.opted_in != null ? kpi('Browsers sending counters', num(t.opted_in)) : null));
        var c = card('Per day');
        c.body.appendChild(daily.length ? lineChart({ labels: daily.map(function (x) { return x.day; }), series: [{ name: 'Sessions', cls: 'lb', values: daily.map(function (x) { return x.sessions || 0; }) }, { name: 'MCP connects', cls: 'b', values: daily.map(function (x) { return x.mcp_connects || 0; }) }] }) : emptyState('No counters yet. This stays empty until browsers opt in.'));
        top.appendChild(c);
      }, 4, 'cards');
    };
    reload();
    var w = can('admin');
    var c2 = card('Assistant defaults', { sub: 'Served at /v1/ai/defaults' });
    root.appendChild(c2);
    loadBlock(c2.body, function () { return api('GET', '/ai/defaults'); }, function (d) {
      var limits = d.default_limits || {};
      var ta = h('textarea', { class: 'lba-input mono', rows: 10, disabled: !w, 'aria-label': 'Risky words', spellcheck: false });
      ta.value = (d.risky_words || []).join('\n');
      var rows = Object.keys(limits).map(function (k) { return { k: k, v: limits[k] }; });
      var list = h('div', { class: 'lba-kvlist' });
      function drawRows() {
        clear(list);
        rows.forEach(function (r, i) {
          var k = h('input', { class: 'lba-input mono', value: r.k, 'aria-label': 'Limit name', disabled: !w });
          var v = h('input', { class: 'lba-input mono', type: 'number', min: 0, value: r.v, 'aria-label': 'Limit value', disabled: !w });
          k.addEventListener('input', function () { r.k = k.value.trim(); });
          v.addEventListener('input', function () { r.v = v.value === '' ? null : Number(v.value); });
          list.appendChild(h('div', { class: 'lba-kvrow' }, k, v, w ? btn('', { icon: 'x', small: true, aria: 'Remove', onClick: function () { rows.splice(i, 1); drawRows(); } }) : null));
        });
      }
      drawRows();
      c2.body.appendChild(h('div', { class: 'lba-grid two tight' },
        h('div', { class: 'lba-field' }, h('label', { class: 'lba-flabel' }, 'Risky words'), ta, h('span', { class: 'lba-hint' }, 'One per line. The assistant asks before acting on pages that contain them.')),
        h('div', { class: 'lba-field' }, h('span', { class: 'lba-flabel' }, 'Default limits'), list, w ? btn('Add limit', { icon: 'plus', small: true, onClick: function () { rows.push({ k: '', v: 0 }); drawRows(); } }) : null)));
      if (!w) { c2.body.appendChild(roNote('admin')); return; }
      var save = btn('Save defaults', { kind: 'primary' });
      save.addEventListener('click', function () {
        var out = { risky_words: ta.value.split('\n').map(function (x) { return x.trim(); }).filter(Boolean), default_limits: {} }, ok = true;
        rows.forEach(function (r) { if (!/^[a-z_][a-z0-9_]*$/.test(r.k) || r.v == null || isNaN(r.v) || r.v < 0) ok = false; out.default_limits[r.k] = r.v; });
        if (!ok) { toast('Limit names use lowercase letters and _, values are numbers of 0 or more.', 'err'); return; }
        busy(save, api('PUT', '/ai/defaults', out), 'AI defaults saved').catch(function () {});
      });
      c2.body.appendChild(h('div', { class: 'lba-savebar' }, save));
    }, 5);
  }

  // ---------- Feedback ----------
  function secFeedback(root, sub) {
    root.appendChild(tabs([
      { id: 'inbox', label: 'Inbox', render: feedbackInbox },
      { id: 'canned', label: 'Canned replies', render: cannedReplies }
    ], sub, setSub));
  }
  var CANNED = null;
  function canned() { if (!CANNED) CANNED = api('GET', '/canned-replies').then(function (d) { return listOf(d).items; }, function (e) { CANNED = null; throw e; }); return CANNED; }
  function feedbackInbox(p) {
    var status = 'new';
    var t = dataTable({
      placeholder: 'Search feedback', sort: ['at', 'desc'], caption: 'Feedback', actions: csvBtn('feedback'),
      toolbar: seg([['new', 'New'], ['in_progress', 'In progress'], ['done', 'Done'], ['', 'All']], status, function (v) { status = v; t.resetPage(); t.refresh(); }, 'Status'),
      filter: function (r) { return !status || r.status === status; },
      columns: [
        { key: 'at', label: 'Received', sort: true, date: true, render: function (r) { return time(r.at); } },
        { key: 'text', label: 'Message', render: function (r) { return h('span', { class: 'lba-wrap' }, cut(r.text, 110)); } },
        { key: 'version', label: 'Version', cls: 'lba-mono', sort: true },
        { key: 'platform', label: 'Platform', sort: true },
        { key: 'lang', label: 'Lang', render: function (r) { return h('code', null, r.lang || ''); } },
        { key: 'status', label: 'Status', sort: true, render: function (r) { return statusPill(r.status); } }
      ],
      load: function () { return api('GET', '/feedback' + qs({ limit: 500 })); },
      onRow: function (r) { openFeedback(r, t); }
    });
    p.appendChild(card(null, { cls: 'flush' })).body.appendChild(t.el);
  }
  function openFeedback(r, t) {
    var w = can('moderator');
    var d = drawer('Feedback', { sub: fmtDate(r.at) + ', ' + [r.platform, r.version, r.lang].filter(Boolean).join(', ') });
    d.body.appendChild(h('blockquote', { class: 'lba-quote', lang: r.lang || 'en' }, r.text));
    d.body.appendChild(h('dl', { class: 'lba-dl' }, dlRow('Email', r.email ? h('span', { class: 'lba-mono' }, r.email) : h('span', { class: 'lba-faint' }, 'Not given, no reply possible')), dlRow('Status', statusPill(r.status))));
    var f = makeForm([
      { name: 'status', label: 'Status', type: 'select', options: [['new', 'New'], ['in_progress', 'In progress'], ['done', 'Done']], value: r.status },
      { name: 'reply', label: 'Reply', type: 'textarea', rows: 7, maxlength: 5000, value: r.reply, hint: r.email ? 'Sent to the email above when you save.' : 'Saved as a note.' }
    ], { readOnly: !w });
    d.body.appendChild(f.el);
    if (!w) { d.body.appendChild(roNote('moderator')); return; }
    var pick = selectEl([['', 'Insert a canned reply']], '', { label: 'Canned reply' });
    canned().then(function (cs) { cs.forEach(function (c) { pick.appendChild(h('option', { value: c.id }, c.title)); }); pick._c = cs; }).catch(function () {});
    pick.addEventListener('change', function () {
      var c = (pick._c || []).filter(function (x) { return String(x.id) === pick.value; })[0];
      if (c) { var ta = f.input('reply'); ta.value = (ta.value ? ta.value + '\n\n' : '') + (c.body != null ? c.body : c.text || ''); }
      pick.value = '';
    });
    d.body.insertBefore(h('div', { class: 'lba-field' }, pick), f.el.nextSibling);
    var save = btn('Save', { kind: 'primary' });
    save.addEventListener('click', function () {
      if (!f.validate()) return;
      var v = f.values();
      busy(save, api('PATCH', '/feedback/' + enc(r.id), v), 'Feedback saved').then(function () { Object.assign(r, v); t.refresh(); d.close(); }).catch(function () {});
    });
    d.foot.appendChild(h('div', { class: 'lba-lfrow' }, btn('Cancel', { onClick: d.close }), h('span', { class: 'lba-grow' }), save));
  }
  function cannedReplies(p) {
    var w = can('moderator');
    var addB = w ? btn('Add reply', { kind: 'primary', icon: 'plus' }) : null;
    var t = dataTable({
      placeholder: 'Search replies', sort: ['title', 'asc'], caption: 'Canned replies', actions: addB,
      columns: [
        { key: 'title', label: 'Title', sort: true, render: function (r) { return h('b', null, r.title); } },
        { key: 'body', label: 'Text', text: function (r) { return r.body || r.text || ''; }, render: function (r) { return h('span', { class: 'lba-wrap lba-faint' }, cut(r.body || r.text, 140)); } },
        { key: 'x', label: '', render: function (r) {
          if (!w) return null;
          var b = btn('Delete', { small: true, kind: 'danger-ghost' });
          b.addEventListener('click', function () {
            confirmDlg({ title: 'Delete "' + cut(r.title, 40) + '"?', text: 'Replies already sent are not changed.', ok: 'Delete', danger: true }).then(function (y) {
              if (y) busy(b, api('DELETE', '/canned-replies/' + enc(r.id), { id: r.id }), 'Reply deleted').then(function () { CANNED = null; t.remove(function (x) { return x.id === r.id; }); }).catch(function () {});
            });
          });
          return b;
        } }
      ],
      load: function () { CANNED = null; return canned(); }
    });
    if (addB) addB.addEventListener('click', function () {
      formModal('Add canned reply', [
        { name: 'title', label: 'Title', required: true, maxlength: 80 },
        { name: 'body', label: 'Text', type: 'textarea', required: true, rows: 7, maxlength: 10000 }
      ], function (v) { return api('POST', '/canned-replies', v).then(function () { CANNED = null; t.reload(); }); }, { ok: 'Add', okMsg: 'Reply added' });
    });
    if (!w) p.appendChild(roNote('moderator'));
    p.appendChild(card(null, { cls: 'flush' })).body.appendChild(t.el);
  }

  // ---------- Website content ----------
  function secContent(root) {
    var w = can('admin');
    var c = card('Website content', { sub: 'Served at /v1/site-content. lightbrowser.net can read it without a rebuild.' });
    root.appendChild(c);
    loadBlock(c.body, function () { return api('GET', '/site-content'); }, function (d) {
      function str(v) { return v == null ? '' : typeof v === 'string' ? v : JSON.stringify(v, null, 2); }
      var f = makeForm([
        { name: 'banner', label: 'Site banner', type: 'textarea', rows: 2, maxlength: 300, value: str(d.banner), hint: 'Short line at the top of every page. Leave empty for no banner.' },
        { name: 'trends_note', label: 'Note on the trends page', type: 'textarea', rows: 4, maxlength: 2000, value: str(d.trends_note) },
        { name: 'faq_extra', label: 'Extra FAQ entries', type: 'textarea', rows: 10, maxlength: 20000, mono: true, value: str(d.faq_extra), hint: 'Plain text. The site escapes it before it shows it.' }
      ], { readOnly: !w });
      c.body.appendChild(f.el);
      if (!w) { c.body.appendChild(roNote('admin')); return; }
      var save = btn('Save content', { kind: 'primary' });
      save.addEventListener('click', function () { if (f.validate()) busy(save, api('PUT', '/site-content', f.values()), 'Website content saved').catch(function () {}); });
      c.body.appendChild(h('div', { class: 'lba-savebar' }, save));
    }, 5);
  }

  // ---------- Server ----------
  function secServer(root) {
    var top = h('div', { class: 'lba-stack' });
    root.appendChild(top);
    var reload = function () { loadBlock(top, function () { return api('GET', '/server/status'); }, function (d) { renderServer(top, d, reload); }, 6, 'cards'); };
    reload();
    root.appendChild(logViewer());
  }
  function memKpi(m) {
    if (m == null) return kpi('Memory', 'unknown');
    if (typeof m === 'number') return kpi('Memory', m + ' MB');
    var tot = m.system_total_mb || m.total_mb;
    return kpi('Memory', (m.rss_mb || 0) + ' MB', [m.heap_used_mb != null ? 'heap ' + m.heap_used_mb + ' MB' : null, tot ? 'system ' + (m.system_free_mb != null ? m.system_free_mb + ' free of ' : '') + tot + ' MB' : null].filter(Boolean).join(', '));
  }
  function cpuKpi(c) {
    if (c == null) return kpi('CPU load', 'unknown');
    if (typeof c === 'number') return kpi('CPU', c + '%');
    var load = Array.isArray(c.load) ? c.load : c.load1 != null ? [c.load1] : [];
    var main = c.percent != null ? c.percent + '%' : load.length ? (Math.round(load[0] * 100) / 100).toString() : 'unknown';
    var sub = [load.length > 1 ? 'load ' + load.map(function (x) { return Math.round(x * 100) / 100; }).join(' / ') : null, c.cores ? c.cores + ' cores' : null, c.user_s != null ? 'user ' + dur(c.user_s) : null].filter(Boolean).join(', ');
    return kpi('CPU load', main, sub);
  }
  function renderServer(top, d, reload) {
    var db = d.db || {}, env = d.env || {}, bk = d.backups || {};
    top.appendChild(toolbar(h('span', { class: 'lba-pill ok live' }, 'Online'), h('span', { class: 'lba-faint lba-small' }, 'Checked ' + fmtDate(new Date())), h('span', { class: 'lba-grow' }), btn('Refresh', { icon: 'refresh', small: true, onClick: reload })));
    top.appendChild(h('div', { class: 'lba-kpis' },
      kpi('Uptime', typeof d.uptime === 'number' ? dur(d.uptime) : String(d.uptime || 'unknown')), memKpi(d.memory), cpuKpi(d.cpu),
      kpi('Database', (db.size_mb || 0) + ' MB'), kpi('Node', env.node || 'unknown'), kpi('Commit', String(env.commit || 'unknown').slice(0, 8), null, 'mono')));
    var rq = d.requests || {};
    var lat = card('Latency', { sub: 'Request time, p50 and p95 in milliseconds' + (rq.requests != null ? '. ' + num(rq.requests) + ' requests, ' + pct(rq.error_rate || 0, 2) + ' errors' : '') });
    if (Array.isArray(d.latency) && d.latency.length) {
      lat.body.appendChild(lineChart({
        labels: d.latency.map(function (x) { return x.t; }), xfmt: function (t) { var z = toDate(t); return z ? pad2(z.getHours()) + ':' + pad2(z.getMinutes()) : ''; },
        tipLabel: function (t) { return fmtDate(t); }, tipFmt: function (v) { return v + ' ms'; }, fmt: function (v) { return v + ''; },
        series: [{ name: 'p50', cls: 'lb', values: d.latency.map(function (x) { return x.p50 || 0; }) }, { name: 'p95', cls: 'a', values: d.latency.map(function (x) { return x.p95 || 0; }) }]
      }));
    } else if (rq.p50_ms != null) {
      lat.body.appendChild(h('div', { class: 'lba-kpis lba-kmini' }, kpi('p50', rq.p50_ms + ' ms'), kpi('p95', rq.p95_ms + ' ms'), kpi('Error rate', pct(rq.error_rate || 0, 2))));
      lat.body.appendChild(h('p', { class: 'lba-hint' }, 'The server sends current values only, no history.'));
    } else lat.body.appendChild(emptyState('The server does not send latency data yet.'));
    var bc = card('Backups');
    bc.body.appendChild(h('dl', { class: 'lba-dl' }, dlRow('Last backup', bk.last_at ? fmtDate(bk.last_at) + ' (' + ago(bk.last_at) + ')' : bk.note ? h('span', { class: 'lba-faint' }, 'Not tracked by the API') : h('span', { class: 'lba-bad' }, 'No backup recorded')), dlRow('Note', bk.note || 'none')));
    var maint = maintenanceCard(d.maintenance);
    top.appendChild(Array.isArray(d.latency) && d.latency.length ? grid('wide', lat, h('div', { class: 'lba-stack' }, maint, bc)) : grid('two', h('div', { class: 'lba-stack' }, lat, bc), maint));
    var tc = card('Tables', { cls: 'flush' });
    tc.body.appendChild(dataTable({
      search: false, sort: ['mb', 'desc'], pageSize: 10, compact: true,
      columns: [{ key: 'name', label: 'Table', sort: true, cls: 'lba-mono' }, { key: 'rows', label: 'Rows', num: true, sort: true, render: function (r) { return num(r.rows); } }, { key: 'mb', label: 'Size', num: true, sort: true, render: function (r) { return r.mb + ' MB'; } }],
      load: function () { return db.tables || []; }
    }).el);
    var mc = card('Migrations', { cls: 'flush' });
    mc.body.appendChild(dataTable({
      search: false, sort: ['file', 'desc'], pageSize: 10, compact: true,
      columns: [{ key: 'file', label: 'File', sort: true, cls: 'lba-mono' }, { key: 'applied', label: 'Applied', sort: true, render: function (r) { return r.applied ? (typeof r.applied === 'string' ? h('span', { class: 'lba-mono' }, fmtDate(r.applied)) : statusPill('done')) : pill('pending', 'bad'); } }],
      load: function () { return d.migrations || []; }
    }).el);
    top.appendChild(grid('two', tc, mc));
  }
  function maintenanceCard(m) {
    var w = can('admin');
    m = m || null;
    var c = card('Maintenance mode', { sub: 'While on, sync and login answer 503 with your message. Public status at /v1/status.' });
    var sw = h('input', { type: 'checkbox', class: 'lba-switch big', checked: !!(m && m.on), disabled: !w, id: 'mt-sw' });
    var state = h('b', null, m == null ? 'Unknown' : m.on ? 'On' : 'Off');
    var ta = h('textarea', { class: 'lba-input', rows: 3, maxLength: 300, disabled: !w, placeholder: 'We are updating the sync server. Back in about 15 minutes.', 'aria-label': 'Maintenance message' });
    ta.value = m && m.message || '';
    c.classList.toggle('danger', !!(m && m.on));
    c.body.appendChild(h('label', { class: 'lba-swrow', htmlFor: 'mt-sw' }, sw, h('span', null, 'Maintenance is ', state)));
    c.body.appendChild(h('div', { class: 'lba-field' }, h('span', { class: 'lba-flabel' }, 'Message for users'), ta));
    if (m == null) c.body.appendChild(h('p', { class: 'lba-hint' }, 'The server did not report the current state.'));
    if (!w) { c.body.appendChild(roNote('admin')); return c; }
    var apply = btn('Apply', { kind: 'primary' });
    apply.addEventListener('click', function () {
      var on = sw.checked, msg = ta.value.trim();
      if (on && !msg) { toast('Write a message for users first.', 'err'); ta.focus(); return; }
      var p = on ? confirmDlg({ title: 'Turn on maintenance?', text: 'All users lose sync and cannot sign in until you turn it off.', ok: 'Turn on', danger: true }) : Promise.resolve(true);
      p.then(function (y) {
        if (!y) { sw.checked = !!(m && m.on); return; }
        busy(apply, api('PUT', '/server/maintenance', { on: on, message: msg }), on ? 'Maintenance is on' : 'Maintenance is off').then(function () {
          m = { on: on, message: msg }; state.textContent = on ? 'On' : 'Off'; c.classList.toggle('danger', on);
        }).catch(function () {});
      });
    });
    c.body.appendChild(h('div', { class: 'lba-savebar' }, apply));
    return c;
  }
  function logViewer() {
    var q = '', level = '', limit = 200, auto = null;
    var c = card('Logs', { sub: 'Recent lines from the in memory buffer. No IPs or tokens.' });
    var search = h('input', { type: 'search', class: 'lba-input lba-search', placeholder: 'Search logs', 'aria-label': 'Search logs' });
    var lv = selectEl([['', 'All levels'], ['debug', 'Debug'], ['info', 'Info'], ['warn', 'Warn'], ['error', 'Error']], '', { label: 'Level', onChange: function (v) { level = v; load(); } });
    var lim = selectEl([[100, '100 lines'], [200, '200 lines'], [500, '500 lines'], [1000, '1000 lines']], 200, { label: 'Lines', onChange: function (v) { limit = +v; load(); } });
    var autoCb = h('input', { type: 'checkbox', class: 'lba-cb', id: 'lg-auto' });
    var out = h('div', { class: 'lba-logs', role: 'log', 'aria-live': 'off', tabindex: 0 });
    var info = h('span', { class: 'lba-faint lba-small' });
    c.body.appendChild(h('div', { class: 'lba-tbar' }, h('div', { class: 'lba-sbox' }, icon('search', 15), search), lv, lim,
      h('label', { class: 'lba-check', htmlFor: 'lg-auto' }, autoCb, h('span', null, 'Refresh every 5 s')), h('span', { class: 'lba-grow' }), info, btn('Refresh', { icon: 'refresh', small: true, onClick: function () { load(); } })));
    c.body.appendChild(out);
    search.addEventListener('input', debounce(function () { q = search.value.trim(); load(); }, 300));
    autoCb.addEventListener('change', function () { clearInterval(auto); auto = autoCb.checked ? setInterval(function () { load(true); }, 5000) : null; });
    onLeave(function () { clearInterval(auto); });
    function mark(text) {
      if (!q) return text;
      var parts = [], lower = text.toLowerCase(), ql = q.toLowerCase(), i = 0, k;
      while ((k = lower.indexOf(ql, i)) >= 0) { parts.push(text.slice(i, k), h('mark', null, text.slice(k, k + q.length))); i = k + q.length; }
      parts.push(text.slice(i));
      return parts;
    }
    function load(quiet) {
      if (!quiet) { clear(out); out.appendChild(skeleton(8, 'log')); }
      return api('GET', '/server/logs' + qs({ q: q, level: level, limit: limit })).then(function (d) {
        var items = listOf(d).items;
        var atBottom = out.scrollTop + out.clientHeight >= out.scrollHeight - 20;
        clear(out);
        info.textContent = num(items.length) + ' lines';
        if (!items.length) { out.appendChild(emptyState(q ? 'No lines match.' : 'No log lines.')); return; }
        var frag = document.createDocumentFragment();
        items.forEach(function (l) {
          if (typeof l === 'string') l = { msg: l };
          frag.appendChild(h('div', { class: 'lba-logl ' + (l.level || '') },
            h('span', { class: 'lt' }, l.at ? fmtDate(l.at).slice(11) + ':' + pad2((toDate(l.at) || new Date()).getSeconds()) : ''),
            h('span', { class: 'll' }, (l.level || '').toUpperCase()), h('span', { class: 'lm' }, mark(String(l.msg || l.message || '')))));
        });
        out.appendChild(frag);
        if (atBottom || !quiet) out.scrollTop = out.scrollHeight;
      }, function (e) { if (!quiet) { clear(out); out.appendChild(errorState(e, load)); } });
    }
    load();
    return c;
  }

  // ---------- Admins ----------
  function isMe(r) { return String(r.id) === String(S.me.id) || r.email === S.me.email; }
  function secAdmins(root) {
    var t = dataTable({
      placeholder: 'Search admins', sort: ['created_at', 'asc'], caption: 'Admins',
      columns: [
        { key: 'email', label: 'Email', sort: true, render: function (r) {
          return h('span', null, h('b', null, r.email), isMe(r) ? h('span', { class: 'lba-pill acc lba-ml' }, 'you') : null,
            r.linked_account ? h('span', { class: 'lba-pill mute lba-ml', title: 'Signs in with the Light Browser account password' }, 'linked account') : null);
        } },
        { key: 'role', label: 'Role', sort: true, value: function (r) { return -RANK[r.role]; }, render: function (r) {
          if (isMe(r)) return roleBadge(r.role);
          return selectEl([['viewer', 'Viewer'], ['moderator', 'Moderator'], ['admin', 'Admin'], ['owner', 'Owner']], r.role, { small: true, label: 'Role for ' + r.email, onChange: function (v) {
            var p = v === 'owner' ? confirmDlg({ title: 'Make ' + r.email + ' an owner?', text: 'Owners can manage every admin, including you.', ok: 'Make owner', danger: true }) : Promise.resolve(true);
            p.then(function (y) {
              if (!y) { t.refresh(); return; }
              api('PATCH', '/admins/' + enc(r.id), { role: v }).then(function () { r.role = v; toast(r.email + ' is now ' + v); }, function (e) { errToast(e); t.refresh(); });
            });
          } });
        } },
        { key: 'mfa_enrolled', label: '2FA', render: function (r) { return r.mfa_enrolled ? pill('on', 'ok') : pill('not set up', 'warn'); } },
        { key: 'created_at', label: 'Added', sort: true, date: true, render: function (r) { return dateCell(r.created_at); } },
        { key: 'last_login', label: 'Last sign in', sort: true, date: true, render: function (r) { return r.last_login ? time(r.last_login) : h('span', { class: 'lba-faint' }, 'Never'); } },
        { key: 'x', label: '', render: function (r) {
          if (isMe(r)) return null;
          var b = btn('Remove', { small: true, kind: 'danger-ghost' });
          b.addEventListener('click', function () {
            confirmDlg({ title: 'Remove ' + r.email + '?', text: 'Their sessions end now and they cannot sign in again.', ok: 'Remove admin', danger: true, typeText: r.email }).then(function (y) {
              if (y) busy(b, api('DELETE', '/admins/' + enc(r.id)), 'Admin removed').then(function () { t.remove(function (x) { return x.id === r.id; }); }).catch(function () {});
            });
          });
          return h('span', { class: 'lba-btnrow' }, b);
        } }
      ],
      load: function () { return api('GET', '/admins'); }
    });
    root.appendChild(h('p', { class: 'lba-note' }, icon('key', 14), 'Viewer reads only. Moderator manages sites, feedback and reports. Admin does everything except admins. Owner does everything.'));
    root.appendChild(card(null, { cls: 'flush' })).body.appendChild(t.el);
  }

  // ---------- shared helpers for round 2 ----------
  function ratio(x) { x = Number(x) || 0; return x > 1 ? x / 100 : x; }
  function fromPct(x) { return (Number(x) || 0) / 100; }   // backend *_pct fields are 0 to 100
  function deltaEl(p, upIsBad) {
    if (p == null || isNaN(p)) return h('span', { class: 'lba-faint' }, 'no earlier data');
    p = Number(p);
    var up = p >= 0, good = upIsBad ? !up : up;
    return h('span', { class: good ? 'lba-up' : 'lba-down' }, (up ? '+' : '') + (Math.round(p * 10) / 10) + '%');
  }
  function bytes(n) {
    n = Number(n) || 0;
    if (n >= 1073741824) return (n / 1073741824).toFixed(2) + ' GB';
    if (n >= 1048576) return (n / 1048576).toFixed(1) + ' MB';
    if (n >= 1024) return Math.round(n / 1024) + ' KB';
    return n + ' B';
  }
  function cmpVer(a, b) {
    function p(v) { var m = String(v).match(/^(\d+)\.(\d+)(?:\.(\d+))?(.*)$/); return m ? [+m[1], +m[2], +(m[3] || 0), m[4] || ''] : [-1, 0, 0, String(v)]; }
    var x = p(a), y = p(b);
    for (var i = 0; i < 3; i++) if (x[i] !== y[i]) return x[i] - y[i];
    if (x[3] === y[3]) return 0;
    if (!x[3]) return 1;
    if (!y[3]) return -1;
    return x[3] < y[3] ? -1 : 1;
  }
  function rangeSeg(opts, value, onChange) { return seg(opts.map(function (d) { return [d, d + ' days']; }), value, onChange, 'Time range'); }
  // GET /analytics/export.csv with the auth header, saved as a file
  function downloadCsv(kind, extra) {
    var params = Object.assign({ kind: kind }, extra || {});
    var path = '/analytics/export.csv' + qs(params);
    var name = 'lightbrowser-' + kind + (params.days ? '-' + params.days + 'd' : '') + (params.email ? '-with-emails' : '') + '-' + fmtDay(new Date()) + '.csv';
    if (MOCK) return api('GET', path).then(function (d) { saveFile(name, d.body, 'text/csv'); });
    return api('GET', path, undefined, { raw: true, timeout: 120000 }).then(function (r) { return r.blob(); }).then(function (b) { saveFile(name, b); });
  }
  function csvBtn(kind, opt) {
    opt = opt || {};
    var b = btn(opt.label || 'CSV', { icon: 'down', small: true, title: opt.title || 'Download as CSV' });
    b.addEventListener('click', function () { busy(b, downloadCsv(kind, opt.params ? opt.params() : null), 'CSV downloaded').catch(function () { /* toasted */ }); });
    return b;
  }
  function codeField() {
    return { name: 'code', label: 'Current code from your authenticator app', required: true, mono: true, inputmode: 'numeric', autocomplete: 'one-time-code', maxlength: 6, placeholder: '000000', pattern: /^\d{6}$/, patternMsg: 'The code has 6 digits.' };
  }
  // navigation with an optional follow up once the section has rendered
  function goTo(hash, after) {
    S.after = after || null;
    if (location.hash === hash) route(); else location.hash = hash;
  }
  // click a button marked data-act once it exists (sections load async)
  function clickAct(name) {
    return function () {
      var tries = 0;
      (function look() {
        var el = document.querySelector('[data-act="' + name + '"]');
        if (el && !el.disabled) { el.click(); return; }
        if (++tries < 30) setTimeout(look, 100);
      })();
    };
  }

  // ---------- Dashboard: this week ----------
  function weeklyCard() {
    var c = card('This week', { sub: 'Last 7 days compared with the 7 days before', actions: h('a', { href: '#analytics', class: 'lba-link' }, 'Open analytics') });
    loadBlock(c.body, function () { return api('GET', '/analytics/weekly'); }, function (w) {
      w = w || {};
      var o = w.open_reports || {}, open = (o.vuln || 0) + (o.filter || 0) + (o.feedback || 0);
      if (w.week_start) c.querySelector('.lba-csub').textContent = 'Since ' + shortDay(w.week_start) + ', compared with the 7 days before';
      var kp = h('div', { class: 'lba-kpis lba-kmini' },
        kpi('Signups', num(w.signups), deltaEl(w.signups_delta_pct)),
        kpi('Active 7 days', num(w.active_7d), deltaEl(w.active_delta_pct)),
        kpi('Crash reports', num(w.crashes), deltaEl(w.crashes_delta_pct, true)),
        kpi('Open reports', num(open), num(o.vuln) + ' security, ' + num(o.filter) + ' broken site, ' + num(o.feedback) + ' feedback'),
        kpi('Unread alerts', num(w.alerts_unread), w.alerts_unread ? h('a', { href: '#alerts', class: 'lba-link' }, 'Review') : 'All clear'));
      var gained = w.top_sites_gained || [];
      var side = h('div', { class: 'lba-wkside' }, h('h4', { class: 'lba-h4' }, 'Sites gaining most'),
        gained.length ? h('ol', { class: 'lba-mini' }, gained.slice(0, 5).map(function (s) {
          return h('li', null, h('span', { class: 'lba-host' }, h('b', null, s.host)), h('span', { class: 'lba-up' }, '+' + num(s.delta)));
        })) : emptyState('No change worth showing.'));
      c.body.appendChild(h('div', { class: 'lba-weekly' }, kp, side));
    }, 3);
    return c;
  }

  // ---------- Analytics ----------
  function secAnalytics(root) {
    var days = 90;
    var body = h('div', { class: 'lba-stack' });
    root.appendChild(toolbar(rangeSeg([30, 90, 180], days, function (v) { days = v; reload(); }), h('span', { class: 'lba-grow' }),
      h('span', { class: 'lba-faint lba-small' }, 'Aggregates only. Groups under 5 users fold into Other.'),
      csvBtn('analytics', { params: function () { return { days: days }; }, title: 'Download the daily series as CSV' })));
    root.appendChild(body);
    var reload = function () { loadBlock(body, function () { return api('GET', '/analytics/users' + qs({ days: days })); }, function (d) { renderAnalytics(body, d || {}); }, 8, 'cards'); };
    reload();
  }
  function renderAnalytics(body, d) {
    var t = d.totals || {}, series = d.series || [];
    var newDelta = t.new_prev_7d ? (t.new_7d - t.new_prev_7d) / t.new_prev_7d * 100 : null;
    body.appendChild(h('div', { class: 'lba-kpis' },
      kpi('Users', num(t.users), 'all accounts'),
      kpi('Active today', num(t.active_1d), 'DAU'),
      kpi('Active 7 days', num(t.active_7d), 'WAU'),
      kpi('Active 30 days', num(t.active_30d), t.users ? 'MAU, ' + pct(t.active_30d / t.users) + ' of all' : 'MAU'),
      kpi('Stickiness', pct(ratio(t.stickiness)), 'DAU divided by MAU'),
      kpi('New in 7 days', num(t.new_7d), [deltaEl(newDelta), ' vs ' + num(t.new_prev_7d)])));

    var c1 = card('Active users and signups', { sub: 'Accounts that synced: each day, in the last 7 days and in the last 30 days' });
    if (series.length) {
      var labels = series.map(function (x) { return x.day; });
      c1.body.appendChild(lineChart({
        labels: labels, height: 270, label: 'Daily, weekly and monthly active users',
        series: [
          { name: 'DAU', cls: 'lb', values: series.map(function (x) { return x.dau || 0; }) },
          { name: 'WAU', cls: 'a', values: series.map(function (x) { return x.wau || 0; }) },
          { name: 'MAU', cls: 'b', values: series.map(function (x) { return x.mau || 0; }) }],
        tipExtra: function (i) { return h('span', { class: 'tr' }, h('i', { class: 'sw s-ink' }), 'Signups', h('em', null, num(series[i].signups || 0))); }
      }));
      c1.body.appendChild(h('h4', { class: 'lba-h4' }, 'Signups per day'));
      c1.body.appendChild(columnChart({ labels: labels, values: series.map(function (x) { return x.signups || 0; }), cls: 'ink', name: 'Signups', height: 130, label: 'Signups per day' }));
    } else c1.body.appendChild(emptyState('No days in this range.'));
    body.appendChild(c1);

    var lc = d.lifecycle || [];
    var c2 = card('Lifecycle', { sub: 'Active accounts per week by type. Dormant accounts were active the week before but not this week.' });
    c2.body.appendChild(lc.length ? stackChart({
      labels: lc.map(function (x) { return x.week; }), label: 'Weekly lifecycle of active accounts',
      pos: [{ name: 'New', cls: 'lb', values: lc.map(function (x) { return x.new || 0; }) },
        { name: 'Returning', cls: 'a', values: lc.map(function (x) { return x.returning || 0; }) },
        { name: 'Resurrected', cls: 'b', values: lc.map(function (x) { return x.resurrected || 0; }) }],
      neg: { name: 'Dormant', cls: 'ink', values: lc.map(function (x) { return x.dormant || 0; }) }
    }) : emptyState('Not enough weeks yet.'));
    var eng = d.engagement || [];
    var c3 = card('Engagement', { sub: 'Accounts by number of active days in the last 30 days' });
    c3.body.appendChild(eng.length ? columnChart({
      labels: eng.map(function (x) { return x.bucket; }), values: eng.map(function (x) { return x.users || 0; }), cls: 'lb', name: 'Accounts', height: 230, label: 'Accounts by active days',
      xfmt: function (l) { return /day/.test(l) ? '1 day' : l + ' days'; }, tipLabel: function (l) { return (/day/.test(l) ? '1 day' : l + ' days') + ' active'; }
    }) : emptyState());
    body.appendChild(grid('two', c2, c3));

    var c4 = card('Retention by signup week', { sub: 'Share of each weekly signup cohort that synced again in week 0, 1, 2 and later', cls: 'flush' });
    c4.body.appendChild((d.cohorts || []).length ? cohortTable(d.cohorts) : emptyState('Not enough signups yet.'));
    body.appendChild(c4);

    var act = d.activation || {}, ch = d.churn || {};
    var c5 = card('Activation and churn');
    c5.body.appendChild(h('div', { class: 'lba-kpis lba-kmini' },
      kpi('Activation', pct(fromPct(act.pct)), num(act.synced_day1) + ' of ' + num(act.signed_up_30d) + ' synced by day 2'),
      kpi('Churn', pct(fromPct(ch.pct)), num(ch.active_prev_30d_now_inactive) + ' went quiet')));
    c5.body.appendChild(h('dl', { class: 'lba-dl lba-dlsm' },
      dlRow('Activation', 'Signups in the last 30 days that synced on the signup day or the day after.'),
      dlRow('Churn', 'Accounts active in the 30 days before that had no activity in the last 30 days.')));
    var c6 = card('Devices per account', { sub: 'Active sessions per account' });
    c6.body.appendChild(barChart({ items: (d.devices_per_user || []).map(function (x) { return { label: x.devices + (x.devices === '1' ? ' device' : ' devices'), value: x.users }; }), cls: 'lb', label: 'Accounts by device count', unit: 'Accounts' }));
    var c7 = card('Platforms', { sub: 'Accounts by operating system' });
    c7.body.appendChild(barChart({ items: (d.platforms || []).map(function (x) { return { label: x.platform, value: x.users }; }), cls: 'lb', label: 'Accounts by platform', unit: 'Accounts' }));
    body.appendChild(grid('three', c5, c6, c7));
    var c8 = card('Versions', { sub: 'Accounts by browser version' });
    c8.body.appendChild(barChart({ items: (d.versions || []).map(function (x) { return { label: x.version, value: x.users }; }), cls: 'lb', label: 'Accounts by version', unit: 'Accounts', labelW: 110 }));
    var c9 = card('Signup countries', { sub: 'Signups in the last 90 days. Counted at signup, never stored on the account.' });
    c9.body.appendChild(barChart({ items: (d.countries || []).map(function (x) { var cc = String(x.cc || ''); return { label: cc.toLowerCase() === 'other' ? 'Other' : (countryName(cc.toUpperCase()) || cc), value: x.signups }; }), cls: 'lb', label: 'Signups by country', unit: 'Signups', labelW: 120, max: 12 }));
    body.appendChild(grid('two', c8, c9));
  }
  // cohort retention as a heat table: one hue, darker means more retained
  function cohortTable(cohorts) {
    var maxW = 0;
    cohorts.forEach(function (c) { maxW = Math.max(maxW, (c.retention || []).length); });
    var head = [h('th', { scope: 'col' }, 'Signup week'), h('th', { class: 'num', scope: 'col' }, 'Signups')];
    for (var k = 0; k < maxW; k++) head.push(h('th', { class: 'num', scope: 'col', title: 'Week ' + k + ' after signup' }, 'W' + k));
    var rows = cohorts.map(function (c) {
      var r = c.retention || [], scale = 100;
      var tds = [h('th', { scope: 'row', class: 'lba-mono' }, shortDay(c.week)), h('td', { class: 'num' }, num(c.size))];
      for (var j = 0; j < maxW; j++) {
        var v = r[j];
        if (v == null) { tds.push(h('td', { class: 'lba-hc none', 'aria-label': 'Not yet' })); continue; }
        var p = v / scale, a = 0.07 + 0.93 * Math.min(1, p / 0.6);
        var fill = h('i', { 'aria-hidden': 'true' });
        fill.style.opacity = a.toFixed(2);
        var td = h('td', { class: 'lba-hc' + (a > 0.7 ? ' on' : ''), tabindex: 0, title: 'Week of ' + shortDay(c.week) + ', week ' + j + ': ' + pct(p) + ' of ' + num(c.size) + ' signups' }, fill, h('span', null, pct(p, 0)));
        tds.push(td);
      }
      return h('tr', null, tds);
    });
    return h('div', { class: 'lba-twrap' }, h('table', { class: 'lba-t compact lba-cohort' }, h('caption', { class: 'lba-sr' }, 'Weekly retention by signup cohort'), h('thead', null, h('tr', null, head)), h('tbody', null, rows)));
  }

  // ---------- Releases: adoption ----------
  function releaseHealth(p) {
    var days = 90, body = h('div', { class: 'lba-stack' });
    p.appendChild(toolbar(rangeSeg([30, 90, 180], days, function (v) { days = v; reload(); }), h('span', { class: 'lba-grow' }), h('span', { class: 'lba-faint lba-small' }, 'Devices that synced, counted once per day')));
    p.appendChild(body);
    var reload = function () { loadBlock(body, function () { return api('GET', '/analytics/releases' + qs({ days: days })); }, function (d) { renderReleaseHealth(body, d || {}); }, 6, 'cards'); };
    reload();
  }
  function renderReleaseHealth(body, d) {
    var vers = d.versions || [], adop = d.adoption || [];
    var dev7 = vers.reduce(function (s, x) { return s + (x.devices_7d || 0); }, 0);
    var uniq = {};
    vers.forEach(function (x) { uniq[x.version] = 1; });
    body.appendChild(h('div', { class: 'lba-kpis' },
      kpi('Latest version', d.latest || 'unknown', null, 'mono'),
      kpi('On latest', pct(fromPct(d.on_latest_pct)), 'of devices active in 7 days'),
      kpi('Devices 7 days', num(dev7)),
      kpi('Versions in use', num(Object.keys(uniq).length))));
    // pivot day x version, newest three versions get the categorical slots, the rest is Other
    var dayIdx = {}, daysL = [], byVer = {};
    adop.forEach(function (a) {
      if (dayIdx[a.day] == null) { dayIdx[a.day] = daysL.length; daysL.push(a.day); }
      byVer[a.version] = byVer[a.version] || {};
      byVer[a.version][a.day] = (byVer[a.version][a.day] || 0) + (a.devices || 0);
    });
    daysL.sort();
    var totals = daysL.map(function (dd) { return Object.keys(byVer).reduce(function (s, v) { return s + (byVer[v][dd] || 0); }, 0); });
    // the three versions with the biggest share over the last 7 days get the slots, ordered newest first so colours stay put
    var recent = {}, from = Math.max(0, daysL.length - 7);
    Object.keys(byVer).forEach(function (v) { if (v === 'other') return; recent[v] = 0; for (var i = from; i < daysL.length; i++) recent[v] += totals[i] ? (byVer[v][daysL[i]] || 0) / totals[i] : 0; });
    var top3 = Object.keys(recent).sort(function (a, b) { return recent[b] - recent[a]; }).slice(0, 3).sort(function (a, b) { return cmpVer(b, a); }), cls = ['lb', 'a', 'b'];
    function share(v, i, dd) { return totals[i] ? Math.round(v / totals[i] * 1000) / 10 : 0; }
    var series = top3.map(function (v, k) { return { name: v, cls: cls[k], values: daysL.map(function (dd, i) { return share(byVer[v][dd] || 0, i); }) }; });
    series.push({ name: 'Other', cls: 'ink', values: daysL.map(function (dd, i) { var o = totals[i]; top3.forEach(function (v) { o -= byVer[v][dd] || 0; }); return share(o, i); }) });
    var c1 = card('Adoption', { sub: 'Share of devices per day. The three biggest versions of the last 7 days, the rest as Other.' });
    c1.body.appendChild(daysL.length ? lineChart({ labels: daysL, series: series, height: 260, label: 'Version adoption over time', fmt: function (v) { return v + '%'; }, tipFmt: function (v) { return v + '%'; },
      tipExtra: function (i) { return h('span', { class: 'tr' }, 'Devices', h('em', null, num(totals[i]))); } }) : emptyState('No version data yet.'));
    body.appendChild(c1);
    var c2 = card('Versions', { cls: 'flush', sub: 'Devices by version and platform' });
    c2.body.appendChild(dataTable({
      placeholder: 'Search versions', sort: ['devices_7d', 'desc'], compact: true, pageSize: 25, caption: 'Versions',
      columns: [
        { key: 'version', label: 'Version', sort: true, value: function (r) { return r.version; }, render: function (r) { return h('span', null, h('b', { class: 'lba-mono' }, r.version), r.version === d.latest ? h('span', { class: 'lba-pill ok lba-ml' }, 'latest') : null); } },
        { key: 'platform', label: 'Platform', sort: true },
        { key: 'devices_7d', label: 'Devices 7 days', num: true, sort: true, render: function (r) { return num(r.devices_7d); } },
        { key: 'share', label: 'Share', num: true, sort: true, value: function (r) { return r.devices_7d || 0; }, render: function (r) { return dev7 ? pct((r.devices_7d || 0) / dev7) : '0%'; } },
        { key: 'devices_30d', label: 'Devices 30 days', num: true, sort: true, render: function (r) { return num(r.devices_30d); } },
        { key: 'first_seen', label: 'First seen', sort: true, date: true, render: function (r) { return h('span', { class: 'lba-mono' }, fmtDay(r.first_seen)); } }
      ],
      load: function () { return vers; }
    }).el);
    body.appendChild(c2);
  }

  // ---------- Crashes ----------
  function secCrashes(root) {
    var days = 30, version = '', known = {};
    var verSel = selectEl([['', 'All versions']], '', { label: 'Version', onChange: function (v) { version = v; reload(); } });
    root.appendChild(toolbar(rangeSeg([7, 30, 90], days, function (v) { days = v; reload(); }), verSel, h('span', { class: 'lba-grow' }),
      csvBtn('crashes', { params: function () { return { days: days, version: version }; }, title: 'Download crash counts as CSV' })));
    root.appendChild(h('p', { class: 'lba-note' }, icon('lock', 14), 'Opt in reports only. They carry version, platform, kind and a code signature, never URLs, page titles, file paths or IDs.'));
    var body = h('div', { class: 'lba-stack' });
    root.appendChild(body);
    var reload = function () {
      loadBlock(body, function () { return api('GET', '/crashes' + qs({ days: days, version: version })); }, function (d) {
        d = d || {};
        (d.by_version || []).forEach(function (x) { if (!known[x.version]) { known[x.version] = 1; verSel.appendChild(h('option', { value: x.version }, x.version)); } });
        renderCrashes(body, d, days);
      }, 6, 'cards');
    };
    reload();
  }
  function renderCrashes(body, d, days) {
    var byDay = d.by_day || [], byVer = d.by_version || [], top = d.top || [];
    var total = byDay.reduce(function (s, x) { return s + (x.n || 0); }, 0);
    var worst = byVer.filter(function (x) { return (x.devices_7d || 0) >= 20; }).sort(function (a, b) { return (b.rate_per_1k || 0) - (a.rate_per_1k || 0); })[0];
    body.appendChild(h('div', { class: 'lba-kpis' },
      kpi('Crash reports', num(total), 'in ' + days + ' days'),
      kpi('Per day', String(byDay.length ? Math.round(total / byDay.length * 10) / 10 : 0), 'average'),
      kpi('Highest rate', worst ? (worst.rate_per_1k || 0) + ' per 1k' : 'none', worst ? worst.version + ' on ' + worst.platform : 'versions with 20 or more devices'),
      kpi('Signatures', num(top.length), 'distinct crash points')));
    var c1 = card('Crash reports per day');
    c1.body.appendChild(byDay.length ? columnChart({ labels: byDay.map(function (x) { return x.day; }), values: byDay.map(function (x) { return x.n || 0; }), cls: 'lb', name: 'Crash reports', height: 190, label: 'Crash reports per day' }) : emptyState('No crash reports in this range.'));
    var rates = byVer.map(function (x) { return x.rate_per_1k || 0; }).sort(function (a, b) { return a - b; });
    var median = rates.length ? rates[Math.floor(rates.length / 2)] : 0;
    var c2 = card('By version', { cls: 'flush', sub: 'Rate is crash reports in the last 7 days per 1,000 devices. Marked when twice the median or more.' });
    c2.body.appendChild(dataTable({
      search: false, sort: ['rate_per_1k', 'desc'], compact: true, pageSize: 10, caption: 'Crashes by version', empty: 'No crashes.',
      columns: [
        { key: 'version', label: 'Version', sort: true, render: function (r) { return h('b', { class: 'lba-mono' }, r.version); } },
        { key: 'platform', label: 'Platform', sort: true },
        { key: 'n', label: 'Reports', num: true, sort: true, render: function (r) { return num(r.n); } },
        { key: 'devices_7d', label: 'Devices', num: true, sort: true, render: function (r) { return num(r.devices_7d); } },
        { key: 'rate_per_1k', label: 'Per 1k', num: true, sort: true, render: function (r) { var v = r.rate_per_1k || 0, hi = median > 0 && v >= 2 * median; return h('span', { class: hi ? 'lba-bad' : '', title: hi ? 'Twice the median rate or more' : null }, String(v), hi ? ' high' : ''); } }
      ],
      load: function () { return byVer; }
    }).el);
    body.appendChild(c1);
    body.appendChild(c2);
    var c3 = card('Top signatures', { cls: 'flush', sub: 'Where the browser crashed, grouped by code location' });
    c3.body.appendChild(dataTable({
      placeholder: 'Search signatures', sort: ['n', 'desc'], compact: true, pageSize: 10, caption: 'Top crash signatures', empty: 'No crashes.',
      columns: [
        { key: 'signature', label: 'Signature', sort: true, render: function (r) { return h('code', { class: 'lba-wrap lba-sig' }, r.signature); } },
        { key: 'kind', label: 'Kind', sort: true, render: function (r) { return pill(r.kind || 'unknown', 'mute'); } },
        { key: 'n', label: 'Reports', num: true, sort: true, render: function (r) { return num(r.n); } },
        { key: 'versions', label: 'Versions', text: function (r) { return (r.versions || []).join(', '); }, render: function (r) { return h('span', { class: 'lba-mono lba-small' }, cut((r.versions || []).join(', '), 40)); } },
        { key: 'first_seen', label: 'First seen', sort: true, date: true, render: function (r) { return h('span', { class: 'lba-mono' }, fmtDay(r.first_seen)); } },
        { key: 'last_seen', label: 'Last seen', sort: true, date: true, render: function (r) { return time(r.last_seen); } }
      ],
      load: function () { return top; }
    }).el);
    body.appendChild(c3);
  }

  // ---------- Feature flags ----------
  var FLAG_PLATFORMS = [['windows', 'Windows'], ['linux', 'Linux']];
  function flagPlatforms(r) { return Array.isArray(r.platforms) ? r.platforms : String(r.platforms || '').split(',').map(function (x) { return x.trim(); }).filter(Boolean); }
  function secFlags(root) {
    var w = can('admin');
    var addB = w ? btn('New flag', { kind: 'primary', icon: 'plus' }) : null;
    if (addB) addB.dataset.act = 'new-flag';
    var t = dataTable({
      placeholder: 'Search flags', sort: ['key', 'asc'], caption: 'Feature flags', actions: addB,
      columns: [
        { key: 'key', label: 'Key', sort: true, render: function (r) { return h('code', null, r.key); } },
        { key: 'description', label: 'Description', render: function (r) { return h('span', { class: 'lba-wrap' }, r.description || ''); } },
        { key: 'enabled', label: 'On', sort: true, value: function (r) { return r.enabled ? 1 : 0; }, render: function (r) { return flagToggle(r, w); } },
        { key: 'percent', label: 'Rollout', num: true, sort: true, render: function (r) { return rolloutCell(r.percent); } },
        { key: 'min_version', label: 'From version', render: function (r) { return r.min_version ? h('span', { class: 'lba-mono' }, r.min_version) : h('span', { class: 'lba-faint' }, 'any'); } },
        { key: 'platforms', label: 'Platforms', text: function (r) { return flagPlatforms(r).join(' '); }, render: function (r) { var p = flagPlatforms(r); return p.length ? h('span', { class: 'lba-btnrow' }, p.map(function (x) { return pill(x, 'mute'); })) : h('span', { class: 'lba-faint' }, 'all'); } },
        { key: 'updated_at', label: 'Updated', sort: true, date: true, render: function (r) { return r.updated_at ? h('span', { title: r.updated_by ? 'By ' + r.updated_by : '' }, time(r.updated_at)) : h('span', { class: 'lba-faint' }, 'Never'); } }
      ],
      load: function () { return api('GET', '/flags'); },
      onRow: w ? function (r) { editFlag(r, t); } : null
    });
    if (addB) addB.addEventListener('click', function () { editFlag(null, t); });
    root.appendChild(h('p', { class: 'lba-note' }, icon('info', 14), 'Served at /v1/flags. Each install keeps a random bucket from 0 to 99 on the device. A flag is on when it is enabled, the version and platform match, and the bucket is below the rollout percent.'));
    if (!w) root.appendChild(roNote('admin'));
    root.appendChild(card(null, { cls: 'flush' })).body.appendChild(t.el);
  }
  function rolloutCell(p) {
    p = Math.max(0, Math.min(100, Number(p) || 0));
    var fill = h('i');
    fill.style.width = p + '%';
    return h('span', { class: 'lba-roll' }, h('span', { class: 'lba-rollbar', 'aria-hidden': 'true' }, fill), h('span', null, p + '%'));
  }
  function flagToggle(r, w) {
    var cb = h('input', { type: 'checkbox', class: 'lba-switch', checked: !!r.enabled, disabled: !w, 'aria-label': 'Enable ' + r.key });
    cb.addEventListener('change', function () {
      var v = cb.checked; cb.disabled = true;
      api('PATCH', '/flags/' + enc(r.key), { enabled: v }).then(function () { r.enabled = v; toast(r.key + (v ? ' is on' : ' is off')); }, function (e) { cb.checked = !v; errToast(e); }).finally(function () { cb.disabled = false; });
    });
    return cb;
  }
  function editFlag(r, t) {
    var isNew = !r, plats = r ? flagPlatforms(r) : [];
    var fields = [
      { name: 'key', label: 'Key', required: true, mono: true, value: r && r.key, disabled: !isNew, placeholder: 'vertical_tabs', pattern: /^[a-z][a-z0-9_.-]{1,63}$/, patternMsg: 'Start with a letter, then 1 to 63 lowercase letters, digits, _ . or -.', full: true },
      { name: 'description', label: 'Description', maxlength: 255, value: r && r.description, full: true, placeholder: 'What the flag turns on' },
      { name: 'percent', label: 'Rollout percent', type: 'number', required: true, min: 0, max: 100, step: 1, value: r ? r.percent : 0 },
      { name: 'min_version', label: 'From version', mono: true, value: r && r.min_version, placeholder: 'Any', validate: function (v) { return v && !RX.version.test(v) ? 'Use a version like 1.4.2.' : ''; } },
      { name: 'enabled', label: 'Enabled', type: 'checkbox', value: r ? !!r.enabled : false, hint: 'Off means off for everyone.' }
    ];
    FLAG_PLATFORMS.forEach(function (p) { fields.push({ name: 'p_' + p[0], label: p[1], type: 'checkbox', value: plats.indexOf(p[0]) >= 0, hint: p[0] === 'windows' ? 'Leave both empty for all platforms.' : null }); });
    var fm = formModal(isNew ? 'New feature flag' : 'Edit ' + r.key, fields, function (v) {
      var out = { description: v.description, enabled: v.enabled, percent: v.percent, min_version: v.min_version || '', platforms: FLAG_PLATFORMS.filter(function (p) { return v['p_' + p[0]]; }).map(function (p) { return p[0]; }).join(',') };
      if (isNew) out.key = v.key;
      return (isNew ? api('POST', '/flags', out) : api('PATCH', '/flags/' + enc(r.key), out)).then(function () { t.reload(); });
    }, { cols: true, wide: true, okMsg: isNew ? 'Flag created' : 'Flag saved', extra: function (f) {
      var num0 = f.input('percent');
      var range = h('input', { type: 'range', class: 'lba-range', min: 0, max: 100, step: 1, value: num0.value || 0, 'aria-label': 'Rollout percent slider' });
      range.addEventListener('input', function () { num0.value = range.value; });
      num0.addEventListener('input', function () { range.value = num0.value; });
      num0.parentNode.insertBefore(h('div', { class: 'lba-rangerow' }, range), num0.nextSibling);
      return document.createTextNode('');
    } });
    if (!isNew) {
      var del = btn('Delete', { kind: 'danger-ghost' });
      del.classList.add('left');
      del.addEventListener('click', function () {
        confirmDlg({ title: 'Delete ' + r.key + '?', text: 'Browsers treat a missing flag as off at their next check.', ok: 'Delete flag', danger: true, typeText: r.key }).then(function (y) {
          if (y) busy(del, api('DELETE', '/flags/' + enc(r.key)), 'Flag deleted').then(function () { fm.modal.close(); t.reload(); }).catch(function () {});
        });
      });
      fm.modal.foot.insertBefore(del, fm.modal.foot.firstChild);
    }
  }

  // ---------- Alerts ----------
  var ALERT_KINDS = [['admin_login_failed_burst', 'Many failed admin sign ins'], ['admin_new_ip', 'Admin sign in from a new network'], ['recovery_code_used', 'Recovery code used'],
    ['passkey_added', 'Passkey added'], ['maintenance_changed', 'Maintenance mode changed'], ['server_started', 'Server started'], ['error_burst', 'Burst of server errors'],
    ['crash_spike', 'Crash spike on a version'], ['signup_spike', 'Signup spike'], ['filters_published', 'Filters published']];
  var SEV_KIND = { critical: 'bad', warning: 'warn', info: 'mute' };
  function sevPill(s) { return pill(s || 'info', SEV_KIND[s] || 'mute'); }
  function secAlerts(root) {
    var show = 'unread';
    var allB = btn('Mark all read', { icon: 'check', small: true });
    var t = dataTable({
      placeholder: 'Search alerts', sort: ['at', 'desc'], caption: 'Alerts', actions: allB, empty: show === 'unread' ? 'No unread alerts.' : 'No alerts.',
      toolbar: seg([['unread', 'Unread'], ['all', 'All']], show, function (v) { show = v; t.resetPage(); t.reload(); }, 'Show'),
      rowClass: function (r) { return r.read ? '' : 'lba-unread'; },
      columns: [
        { key: 'at', label: 'Time', sort: true, date: true, render: function (r) { return dateCell(r.at); } },
        { key: 'severity', label: 'Severity', sort: true, value: function (r) { return ['info', 'warning', 'critical'].indexOf(r.severity); }, render: function (r) { return sevPill(r.severity); } },
        { key: 'title', label: 'Alert', text: function (r) { return r.title + ' ' + (r.detail || ''); }, render: function (r) { return h('span', { class: 'lba-host lba-wrap' }, h('b', null, r.title), r.detail ? h('span', null, r.detail) : null); } },
        { key: 'kind', label: 'Kind', sort: true, render: function (r) { return h('code', null, r.kind); } },
        { key: 'x', label: '', render: function (r) {
          if (r.read) return h('span', { class: 'lba-faint lba-small' }, 'Read');
          return btn('Mark read', { small: true, onClick: function (e) {
            busy(e.currentTarget, api('POST', '/alerts/read', { ids: [r.id] })).then(function () { r.read = true; t.refresh(); refreshBell(); }).catch(function () {});
          } });
        } }
      ],
      load: function () { return api('GET', '/alerts' + qs({ unread: show === 'unread' ? 1 : '', limit: 500 })); }
    });
    allB.addEventListener('click', function () { busy(allB, api('POST', '/alerts/read', { all: true }), 'All alerts marked read').then(function () { t.reload(); refreshBell(); }).catch(function () {}); });
    root.appendChild(h('p', { class: 'lba-note' }, icon('info', 14), 'The server checks every minute for failed sign ins, error and crash bursts, signup spikes and admin changes. Alerts never go out by email.'));
    root.appendChild(card(null, { cls: 'flush' })).body.appendChild(t.el);
    root.appendChild(alertSettingsCard());
  }
  function alertSettingsCard() {
    var w = can('admin');
    var c = card('Alert settings', { sub: 'Muted kinds do not raise the badge and are not sent to Telegram' });
    loadBlock(c.body, function () { return api('GET', '/alerts/settings'); }, function (d) {
      d = d || {};
      var muted = d.muted_kinds || [], boxes = {};
      var gridEl = h('div', { class: 'lba-checkgrid' }, ALERT_KINDS.map(function (k) {
        var cb = h('input', { type: 'checkbox', class: 'lba-cb', checked: muted.indexOf(k[0]) >= 0, disabled: !w, id: 'mute-' + k[0] });
        boxes[k[0]] = cb;
        return h('label', { class: 'lba-check', htmlFor: 'mute-' + k[0] }, cb, h('span', null, k[1], ' ', h('code', { class: 'lba-faint' }, k[0])));
      }));
      c.body.appendChild(h('span', { class: 'lba-flabel' }, 'Mute these kinds'));
      c.body.appendChild(gridEl);
      c.body.appendChild(h('dl', { class: 'lba-dl lba-mt' }, dlRow('Telegram', d.telegram_configured ? pill('configured', 'ok') : h('span', { class: 'lba-faint' }, 'Not set up. Set ALERT_TELEGRAM_BOT_TOKEN and ALERT_TELEGRAM_CHAT_ID on the server for warning and critical alerts.'))));
      if (!w) { c.body.appendChild(roNote('admin')); return; }
      var save = btn('Save settings', { kind: 'primary' });
      save.addEventListener('click', function () {
        var out = Object.keys(boxes).filter(function (k) { return boxes[k].checked; });
        busy(save, api('PUT', '/alerts/settings', { muted_kinds: out }), 'Alert settings saved').then(function () { refreshBell(); }).catch(function () {});
      });
      c.body.appendChild(h('div', { class: 'lba-savebar' }, save));
    }, 4);
    return c;
  }
  // top bar bell with unread badge and a dropdown
  function bellButton() {
    var badge = h('span', { class: 'lba-badge', hidden: true });
    var b = h('button', { type: 'button', class: 'lba-bell', 'aria-label': 'Alerts', 'aria-haspopup': 'dialog', 'aria-expanded': 'false', title: 'Alerts' }, icon('bell', 18), badge);
    S.bell = { btn: b, badge: badge, pop: null };
    b.addEventListener('click', function () { if (S.bell.pop) closeBell(); else openBell(); });
    return h('div', { class: 'lba-bellwrap' }, b);
  }
  function setBadge(n) {
    if (!S.bell) return;
    n = Number(n) || 0;
    S.bell.badge.hidden = !n;
    S.bell.badge.textContent = n > 99 ? '99+' : String(n);
    S.bell.btn.setAttribute('aria-label', n ? 'Alerts, ' + n + ' unread' : 'Alerts');
  }
  function refreshBell() {
    if (!S.me || !S.bell) return Promise.resolve();
    return api('GET', '/alerts' + qs({ unread: 1, limit: 8 })).then(function (d) { setBadge(d && d.unread != null ? d.unread : listOf(d).items.length); return d; }, function () { /* the bell stays quiet on errors */ });
  }
  function openBell() {
    var B = S.bell; if (!B) return;
    var pop = h('div', { class: 'lba-bellpop', role: 'dialog', 'aria-label': 'Unread alerts' });
    B.pop = pop; B.btn.setAttribute('aria-expanded', 'true');
    var list = h('div', { class: 'lba-belllist' }, skeleton(3));
    var markAll = btn('Mark all read', { small: true, icon: 'check' });
    var openAll = h('a', { href: '#alerts', class: 'lba-link' }, 'Open all alerts');
    openAll.addEventListener('click', closeBell);
    pop.appendChild(h('div', { class: 'lba-bellhead' }, h('b', null, 'Unread alerts'), h('span', { class: 'lba-grow' }), markAll));
    pop.appendChild(list);
    pop.appendChild(h('div', { class: 'lba-bellfoot' }, openAll));
    B.btn.parentNode.appendChild(pop);
    function none() { clear(list); list.appendChild(emptyState('No unread alerts.')); }
    function draw(d) {
      clear(list);
      var items = listOf(d).items;
      setBadge(d && d.unread != null ? d.unread : items.length);
      if (!items.length) { none(); return; }
      items.forEach(function (a) {
        var mr = h('button', { type: 'button', class: 'lba-x', 'aria-label': 'Mark read: ' + a.title, title: 'Mark read' }, icon('check', 14));
        var row = h('div', { class: 'lba-bellitem ' + (a.severity || 'info') }, icon(a.severity === 'info' ? 'info' : 'alert', 15),
          h('div', { class: 'lba-bellt' }, h('b', null, a.title), a.detail ? h('span', null, cut(a.detail, 140)) : null, h('span', { class: 'lba-faint lba-small' }, time(a.at))), mr);
        mr.addEventListener('click', function () {
          api('POST', '/alerts/read', { ids: [a.id] }).then(function () { row.remove(); refreshBell(); if (!list.querySelector('.lba-bellitem')) none(); }, errToast);
        });
        list.appendChild(row);
      });
    }
    api('GET', '/alerts' + qs({ unread: 1, limit: 8 })).then(draw, function (e) { clear(list); list.appendChild(errorState(e)); });
    markAll.addEventListener('click', function () { busy(markAll, api('POST', '/alerts/read', { all: true })).then(function () { draw({ items: [], unread: 0 }); }).catch(function () {}); });
    B.out = function (e) { if (!pop.contains(e.target) && !B.btn.contains(e.target)) closeBell(); };
    B.key = function (e) { if (e.key === 'Escape' && !S.layers.length) { e.preventDefault(); closeBell(); B.btn.focus(); } };
    setTimeout(function () { document.addEventListener('mousedown', B.out); }, 0);
    document.addEventListener('keydown', B.key);
    setTimeout(function () { markAll.focus(); }, 20);
  }
  function closeBell() {
    var B = S.bell; if (!B || !B.pop) return;
    B.pop.remove(); B.pop = null; B.btn.setAttribute('aria-expanded', 'false');
    document.removeEventListener('mousedown', B.out); document.removeEventListener('keydown', B.key);
  }

  // ---------- Command palette (Ctrl+K) ----------
  function paletteBase() {
    var out = [];
    SECTIONS.forEach(function (s) {
      if (s.min && !can(s.min)) return;
      out.push({ group: 'Section', icon: s.icon, label: s.label, keys: s.id + ' ' + s.group, run: function () { goTo('#' + s.id); } });
    });
    function act(label, ic, run, keys) { out.push({ group: 'Action', icon: ic, label: label, keys: keys || '', run: run }); }
    if (can('admin')) {
      act('Turn maintenance mode on or off', 'server', toggleMaintenance, 'toggle maintenance 503');
      act('New announcement', 'mega', function () { goTo('#announcements', clickAct('new-announcement')); }, 'create banner');
      act('New feature flag', 'flag', function () { goTo('#flags', clickAct('new-flag')); }, 'create rollout');
      act('Download users as CSV', 'down', function () { downloadCsv('users').then(function () { toast('CSV downloaded'); }, errToast); }, 'export');
    }
    if (can('owner')) act('Make a backup now', 'db', function () { goTo('#backups', clickAct('backup-now')); }, 'database dump');
    act('Mark all alerts read', 'check', function () { api('POST', '/alerts/read', { all: true }).then(function () { toast('All alerts marked read'); refreshBell(); }, errToast); }, 'bell notifications');
    act('Generate recovery codes', 'key', function () { goTo('#account', clickAct('recovery-codes')); }, 'account security 2fa');
    act('Add a passkey', 'lock', function () { goTo('#account', clickAct('add-passkey')); }, 'account security webauthn');
    act('Sign out other sessions', 'out', function () { goTo('#account', clickAct('revoke-others')); }, 'account');
    act('Switch light or dark theme', 'sun', toggleTheme, 'dark mode');
    act('Sign out', 'out', function () { signOut('You are signed out.'); }, 'logout');
    return out;
  }
  function openPalette() {
    if (!S.me) return;
    if (S.palette) { S.palette.close(); return; }
    var m = modal('Command palette');
    S.palette = m;
    m.panel.classList.add('lba-cmdk');
    m.head.hidden = true;
    var input = h('input', { class: 'lba-input lba-search lba-cmdin', type: 'text', role: 'combobox', 'aria-expanded': 'true', 'aria-controls': 'lba-cmdlist', 'aria-autocomplete': 'list',
      'aria-label': 'Search sections, actions and users', placeholder: 'Go to a section, run an action or find a user by email', autocomplete: 'off', spellcheck: false });
    var list = h('ul', { class: 'lba-cmdlist', id: 'lba-cmdlist', role: 'listbox', 'aria-label': 'Results' });
    var status = h('p', { class: 'lba-cmdhint', 'aria-live': 'polite' });
    m.body.appendChild(h('div', { class: 'lba-sbox lba-cmdbox' }, icon('search', 16), input));
    m.body.appendChild(list);
    m.body.appendChild(status);
    var base = paletteBase(), items = [], users = [], cur = 0, seq = 0, searching = false;
    function render() {
      var q = input.value.trim().toLowerCase(), words = q.split(/\s+/).filter(Boolean);
      items = base.filter(function (it) { var s = (it.label + ' ' + it.keys + ' ' + it.group).toLowerCase(); return words.every(function (w) { return s.indexOf(w) >= 0; }); }).concat(users);
      if (cur >= items.length) cur = Math.max(0, items.length - 1);
      clear(list);
      items.forEach(function (it, i) {
        var li = h('li', { id: 'lba-cmd-' + i, role: 'option', class: 'lba-cmdopt', 'aria-selected': 'false' }, icon(it.icon || 'info', 15), h('span', { class: 'lba-cmdl' }, it.label), h('span', { class: 'lba-cmdg' }, it.group));
        li.addEventListener('mousemove', function () { if (cur !== i) { cur = i; mark(); } });
        li.addEventListener('click', function () { run(i); });
        list.appendChild(li);
      });
      status.textContent = items.length ? (searching ? 'Searching users. ' : '') + items.length + (items.length === 1 ? ' result. ' : ' results. ') + 'Arrows move, Enter opens, Esc closes.'
        : searching ? 'Searching users.' : q.length >= 3 ? 'No matches. Users are found by email.' : 'No matches.';
      mark();
    }
    function mark() {
      Array.prototype.forEach.call(list.children, function (li, i) { li.setAttribute('aria-selected', i === cur ? 'true' : 'false'); });
      var el = list.children[cur];
      if (el) { input.setAttribute('aria-activedescendant', el.id); el.scrollIntoView({ block: 'nearest' }); } else input.removeAttribute('aria-activedescendant');
    }
    function run(i) { var it = items[i]; if (!it) return; m.close(); setTimeout(it.run, 0); }
    var findUsers = debounce(function () {
      var q = input.value.trim(), my = ++seq;
      if (q.length < 3) { searching = false; users = []; render(); return; }
      api('GET', '/users' + qs({ q: q, limit: 6 })).then(function (d) {
        if (my !== seq || m.closed) return;
        searching = false;
        users = listOf(d).items.slice(0, 6).map(function (u) { return { group: 'User', icon: 'users', label: u.email || ('id ' + u.id), keys: '', run: function () { goTo('#users', function () { openUser(u.id); }); } }; });
        render();
      }, function () { if (my === seq) { searching = false; users = []; render(); } });
    }, 250);
    input.addEventListener('input', function () { cur = 0; users = []; searching = input.value.trim().length >= 3; render(); findUsers(); });
    input.addEventListener('keydown', function (e) {
      var n = items.length;
      if (e.key === 'ArrowDown') { e.preventDefault(); if (n) { cur = (cur + 1) % n; mark(); } }
      else if (e.key === 'ArrowUp') { e.preventDefault(); if (n) { cur = (cur - 1 + n) % n; mark(); } }
      else if (e.key === 'Home' && e.ctrlKey) { e.preventDefault(); cur = 0; mark(); }
      else if (e.key === 'End' && e.ctrlKey) { e.preventDefault(); cur = Math.max(0, n - 1); mark(); }
      else if (e.key === 'Enter') { e.preventDefault(); run(cur); }
    });
    m.onClose = function () { S.palette = null; };
    render();
    setTimeout(function () { input.focus(); }, 40);
  }
  function toggleMaintenance() {
    api('GET', '/server/status').then(function (d) {
      var on = !!(d && d.maintenance && d.maintenance.on);
      function done() { if (S.section === 'server') route(); }
      if (on) {
        confirmDlg({ title: 'Turn off maintenance?', text: 'Sync and sign in work again for everyone right away.', ok: 'Turn off' }).then(function (y) {
          if (y) api('PUT', '/server/maintenance', { on: false, message: '' }).then(function () { toast('Maintenance is off'); done(); }, errToast);
        });
      } else {
        formModal('Turn on maintenance', [{ name: 'message', label: 'Message for users', type: 'textarea', rows: 3, required: true, maxlength: 300, placeholder: 'We are updating the sync server. Back in about 15 minutes.' }],
          function (v) { return api('PUT', '/server/maintenance', { on: true, message: v.message }).then(done); },
          { ok: 'Turn on', danger: true, okMsg: 'Maintenance is on', sub: 'All users lose sync and cannot sign in until you turn it off.' });
      }
    }, errToast);
  }

  // ---------- My account ----------
  function secAccount(root) {
    var sec = card('Sign in security', { sub: 'Second factors for ' + S.me.email });
    var sess = card('Sessions', { cls: 'flush', sub: 'Where you are signed in to this panel' });
    root.appendChild(grid('two', sec, h('div', { class: 'lba-stack' }, accountTips())));
    root.appendChild(sess);
    var reload = loadBlock(sec.body, function () { return api('GET', '/me/security'); }, function (d) { renderSecurity(sec.body, d || {}, function () { reload(); }); }, 6);
    renderSessions(sess);
  }
  function accountTips() {
    var c = card('Good practice');
    c.body.appendChild(h('ul', { class: 'lba-tips' },
      h('li', null, 'Keep the recovery codes offline, in a password manager or on paper. Each one works once.'),
      h('li', null, 'Add a passkey on a second device so you can sign in when your phone is not around.'),
      h('li', null, 'Revoke sessions you do not recognise, then change your password.')));
    return c;
  }
  function renderSecurity(box, d, reload) {
    var left = d.recovery_codes_left || 0, keys = d.passkeys || [];
    box.appendChild(h('dl', { class: 'lba-dl' },
      dlRow('Authenticator app', d.totp ? pill('on', 'ok') : pill('off', 'bad')),
      dlRow('Recovery codes', left ? h('span', { class: left <= 3 ? 'lba-bad' : '' }, num(left) + ' of 10 left' + (left <= 3 ? '. Generate a new set soon.' : '')) : h('span', { class: 'lba-bad' }, 'None. Generate a set now.')),
      dlRow('Passkeys', keys.length ? num(keys.length) : h('span', { class: 'lba-faint' }, 'None'))));
    var gen = btn(left ? 'Generate new codes' : 'Generate recovery codes', { icon: 'key' });
    gen.dataset.act = 'recovery-codes';
    gen.addEventListener('click', function () {
      formModal('Generate recovery codes', [codeField()], function (v) {
        return api('POST', '/me/recovery-codes', { code: v.code }).then(function (r) { showCodes((r && r.codes) || []); reload(); });
      }, { ok: 'Generate', sub: left ? 'Your current codes stop working once the new set is made.' : 'Each code signs you in once when you do not have your phone.' });
    });
    box.appendChild(h('div', { class: 'lba-btnline' }, gen));
    box.appendChild(h('h4', { class: 'lba-h4' }, 'Passkeys'));
    if (!keys.length) box.appendChild(emptyState('No passkeys yet.'));
    else box.appendChild(h('div', { class: 'lba-twrap' }, h('table', { class: 'lba-t compact' },
      h('thead', null, h('tr', null, h('th', null, 'Name'), h('th', null, 'Added'), h('th', null, 'Last used'), h('th', null, ''))),
      h('tbody', null, keys.map(function (k) {
        var rm = btn('Remove', { small: true, kind: 'danger-ghost' });
        rm.addEventListener('click', function () {
          confirmDlg({ title: 'Remove ' + (k.name || 'this passkey') + '?', text: 'You cannot sign in with it anymore. Your authenticator app and recovery codes still work.', ok: 'Remove', danger: true }).then(function (y) {
            if (y) busy(rm, api('DELETE', '/me/passkeys/' + enc(k.id)), 'Passkey removed').then(reload).catch(function () {});
          });
        });
        return h('tr', null, h('td', { 'data-label': 'Name' }, h('b', null, k.name || 'Passkey')), h('td', { 'data-label': 'Added' }, dateCell(k.created_at)), h('td', { 'data-label': 'Last used' }, k.last_used ? time(k.last_used) : h('span', { class: 'lba-faint' }, 'Never')), h('td', { class: 'num', 'data-label': '' }, rm));
      })))));
    var addK = btn('Add a passkey', { icon: 'plus' });
    addK.dataset.act = 'add-passkey';
    addK.addEventListener('click', function () {
      if (!MOCK && !window.PublicKeyCredential) { toast('This browser does not support passkeys.', 'err'); return; }
      formModal('Add a passkey', [{ name: 'name', label: 'Name', required: true, maxlength: 64, placeholder: 'Laptop fingerprint', hint: 'So you can tell your passkeys apart.' }, codeField()], function (v) {
        return api('POST', '/me/passkeys/options', { code: v.code }).then(passkeyCreate).then(function (resp) {
          return api('POST', '/me/passkeys', { name: v.name, response: resp });
        }).then(function () { toast('Passkey added'); reload(); });
      }, { ok: 'Continue', sub: 'Your browser then asks for a fingerprint, face, PIN or security key.' });
    });
    box.appendChild(h('div', { class: 'lba-btnline' }, addK));
  }
  function showCodes(codes) {
    var text = 'Light Browser admin recovery codes\nAccount: ' + S.me.email + '\nCreated: ' + fmtDate(new Date()) + '\n\n' + codes.join('\n') + '\n\nEach code works once. Keep this file offline.\n';
    var m = modal('Save your recovery codes', { sub: 'They show only this once. Each code signs you in one time.' });
    m.body.appendChild(h('ol', { class: 'lba-codes' }, codes.map(function (c) { return h('li', null, h('code', null, c)); })));
    m.body.appendChild(h('p', { class: 'lba-warnline' }, icon('alert', 14), 'Close this only after you copied or downloaded the codes.'));
    m.foot.appendChild(copyBtn(codes.join('\n'), 'Copy all'));
    m.foot.appendChild(btn('Download .txt', { icon: 'down', small: true, onClick: function () { saveFile('lightbrowser-admin-recovery-codes.txt', text, 'text/plain'); } }));
    m.foot.appendChild(btn('I saved them', { kind: 'primary', onClick: m.close }));
  }
  function renderSessions(c) {
    var others = btn('Sign out other sessions', { icon: 'out', small: true });
    others.dataset.act = 'revoke-others';
    c.actions.appendChild(others);
    var t = dataTable({
      search: false, sort: ['last_used', 'desc'], compact: true, pageSize: 10, caption: 'Your sessions',
      columns: [
        { key: 'user_agent_label', label: 'Browser', sort: true, render: function (r) { return h('span', null, r.user_agent_label || 'Unknown browser', r.current ? h('span', { class: 'lba-pill acc lba-ml' }, 'this session') : null); } },
        { key: 'ip_prefix', label: 'Network', cls: 'lba-mono' },
        { key: 'created_at', label: 'Signed in', sort: true, date: true, render: function (r) { return dateCell(r.created_at); } },
        { key: 'last_used', label: 'Last used', sort: true, date: true, render: function (r) { return r.last_used ? time(r.last_used) : h('span', { class: 'lba-faint' }, 'Never'); } },
        { key: 'expires_at', label: 'Expires', sort: true, date: true, render: function (r) { return dateCell(r.expires_at); } },
        { key: 'x', label: '', render: function (r) {
          if (r.current) return null;
          return btn('Revoke', { small: true, kind: 'danger-ghost', onClick: function (e) {
            var b = e.currentTarget;
            confirmDlg({ title: 'Revoke this session?', text: (r.user_agent_label || 'This browser') + ' from ' + (r.ip_prefix || 'an unknown network') + ' is signed out.', ok: 'Revoke', danger: true }).then(function (y) {
              if (y) busy(b, api('DELETE', '/me/sessions/' + enc(r.id)), 'Session revoked').then(function () { t.remove(function (x) { return x.id === r.id; }); }).catch(function () {});
            });
          } });
        } }
      ],
      load: function () { return api('GET', '/me/sessions'); }
    });
    others.addEventListener('click', function () {
      confirmDlg({ title: 'Sign out other sessions?', text: 'Every session except this one ends now.', ok: 'Sign out others', danger: true }).then(function (y) {
        if (y) busy(others, api('POST', '/me/sessions/revoke-others'), 'Other sessions signed out').then(function () { t.reload(); }).catch(function () {});
      });
    });
    c.body.appendChild(t.el);
  }

  // ---------- Backups ----------
  function secBackups(root) {
    var mk = btn('Make a backup now', { kind: 'primary', icon: 'plus' });
    mk.dataset.act = 'backup-now';
    var info = h('span', { class: 'lba-faint lba-small' });
    var t = dataTable({
      search: false, sort: ['created_at', 'desc'], caption: 'Backups', toolbar: info, actions: mk, empty: 'No backups yet.',
      columns: [
        { key: 'name', label: 'File', sort: true, cls: 'lba-mono' },
        { key: 'size', label: 'Size', num: true, sort: true, render: function (r) { return bytes(r.size); } },
        { key: 'created_at', label: 'Created', sort: true, date: true, render: function (r) { return dateCell(r.created_at); } },
        { key: 'x', label: '', render: function (r) { return btn('Download', { small: true, icon: 'down', onClick: function () { downloadBackup(r); } }); } }
      ],
      load: function () { return api('GET', '/server/backups').then(function (d) { info.textContent = d && d.last_backup_at ? 'Last backup ' + ago(d.last_backup_at) + ', ' + fmtDate(d.last_backup_at) : 'No backup recorded'; return d; }); }
    });
    mk.addEventListener('click', function () { busy(mk, api('POST', '/server/backups', undefined, { timeout: 300000 }), 'Backup created').then(function () { t.reload(); }).catch(function () {}); });
    root.appendChild(h('p', { class: 'lba-note' }, icon('info', 14), 'The server writes a gzip SQL dump every 24 hours and keeps the last 7. Downloads need your current code and are written to the audit log.'));
    root.appendChild(h('p', { class: 'lba-note lba-warnnote' }, icon('alert', 14), 'A backup holds every table, including account emails and encrypted sync data. Keep downloaded files encrypted and delete them when done.'));
    root.appendChild(card(null, { cls: 'flush' })).body.appendChild(t.el);
  }
  function downloadBackup(r) {
    formModal('Download ' + r.name, [codeField()], function (v) {
      var path = '/server/backups/' + enc(r.name) + '/download';
      if (MOCK) return api('POST', path, { code: v.code }).then(function (d) { saveFile(r.name, new Blob([d.body], { type: d.type })); });
      return api('POST', path, { code: v.code }, { raw: true, timeout: 300000 }).then(function (res) { return res.blob(); }).then(function (b) { saveFile(r.name, b); });
    }, { ok: 'Download', okMsg: 'Download started', sub: bytes(r.size) + ', created ' + fmtDate(r.created_at) + '. Type the current code from your authenticator app.' });
  }

  // ---------- Filters: past versions and exceptions ----------
  function getFilterVersion(n) {
    return api('GET', '/filters/versions/' + enc(n)).catch(function (e) {
      if (e.status === 404 || e.status === 400) return api('GET', '/filters' + qs({ version: n }));
      throw e;
    });
  }
  function viewVersion(v, b) {
    busy(b, getFilterVersion(v)).then(function (d) {
      var text = String(d && d.text || '');
      var m = modal('Filters, version ' + v, { sub: num(text.split('\n').length) + ' lines' + (d && d.at ? ', saved ' + fmtDate(d.at) : '') + (d && d.admin ? ' by ' + d.admin : ''), wide: true });
      var ta = h('textarea', { class: 'lba-input mono lba-verta', readOnly: true, rows: 22, wrap: 'off', spellcheck: false, 'aria-label': 'Filter list, version ' + v });
      ta.value = text;
      m.body.appendChild(ta);
      m.foot.appendChild(copyBtn(text, 'Copy text'));
      m.foot.appendChild(btn('Download', { icon: 'down', small: true, onClick: function () { saveFile('lightbrowser-filters-v' + v + '.txt', text, 'text/plain'); } }));
      m.foot.appendChild(btn('Close', { onClick: m.close }));
    }).catch(function () {});
  }
  function reportHost(r) {
    if (r.host) return r.host;
    try { return new URL(r.url).hostname; } catch (e) { return ''; }
  }
  function addException(r, t) {
    formModal('Add an exception', [{ name: 'host', label: 'Site', type: 'host', required: true, value: reportHost(r), hint: 'Usually the site from the report. Subdomains are included.' }], function (v) {
      var host = v.host.toLowerCase();
      return api('POST', '/filter-reports/' + enc(r.id) + '/exception', { host: host }).then(function (res) {
        r.status = 'done'; t.refresh();
        toast('Exception for ' + host + ' saved' + (res && res.version ? ' as filters version ' + res.version : '') + '. The report is marked done.');
      });
    }, { ok: 'Add exception', sub: 'Adds @@||site^$document to the filters as a new version, so the ad blocker stops blocking on that site.' });
  }

  // ---------- boot ----------
  function boot() {
    var host = location.hostname;
    if (location.protocol === 'http:' && host !== 'localhost' && host !== '127.0.0.1' && host !== '[::1]') $('#lba-http').hidden = false;
    try { var th = localStorage.getItem('lb-admin-theme'); if (th === 'light' || th === 'dark') document.documentElement.setAttribute('data-theme', th); } catch (e) { /* ignore */ }
    startIdleWatch();
    document.addEventListener('keydown', function (e) {
      if ((e.ctrlKey || e.metaKey) && !e.altKey && !e.shiftKey && (e.key === 'k' || e.key === 'K')) {
        if (!S.me) return;
        e.preventDefault();
        openPalette();
      }
    });
    window.addEventListener('hashchange', function () {
      if (S.me) route();
      else if (location.hash === '#setup' || location.hash === '#login') showAuth('login');
    });
    var h0 = location.hash;
    if (MOCK && h0 !== '#login' && h0 !== '#setup' && (!storedRefresh() || Q.get('as'))) {
      var out = false;
      try { out = sessionStorage.getItem('lb-admin-mock-out') === '1'; } catch (e) { /* ignore */ }
      if (!out || Q.get('as')) {
        var as = Q.get('as') || 'owner';
        loadMock().then(function (M) { return M.demoSession(as); }).then(function (d) { setTokens(d.access, d.refresh); startSession(d.admin); }, function (e) { showAuth('login', e && e.status === 503 ? STATUS_TEXT[503] : e.message); });
        return;
      }
    }
    if (storedRefresh()) {
      refreshTokens().then(function () { return api('GET', '/me'); }).then(startSession, function (e) { showAuth('login', e && e.status === 503 ? STATUS_TEXT[503] : null); });
    } else showAuth('login');
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
