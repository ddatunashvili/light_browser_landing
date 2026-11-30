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
    server: 'M3 4h18v6H3zM3 14h18v6H3zM7 7h.01M7 17h.01', key: 'M21 2l-2 2m-7.6 7.6a5.5 5.5 0 1 1-7.8 7.8 5.5 5.5 0 0 1 7.8-7.8zM15.5 7.5l3 3L22 7l-3-3'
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
        s.src = 'mock.js?v=59080e32be';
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
          o.series.map(function (s) { return h('span', { class: 'tr' }, h('i', { class: 'sw s-' + s.cls }), s.name, h('em', null, (o.tipFmt || num)(s.values[i] || 0))); })]);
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
    var wrap = chartWrap(svg, o.legendName ? legendEl([{ name: o.legendName, cls: o.cls }]) : null);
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
        showTip(wrap, plot, (x + bw / 2) * sc, y * sc, [h('b', null, o.tipLabel ? o.tipLabel(o.labels[i]) : fmtDay(o.labels[i] + 'T00:00:00')), h('span', { class: 'tr' }, h('i', { class: 'sw s-' + (o.cls || 'lb') }), o.legendName || 'Value', h('em', null, num(v)))]);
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

  // ---------- QR code (byte mode, ECC M, versions 1 to 25), after ISO/IEC 18004 ----------
  var QR = (function () {
    var ECC = [-1, 10, 16, 26, 18, 24, 16, 18, 22, 22, 26, 30, 22, 22, 24, 24, 28, 28, 26, 26, 26, 26, 28, 28, 28, 28];
    var BLK = [-1, 1, 1, 1, 2, 2, 4, 4, 4, 5, 5, 5, 8, 9, 9, 10, 10, 11, 13, 14, 16, 17, 17, 18, 20, 21];
    function rawModules(v) {
      var r = (16 * v + 128) * v + 64;
      if (v >= 2) { var n = Math.floor(v / 7) + 2; r -= (25 * n - 10) * n - 55; if (v >= 7) r -= 36; }
      return r;
    }
    function dataCodewords(v) { return Math.floor(rawModules(v) / 8) - ECC[v] * BLK[v]; }
    function gmul(x, y) { var z = 0; for (var i = 7; i >= 0; i--) { z = (z << 1) ^ ((z >>> 7) * 0x11D); z ^= ((y >>> i) & 1) * x; } return z & 0xFF; }
    function rsDivisor(deg) {
      var r = []; for (var i = 0; i < deg - 1; i++) r.push(0); r.push(1);
      var root = 1;
      for (i = 0; i < deg; i++) {
        for (var j = 0; j < r.length; j++) { r[j] = gmul(r[j], root); if (j + 1 < r.length) r[j] ^= r[j + 1]; }
        root = gmul(root, 2);
      }
      return r;
    }
    function rsRemainder(data, div) {
      var r = div.map(function () { return 0; });
      data.forEach(function (b) { var f = b ^ r.shift(); r.push(0); div.forEach(function (c, i) { r[i] ^= gmul(c, f); }); });
      return r;
    }
    function bit(x, i) { return ((x >>> i) & 1) !== 0; }
    function encode(text) {
      var bytes = Array.prototype.slice.call(new TextEncoder().encode(text));
      var ver = 1;
      for (; ver <= 25; ver++) if (4 + (ver < 10 ? 8 : 16) + bytes.length * 8 <= dataCodewords(ver) * 8) break;
      if (ver > 25) throw new Error('Text too long for a QR code');
      var bits = [];
      function put(val, len) { for (var i = len - 1; i >= 0; i--) bits.push((val >>> i) & 1); }
      put(4, 4); put(bytes.length, ver < 10 ? 8 : 16);
      bytes.forEach(function (b) { put(b, 8); });
      var cap = dataCodewords(ver) * 8;
      put(0, Math.min(4, cap - bits.length));
      put(0, (8 - bits.length % 8) % 8);
      for (var padb = 0xEC; bits.length < cap; padb ^= 0xEC ^ 0x11) put(padb, 8);
      var data = [], i, j;
      for (i = 0; i < bits.length; i += 8) { var v = 0; for (j = 0; j < 8; j++) v = (v << 1) | bits[i + j]; data.push(v); }
      var nb = BLK[ver], el = ECC[ver], raw = Math.floor(rawModules(ver) / 8);
      var nShort = nb - raw % nb, shortLen = Math.floor(raw / nb), div = rsDivisor(el), blocks = [], k = 0;
      for (i = 0; i < nb; i++) {
        var dat = data.slice(k, k + shortLen - el + (i < nShort ? 0 : 1)); k += dat.length;
        var ecc = rsRemainder(dat, div);
        if (i < nShort) dat.push(0);
        blocks.push(dat.concat(ecc));
      }
      var all = [];
      for (i = 0; i < blocks[0].length; i++) for (j = 0; j < nb; j++) if (i !== shortLen - el || j >= nShort) all.push(blocks[j][i]);
      var size = ver * 4 + 17, mod = [], fn = [];
      for (i = 0; i < size; i++) { mod.push(new Array(size).fill(false)); fn.push(new Array(size).fill(false)); }
      function setF(x, y, d) { mod[y][x] = d; fn[y][x] = true; }
      for (i = 0; i < size; i++) { setF(6, i, i % 2 === 0); setF(i, 6, i % 2 === 0); }
      function finder(cx, cy) {
        for (var dy = -4; dy <= 4; dy++) for (var dx = -4; dx <= 4; dx++) {
          var d = Math.max(Math.abs(dx), Math.abs(dy)), x = cx + dx, y = cy + dy;
          if (x >= 0 && x < size && y >= 0 && y < size) setF(x, y, d !== 2 && d !== 4);
        }
      }
      finder(3, 3); finder(size - 4, 3); finder(3, size - 4);
      var pos = [];
      if (ver > 1) {
        var na = Math.floor(ver / 7) + 2, step = Math.ceil((ver * 4 + 4) / (na * 2 - 2)) * 2;
        pos = [6]; for (var p = size - 7; pos.length < na; p -= step) pos.splice(1, 0, p);
      }
      pos.forEach(function (a, ai) {
        pos.forEach(function (b, bi2) {
          if ((ai === 0 && bi2 === 0) || (ai === 0 && bi2 === pos.length - 1) || (ai === pos.length - 1 && bi2 === 0)) return;
          for (var dy = -2; dy <= 2; dy++) for (var dx = -2; dx <= 2; dx++) setF(a + dx, b + dy, Math.max(Math.abs(dx), Math.abs(dy)) !== 1);
        });
      });
      function format(mask) {
        var d = mask, r = d; // ECC level M: format bits 00
        for (var i = 0; i < 10; i++) r = (r << 1) ^ ((r >>> 9) * 0x537);
        var b = ((d << 10) | r) ^ 0x5412;
        for (i = 0; i <= 5; i++) setF(8, i, bit(b, i));
        setF(8, 7, bit(b, 6)); setF(8, 8, bit(b, 7)); setF(7, 8, bit(b, 8));
        for (i = 9; i < 15; i++) setF(14 - i, 8, bit(b, i));
        for (i = 0; i < 8; i++) setF(size - 1 - i, 8, bit(b, i));
        for (i = 8; i < 15; i++) setF(8, size - 15 + i, bit(b, i));
        setF(8, size - 8, true);
      }
      format(0);
      if (ver >= 7) {
        var rr = ver; for (i = 0; i < 12; i++) rr = (rr << 1) ^ ((rr >>> 11) * 0x1F25);
        var vb = (ver << 12) | rr;
        for (i = 0; i < 18; i++) { var bb = bit(vb, i), a = size - 11 + i % 3, c = Math.floor(i / 3); setF(a, c, bb); setF(c, a, bb); }
      }
      var bi = 0;
      for (var right = size - 1; right >= 1; right -= 2) {
        if (right === 6) right = 5;
        for (var vert = 0; vert < size; vert++) for (j = 0; j < 2; j++) {
          var x = right - j, up = ((right + 1) & 2) === 0, y = up ? size - 1 - vert : vert;
          if (!fn[y][x] && bi < all.length * 8) { mod[y][x] = bit(all[bi >>> 3], 7 - (bi & 7)); bi++; }
        }
      }
      function applyMask(m) {
        for (var y = 0; y < size; y++) for (var x = 0; x < size; x++) {
          var inv;
          switch (m) {
            case 0: inv = (x + y) % 2 === 0; break;
            case 1: inv = y % 2 === 0; break;
            case 2: inv = x % 3 === 0; break;
            case 3: inv = (x + y) % 3 === 0; break;
            case 4: inv = (Math.floor(x / 3) + Math.floor(y / 2)) % 2 === 0; break;
            case 5: inv = x * y % 2 + x * y % 3 === 0; break;
            case 6: inv = (x * y % 2 + x * y % 3) % 2 === 0; break;
            default: inv = ((x + y) % 2 + x * y % 3) % 2 === 0;
          }
          if (inv && !fn[y][x]) mod[y][x] = !mod[y][x];
        }
      }
      function penalty() {
        var s = 0, dark = 0, x, y, run, q;
        for (y = 0; y < size; y++) { run = 1; for (x = 1; x <= size; x++) { if (x < size && mod[y][x] === mod[y][x - 1]) run++; else { if (run >= 5) s += run - 2; run = 1; } } }
        for (x = 0; x < size; x++) { run = 1; for (y = 1; y <= size; y++) { if (y < size && mod[y][x] === mod[y - 1][x]) run++; else { if (run >= 5) s += run - 2; run = 1; } } }
        for (y = 0; y < size - 1; y++) for (x = 0; x < size - 1; x++) { var c = mod[y][x]; if (c === mod[y][x + 1] && c === mod[y + 1][x] && c === mod[y + 1][x + 1]) s += 3; }
        var pat = [true, false, true, true, true, false, true];
        for (y = 0; y < size; y++) for (x = 0; x + 7 <= size; x++) {
          var okR = true, okC = true;
          for (q = 0; q < 7; q++) { if (mod[y][x + q] !== pat[q]) okR = false; if (mod[x + q][y] !== pat[q]) okC = false; }
          if (okR) s += 40; if (okC) s += 40;
        }
        for (y = 0; y < size; y++) for (x = 0; x < size; x++) if (mod[y][x]) dark++;
        var total = size * size;
        return s + (Math.ceil(Math.abs(dark * 20 - total * 10) / total) - 1) * 10;
      }
      var best = 0, bestScore = Infinity;
      for (var m = 0; m < 8; m++) { applyMask(m); format(m); var sc = penalty(); if (sc < bestScore) { bestScore = sc; best = m; } applyMask(m); }
      applyMask(best); format(best);
      return { size: size, modules: mod };
    }
    function svgOf(text, px) {
      var q = encode(text), n = q.size + 8, d = '';
      for (var y = 0; y < q.size; y++) for (var x = 0; x < q.size; x++) if (q.modules[y][x]) d += 'M' + (x + 4) + ' ' + (y + 4) + 'h1v1h-1z';
      return sv('svg', { class: 'lba-qr', viewBox: '0 0 ' + n + ' ' + n, width: px || 220, height: px || 220, role: 'img', 'aria-label': 'QR code for the authenticator app', 'shape-rendering': 'crispEdges' },
        sv('rect', { width: n, height: n, fill: '#ffffff' }), sv('path', { d: d, fill: '#000000' }));
    }
    return { encode: encode, svg: svgOf };
  })();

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
    if (which === 'setup' || location.hash === '#setup') return showSetup();
    var box = authShell('Sign in', 'Use your admin email and password. A code from your authenticator app comes next.');
    var m = h('div');
    var f = makeForm([
      { name: 'email', label: 'Email', type: 'email', required: true, autocomplete: 'username', value: MOCK ? 'owner@lightbrowser.net' : '' },
      { name: 'password', label: 'Password', type: 'password', required: true, autocomplete: 'current-password', value: MOCK ? 'demo password' : '' }
    ]);
    var go = btn('Continue', { kind: 'primary', submit: true });
    var form = h('form', { novalidate: true }, m, f.el, h('div', { class: 'lba-arow' }, go));
    box.appendChild(form);
    box.appendChild(h('p', { class: 'lba-alink' }, 'Have a setup or invite token? ', h('a', { href: '#setup' }, 'Set up admin access')));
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
        if (!d || !d.access) throw apiError(500, 'No session in the answer.');
        setTokens(d.access, d.refresh);
        try { sessionStorage.removeItem('lb-admin-mock-out'); } catch (er) { /* ignore */ }
        startSession(d.admin || { email: email, role: 'viewer' });
        if (location.hash === '#setup' || location.hash === '#login') location.hash = '#dashboard';
      }).catch(function (er) { inp.value = ''; inp.focus(); msgBox(m, er.status === 401 ? 'The code is wrong or expired. Try the next code.' : er.status === 503 ? STATUS_TEXT[503] : er.message); });
    });
    setTimeout(function () { inp.focus(); }, 30);
  }
  /* Setup covers the first owner (token from the server log), invites and 2FA resets.
     A linked admin types the current account password, which is not changed.
     The token is spent only when POST /auth/mfa succeeds, so setup can be repeated. */
  function showSetup() {
    var box = authShell('Set up admin access', 'Use the one time token from the server log, from an invite, or from a 2FA reset.');
    var m = h('div');
    var f = makeForm([
      { name: 'setup_token', label: 'Setup or invite token', required: true, mono: true, hint: 'From the server log at first start, or sent to you by the owner.' },
      { name: 'email', label: 'Admin email', type: 'email', required: true, autocomplete: 'username', hint: 'The email the token was made for.' },
      { name: 'linked', label: 'This email already has a Light Browser account', type: 'checkbox', hint: 'Then type that account password. The account is not changed.' },
      { name: 'password', label: 'New admin password', type: 'password', required: true, autocomplete: 'new-password', hint: 'At least 12 characters. A long phrase is best.',
        validate: function (v, all) { return !all.linked && v.length < 12 ? 'Use at least 12 characters.' : v.length > 256 ? 'Use at most 256 characters.' : ''; } },
      { name: 'password2', label: 'Repeat password', type: 'password', autocomplete: 'new-password',
        validate: function (v, all) { return !all.linked && v !== all.password ? 'The passwords do not match.' : ''; } }
    ], { onInput: function () { sync(); } });
    var linkedCb = f.input('linked'), pw = f.input('password'), pw2row = f.input('password2').closest('.lba-field');
    var pwLabel = pw.closest('.lba-field').querySelector('.lba-flabel'), pwHint = pw.closest('.lba-field').querySelector('.lba-hint');
    function sync() {
      var linked = linkedCb.checked;
      pw2row.hidden = linked;
      pwLabel.firstChild.textContent = linked ? 'Current account password' : 'New admin password';
      pwHint.textContent = linked ? 'The password you use for Light Browser sync. It stays the same.' : 'At least 12 characters. A long phrase is best.';
      pw.setAttribute('autocomplete', linked ? 'current-password' : 'new-password');
    }
    sync();
    var go = btn('Continue', { kind: 'primary', submit: true });
    var form = h('form', { novalidate: true }, m, f.el, h('div', { class: 'lba-arow' }, go));
    box.appendChild(form);
    box.appendChild(h('p', { class: 'lba-alink' }, 'Already set up? ', h('a', { href: '#login' }, 'Sign in')));
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!f.validate()) return;
      var v = f.values();
      busy(go, api('POST', '/auth/setup', { setup_token: v.setup_token, email: v.email, password: v.password }, { noAuth: true }), null, true).then(function (d) {
        clear(box);
        var secret = String(d.totp_secret_base32 || ''), uri = String(d.totp_uri || '');
        var qrHost = h('div', { class: 'lba-qrbox' });
        try { qrHost.appendChild(QR.svg(uri, 220)); } catch (er) { qrHost.appendChild(emptyState('Could not draw the QR code. Use the secret below.')); }
        box.appendChild(h('div', { class: 'lba-totp' },
          d.linked_account ? h('div', { class: 'lba-amsg ok', role: 'status' }, icon('check', 15), h('span', null, 'Linked to your Light Browser account. Your password was not changed. Sign in with that account password.')) : null,
          h('ol', { class: 'lba-steps' },
            h('li', null, 'Open an authenticator app such as Aegis, 2FAS, Google Authenticator or 1Password.'),
            h('li', null, 'Scan the QR code, or type the secret by hand.'),
            h('li', null, 'Type the 6 digit code the app shows. Setup is finished only after this step.')),
          qrHost,
          h('div', { class: 'lba-field' }, h('span', { class: 'lba-flabel' }, 'Secret'), h('div', { class: 'lba-copyrow' }, h('code', { class: 'lba-secret' }, secret.replace(/(.{4})/g, '$1 ').trim()), copyBtn(secret))),
          h('div', { class: 'lba-field' }, h('span', { class: 'lba-flabel' }, 'otpauth URI'), h('div', { class: 'lba-copyrow' }, h('code', { class: 'lba-uri' }, uri), copyBtn(uri))),
          h('p', { class: 'lba-warnline' }, icon('alert', 14), 'This secret is shown once. Store it only in your authenticator app.')));
        showMfa(d.mfa_token, v.email, box);
        box.appendChild(h('p', { class: 'lba-alink' }, 'Code keeps failing? ',
          h('a', { href: '#setup', onclick: function (ev) { ev.preventDefault(); showSetup(); } }, 'Start setup again'), ' with the same token. It makes a new secret.'));
      }).catch(function (er) {
        msgBox(m, er.status === 503 ? STATUS_TEXT[503]
          : er.status === 400 && /12/.test(er.message) ? 'This email has no linked account, so it needs a new admin password of at least 12 characters.'
          : er.status === 401 || er.status === 403 || er.status === 409 ? 'The token, email or password is wrong, or the token expired or was already used.' : er.message);
      });
    });
  }

  // ---------- shell and routing ----------
  var SECTIONS = [
    { group: 'Overview', id: 'dashboard', label: 'Dashboard', icon: 'grid', render: secDashboard },
    { group: 'People', id: 'users', label: 'Users', icon: 'users', render: secUsers },
    { group: 'People', id: 'security', label: 'Security', icon: 'shield', render: secSecurity },
    { group: 'People', id: 'audit', label: 'Audit log', icon: 'list', render: secAudit },
    { group: 'People', id: 'reports', label: 'Vulnerability reports', icon: 'bug', render: secReports },
    { group: 'Sites', id: 'sites', label: 'Site pool', icon: 'globe', render: secSites },
    { group: 'Sites', id: 'categories', label: 'Categories', icon: 'tag', render: secCategories },
    { group: 'Sites', id: 'sensitive', label: 'Sensitive domains', icon: 'eyeoff', render: secSensitive },
    { group: 'Sites', id: 'trends', label: 'Trends', icon: 'trend', render: secTrends },
    { group: 'Sites', id: 'newtab', label: 'Recommendations / New tab', icon: 'star', render: secNewtab },
    { group: 'Browser', id: 'filters', label: 'Filters', icon: 'filter', render: secFilters },
    { group: 'Browser', id: 'releases', label: 'Releases & updates', icon: 'box', render: secReleases },
    { group: 'Browser', id: 'announcements', label: 'Announcements', icon: 'mega', render: secAnnouncements },
    { group: 'Browser', id: 'email', label: 'Email', icon: 'mail', render: secEmail, min: 'admin' },
    { group: 'Browser', id: 'ai', label: 'AI & MCP', icon: 'spark', render: secAi },
    { group: 'Support', id: 'feedback', label: 'Feedback', icon: 'chat', render: secFeedback },
    { group: 'Support', id: 'content', label: 'Website content', icon: 'file', render: secContent },
    { group: 'System', id: 'server', label: 'Server', icon: 'server', render: secServer },
    { group: 'System', id: 'admins', label: 'Admins', icon: 'key', render: secAdmins, min: 'owner' }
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
    var bar = h('header', { class: 'lba-bar' }, menu, h('h1', { id: 'lba-title' }, ''), h('span', { class: 'lba-grow' }),
      MOCK ? h('span', { class: 'lba-pill warn', title: 'Data comes from mock.js' }, 'Demo data') : null,
      h('span', { class: 'lba-barrole' }, roleBadge(S.me.role)), theme);
    var main = h('main', { class: 'lba-main', id: 'lba-main', tabindex: -1 }, bar, h('div', { class: 'lba-content', id: 'lba-content' }));
    app.appendChild(h('div', { class: 'lba-shell' }, side, scrim, main));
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
      placeholder: 'Search the latest 1,000 entries', caption: 'Audit log', pageSize: 50, sort: ['at', 'desc'],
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
    root.appendChild(tabs([
      { id: 'all', label: 'All sites', render: sitesAll },
      { id: 'review', label: 'Review queue', render: sitesReview }
    ], sub, setSub));
  }
  function sitesAll(p) {
    var w = can('moderator'), cat = '', status = 'all';
    var catSel = selectEl([['', 'All categories']], '', { label: 'Category', onChange: function (v) { cat = v; t.resetPage(); t.reload(); } });
    categories().then(function (cs) { cs.forEach(function (c) { catSel.appendChild(h('option', { value: c.key }, c.label_en || c.key)); }); }).catch(function () {});
    var stSel = selectEl([['all', 'Any status'], ['visible', 'Visible'], ['hidden', 'Hidden'], ['banned', 'Banned'], ['review', 'In review']], 'all', { label: 'Status', onChange: function (v) { status = v; t.resetPage(); t.reload(); } });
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
  function sitesReview(p) {
    var w = can('moderator');
    var box = h('div');
    p.appendChild(h('p', { class: 'lba-note' }, icon('info', 14), 'New and fast rising sites wait here before they show in public lists.'));
    if (!w) p.appendChild(roNote('moderator'));
    p.appendChild(box);
    var reload = loadBlock(box, function () { return api('GET', '/sites/review'); }, function (d) {
      var items = listOf(d).items;
      if (!items.length) { box.appendChild(emptyState('The review queue is empty.')); return; }
      box.appendChild(h('div', { class: 'lba-revlist' }, items.map(function (s) {
        var row = h('div', { class: 'lba-rev' },
          h('div', { class: 'lba-host' }, h('b', null, s.host), h('span', null, s.title || 'No title')),
          h('div', { class: 'lba-revm' }, pill(s.category || 'no category', 'mute'), h('span', null, num(s.reports) + ' reports'), growthCell(s.growth), h('span', { class: 'lba-faint' }, 'since ' + fmtDay(s.first_seen))));
        if (w) {
          var acts = h('div', { class: 'lba-revact' });
          [['visible', 'Approve', 'primary'], ['hidden', 'Hide', 'ghost'], ['banned', 'Ban', 'danger-ghost']].forEach(function (a) {
            var b = btn(a[1], { small: true, kind: a[2] });
            b.addEventListener('click', function () {
              var go = function (reason) { busy(b, api('PATCH', '/sites/' + enc(s.host), { status: a[0], reason: reason }), s.host + ': ' + a[1].toLowerCase() + 'd').then(function () { row.classList.add('gone'); setTimeout(function () { row.remove(); if (!box.querySelector('.lba-rev')) reload(); }, 250); }).catch(function () {}); };
              if (a[0] === 'visible') go('approved in review');
              else formModal(a[1] + ' ' + s.host, [{ name: 'reason', label: 'Reason', required: true, maxlength: 300 }], function (v) { go(v.reason); }, { ok: a[1], danger: a[0] === 'banned' });
            });
            acts.appendChild(b);
          });
          row.appendChild(acts);
        }
        return row;
      })));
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
          var rb = w && r.version !== cur ? btn('Roll back', { small: true, kind: 'danger-ghost' }) : null;
          if (rb) rb.addEventListener('click', function () {
            confirmDlg({ title: 'Roll back to version ' + r.version + '?', text: 'This saves the text of version ' + r.version + ' as a new version. Browsers get it at the next update.', ok: 'Roll back', danger: true }).then(function (y) {
              if (y) busy(rb, api('POST', '/filters/rollback', { version: r.version }), 'Rolled back to version ' + r.version).then(function () { t.reload(); }).catch(function () {});
            });
          });
          return h('span', { class: 'lba-btnrow' }, r.version !== cur ? cmp : null, rb);
        } }
      ],
      load: function () { return api('GET', '/filters').then(function (d) { cur = d.version; return d.history || []; }); }
    });
    if (!w) p.appendChild(roNote('admin'));
    p.appendChild(card(null, { cls: 'flush' })).body.appendChild(t.el);
  }
  function compareVersion(v, cur, b) {
    busy(b, Promise.all([api('GET', '/filters' + qs({ version: v })), api('GET', '/filters')])).then(function (r) {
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
      placeholder: 'Search feedback', sort: ['at', 'desc'], caption: 'Feedback',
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
  // one time token view, used by invites and 2FA resets
  function showToken(m, title, lead, token, expires) {
    clear(m.body); clear(m.foot);
    m.setTitle(title);
    m.body.appendChild(h('p', null, lead));
    m.body.appendChild(h('div', { class: 'lba-copyrow' }, h('code', { class: 'lba-secret' }, token || 'The server sent no token.'), token ? copyBtn(token) : null));
    m.body.appendChild(h('p', { class: 'lba-warnline' }, icon('alert', 14), 'Shown once. It cannot be shown again. Send it over a private channel.'));
    if (expires) m.body.appendChild(h('p', { class: 'lba-hint' }, 'Valid until ' + fmtDate(expires) + '. The person opens /admin/#setup and types it there.'));
    m.foot.appendChild(btn('I saved it', { kind: 'primary', onClick: m.close }));
  }
  function secAdmins(root) {
    var addB = btn('Invite admin', { kind: 'primary', icon: 'plus' });
    var t = dataTable({
      placeholder: 'Search admins', sort: ['created_at', 'asc'], caption: 'Admins', actions: addB,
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
          var reset = btn('Reset 2FA', { small: true });
          reset.addEventListener('click', function () {
            confirmDlg({ title: 'Reset 2FA for ' + r.email + '?', text: 'Their sessions end now. They must enrol a new authenticator with a one time token before they can sign in again.', ok: 'Reset 2FA', danger: true }).then(function (y) {
              if (!y) return;
              busy(reset, api('PATCH', '/admins/' + enc(r.id), { reset_mfa: true })).then(function (d) {
                var m = modal('2FA reset');
                showToken(m, '2FA reset for ' + r.email, 'Send this one time token to ' + r.email + '. They use it on the setup page to enrol a new authenticator.', String(d && (d.invite_token || d.token) || ''), d && d.expires_at);
                r.mfa_enrolled = false; t.refresh();
              }).catch(function () {});
            });
          });
          var b = btn('Remove', { small: true, kind: 'danger-ghost' });
          b.addEventListener('click', function () {
            confirmDlg({ title: 'Remove ' + r.email + '?', text: 'Their sessions end now and they cannot sign in again.', ok: 'Remove admin', danger: true, typeText: r.email }).then(function (y) {
              if (y) busy(b, api('DELETE', '/admins/' + enc(r.id)), 'Admin removed').then(function () { t.remove(function (x) { return x.id === r.id; }); }).catch(function () {});
            });
          });
          return h('span', { class: 'lba-btnrow' }, reset, b);
        } }
      ],
      load: function () { return api('GET', '/admins'); }
    });
    addB.addEventListener('click', function () {
      formModal('Invite an admin', [
        { name: 'email', label: 'Email', type: 'email', required: true, hint: 'If this email has a Light Browser account, the admin is linked to it and signs in with that password.' },
        { name: 'role', label: 'Role', type: 'select', options: [['viewer', 'Viewer: read only'], ['moderator', 'Moderator: sites, feedback, reports'], ['admin', 'Admin: everything except admins'], ['owner', 'Owner: everything']], value: 'viewer' }
      ], function (v, f, m) {
        return api('POST', '/admins', v).then(function (r) {
          var token = String(r && (r.invite_token || r.token) || '');
          showToken(m, 'Invite created', [ 'Send this one time token to ', h('b', null, v.email), '. ',
            r && r.linked_account ? 'This email has a Light Browser account, so they set up 2FA with their account password.' : 'They choose an admin password and set up 2FA.' ], token, r && r.expires_at);
          t.reload();
          return false;
        });
      }, { ok: 'Create invite' });
    });
    root.appendChild(h('p', { class: 'lba-note' }, icon('key', 14), 'Viewer reads only. Moderator manages sites, feedback and reports. Admin does everything except admins. Owner does everything.'));
    root.appendChild(card(null, { cls: 'flush' })).body.appendChild(t.el);
  }

  // ---------- boot ----------
  function boot() {
    var host = location.hostname;
    if (location.protocol === 'http:' && host !== 'localhost' && host !== '127.0.0.1' && host !== '[::1]') $('#lba-http').hidden = false;
    try { var th = localStorage.getItem('lb-admin-theme'); if (th === 'light' || th === 'dark') document.documentElement.setAttribute('data-theme', th); } catch (e) { /* ignore */ }
    startIdleWatch();
    window.addEventListener('hashchange', function () {
      if (S.me) route();
      else if (location.hash === '#setup') showSetup();
      else if (location.hash === '#login') showAuth('login');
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
    if (h0 === '#setup') { showSetup(); return; }
    if (storedRefresh()) {
      refreshTokens().then(function () { return api('GET', '/me'); }).then(startSession, function (e) { showAuth('login', e && e.status === 503 ? STATUS_TEXT[503] : null); });
    } else showAuth('login');
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
