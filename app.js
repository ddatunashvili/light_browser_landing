// Theme: "system" (default), "light" or "dark", remembered per browser.
(function () {
  var KEY = 'lb-theme';
  var root = document.documentElement;
  function saved() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function apply(v) {
    if (v === 'light' || v === 'dark') root.setAttribute('data-theme', v);
    else root.removeAttribute('data-theme');
  }
  function effective() {
    var s = saved();
    if (s === 'light' || s === 'dark') return s;
    return matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  }
  apply(saved());
  document.addEventListener('DOMContentLoaded', function () {
    var btn = document.getElementById('theme-toggle');
    if (!btn) return;
    btn.addEventListener('click', function () {
      var next = effective() === 'dark' ? 'light' : 'dark';
      try { localStorage.setItem(KEY, next); } catch (e) {}
      apply(next);
    });
  });
})();

// Pulls the latest release from GitHub and updates the download links, version,
// date, size and checksum link. The static hrefs already point at
// /releases/latest/download/<asset>, so the page works even if this script fails.
(function () {
  var REPO = 'ddatunashvili/light_browser';
  var API = 'https://api.github.com/repos/' + REPO + '/releases/latest';
  var CACHE_KEY = 'lb-latest-release';
  var CACHE_TTL = 15 * 60 * 1000; // 15 min: stays well under GitHub's unauthenticated rate limit

  var $ = function (id) { return document.getElementById(id); };
  var IS_LINUX = /Linux/i.test(navigator.platform || navigator.userAgent) && !/Android/i.test(navigator.userAgent);
  function heroForOs() {
    var hero = $('hero-dl');
    if (!hero || !IS_LINUX) return;
    hero.href = 'https://github.com/ddatunashvili/light_browser/releases/latest';
    var label = hero.querySelector('span');
    if (label && hero.dataset.linux) label.textContent = hero.dataset.linux;
    if ($('hero-meta')) $('hero-meta').textContent = 'Ubuntu 24.04+ · Debian 13+ · amd64';
  }
  var lang = (document.documentElement.lang || 'en').slice(0, 2);
  var T = lang === 'ka' ? { released: 'გამოვიდა', latest: 'უახლესი ვერსია', locale: 'ka-GE', nolinux: 'Linux-ის ვერსია შემდეგ გამოშვებაში დაემატება' }
        : lang === 'ru' ? { released: 'вышла', latest: 'последняя версия', locale: 'ru-RU', nolinux: 'Версия для Linux выйдет со следующим релизом' }
                        : { released: 'released', latest: 'latest release', locale: 'en-US', nolinux: 'Linux build coming with the next release' };

  function fmtSize(bytes) {
    if (!bytes) return '';
    var mb = bytes / (1024 * 1024);
    return mb >= 1 ? mb.toFixed(1) + ' MB' : Math.round(bytes / 1024) + ' KB';
  }
  function fmtDate(iso) {
    if (lang === 'ka') {   // ka-GE month names are missing in some engines: format by hand
      var d = new Date(iso), M = ['იან', 'თებ', 'მარ', 'აპრ', 'მაი', 'ივნ', 'ივლ', 'აგვ', 'სექ', 'ოქტ', 'ნოე', 'დეკ'];
      if (!isNaN(d)) return d.getDate() + ' ' + M[d.getMonth()] + '. ' + d.getFullYear();
    }
    try { return new Date(iso).toLocaleDateString(T.locale, { year: 'numeric', month: 'short', day: 'numeric' }); }
    catch (e) { return ''; }
  }

  function apply(rel) {
    if (!rel || !rel.tag_name || !$('version')) return;
    var assets = rel.assets || [];
    var byName = {};
    assets.forEach(function (a) { byName[a.name] = a; });

    var setup = byName['LightBrowser-Setup.exe'];
    var portable = byName['LightBrowser.exe'];
    var sum = byName['LightBrowser-Setup.exe.sha256'];

    var ver = rel.tag_name.replace(/^v/, '');
    var v = $('version');
    v.textContent = 'v' + ver;
    v.className = 'badge live';
    v.title = rel.name || '';

    var parts = ['64-bit'];
    if (setup && setup.size) parts.push(fmtSize(setup.size));
    if (rel.published_at) parts.push(T.released + ' ' + fmtDate(rel.published_at));
    if ($('details')) $('details').textContent = parts.join(' · ');
    if (setup && setup.size && $('stat-win')) $('stat-win').textContent = fmtSize(setup.size);

    if (setup && setup.browser_download_url && $('download')) {
      $('download').href = setup.browser_download_url;
      $('download').setAttribute('download', 'LightBrowser-Setup.exe');
    }
    if (portable && portable.browser_download_url && $('portable')) $('portable').href = portable.browser_download_url;
    var deb = null, tgz = null;
    assets.forEach(function (a) { if (/^lightbrowser_.*\.deb$/.test(a.name)) deb = a; if (/^lightbrowser-.*\.tar\.gz$/.test(a.name)) tgz = a; });
    if (deb && $('deb')) { $('deb').href = deb.browser_download_url; }
    if (tgz && $('tgz')) { $('tgz').href = tgz.browser_download_url; }
    if ($('linux-details')) {
      if (deb || tgz) $('linux-details').textContent = 'Ubuntu 24.04+ · Debian 13+ · amd64' + (deb && deb.size ? ' · ' + fmtSize(deb.size) : '');
      else $('linux-details').textContent = T.nolinux;
    }
    if (deb && deb.size && $('stat-linux')) $('stat-linux').textContent = fmtSize(deb.size);

    // Hero button: one download for the visitor's OS, with size and version underneath.
    var hero = $('hero-dl');
    if (hero) {
      var asset = IS_LINUX ? deb : setup;
      if (asset && asset.browser_download_url) {
        hero.href = asset.browser_download_url;
        hero.setAttribute('download', asset.name);
      }
      var hm = [IS_LINUX ? 'Ubuntu 24.04+ · Debian 13+ · amd64' : 'Windows 10 / 11 · 64-bit'];
      if (asset && asset.size) hm.push(fmtSize(asset.size));
      hm.push('v' + ver);
      if ($('hero-meta')) $('hero-meta').textContent = hm.join(' · ');
    }
    if (sum && sum.browser_download_url && $('checksum')) {
      $('checksum').href = sum.browser_download_url;
      $('checksum-wrap').hidden = false;
    }
    if ($('release-notes-link')) $('release-notes-link').hidden = false;   // points at /releases/
  }

  function getJson(url, headers) {
    return fetch(url, headers ? { headers: headers } : undefined)
      .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); });
  }

  function load() {
    if (!$('version')) return;
    var cached = null;
    try {
      cached = JSON.parse(localStorage.getItem(CACHE_KEY) || 'null');
      if (cached && Date.now() - cached.t < CACHE_TTL) { apply(cached.rel); return; }
    } catch (e) {}

    // The API allows 60 calls an hour per IP; when it refuses, fall back to the site's own
    // releases.json snapshot (refreshed hourly by a workflow), then to an expired cache.
    getJson(API, { Accept: 'application/vnd.github+json' })
      .catch(function () {
        return getJson('/releases.json').then(function (list) {
          return (list || []).filter(function (r) { return !r.prerelease; })[0];
        });
      })
      .then(function (rel) {
        if (!rel || !rel.tag_name) throw new Error('no release');
        try { localStorage.setItem(CACHE_KEY, JSON.stringify({ t: Date.now(), rel: rel })); } catch (e) {}
        apply(rel);
      })
      .catch(function () {
        if (cached && cached.rel) { apply(cached.rel); return; }
        // Leave the static "latest" links in place; they still resolve on GitHub.
        $('version').textContent = T.latest;
      });
  }

  function start() { heroForOs(); load(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();

// Page motion: header hairline once scrolled, screenshot flattens as it comes up,
// sections fade in once. All of it is skipped with prefers-reduced-motion.
(function () {
  var root = document.documentElement;
  var reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  function init() {
    var top = document.querySelector('.top');
    var frame = document.querySelector('.shot-frame');
    var ticking = false;
    function onScroll() {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(function () {
        ticking = false;
        var y = window.scrollY;
        if (top) top.classList.toggle('scrolled', y > 8);
        if (frame && !reduced) frame.style.setProperty('--tilt', Math.max(0, 8 - y / 40).toFixed(2) + 'deg');
      });
    }
    addEventListener('scroll', onScroll, { passive: true });
    onScroll();

    // The agents clip has no autoplay attribute: it plays only while on screen,
    // and never with reduced motion (the poster frame stays).
    var vids = document.querySelectorAll('.clip-v');
    if (!reduced && vids.length) {
      var pl = (document.documentElement.lang || 'en').slice(0, 2);
      var L = pl === 'ka' ? ['დაკვრა', 'პაუზა'] : pl === 'ru' ? ['Воспроизвести', 'Пауза'] : ['Play', 'Pause'];
      var play = function (v) { if (v._lbPaused) return; v.preload = 'auto'; var p = v.play(); if (p && p.catch) p.catch(function () {}); };
      // A pause / play button on every clip (WCAG 2.2.2: moving content can be stopped).
      vids.forEach(function (v) {
        var b = document.createElement('button');
        b.type = 'button'; b.className = 'clip-toggle';
        var set = function () { var paused = !!v._lbPaused; b.textContent = paused ? L[0] : L[1]; b.setAttribute('aria-pressed', paused ? 'true' : 'false'); };
        b.addEventListener('click', function () { v._lbPaused = !v._lbPaused; if (v._lbPaused) v.pause(); else play(v); set(); });
        set();
        (v.parentNode || document.body).appendChild(b);
      });
      if ('IntersectionObserver' in window) {
        var vo = new IntersectionObserver(function (entries) {
          entries.forEach(function (e) { if (e.isIntersecting) play(e.target); else e.target.pause(); });
        }, { threshold: 0.25 });
        vids.forEach(function (v) { vo.observe(v); });
      } else vids.forEach(play);
    }

    if (reduced || !('IntersectionObserver' in window)) return;
    root.classList.add('js');
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    document.querySelectorAll('.reveal').forEach(function (el) {
      // anything already on screen shows at once instead of blinking out and back
      if (el.getBoundingClientRect().top < innerHeight) el.classList.add('in');
      io.observe(el);
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();

// Mobile menu
(function () {
  function init() {
    var b = document.querySelector('.menu-btn'), n = document.getElementById('site-nav');
    if (!b || !n) return;
    b.addEventListener('click', function () {
      var open = n.classList.toggle('open');
      b.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && n.classList.contains('open')) { n.classList.remove('open'); b.setAttribute('aria-expanded', 'false'); b.focus(); } });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();

// Chart tooltips: any element with data-tip (SVG points, bars). Mouse, touch and keyboard focus.
(function () {
  var tip;
  function show(el, x, y) {
    if (!tip) { tip = document.createElement('div'); tip.className = 'ch-tip'; tip.setAttribute('role', 'status'); document.body.appendChild(tip); }
    tip.textContent = el.getAttribute('data-tip');
    var w = tip.offsetWidth, h = tip.offsetHeight;
    tip.style.left = Math.min(innerWidth - w - 8, Math.max(8, x - w / 2)) + 'px';
    tip.style.top = Math.max(8, y - h - 14) + 'px';
    tip.classList.add('on');
  }
  function hide() { if (tip) tip.classList.remove('on'); }
  function at(e) { return e.target.closest && e.target.closest('[data-tip]'); }
  document.addEventListener('pointerover', function (e) { var el = at(e); if (el) show(el, e.clientX, e.clientY); });
  document.addEventListener('pointermove', function (e) { var el = at(e); if (el) show(el, e.clientX, e.clientY); else hide(); });
  document.addEventListener('pointerleave', hide);
  document.addEventListener('focusin', function (e) { var el = at(e); if (!el) return; var r = el.getBoundingClientRect(); show(el, r.left + r.width / 2, r.top); });
  document.addEventListener('focusout', hide);
  addEventListener('scroll', hide, { passive: true });
})();
