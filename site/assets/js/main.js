/*
 * main.js — progressive enhancement for Alikhan Sagat's personal website.
 * Vanilla JavaScript, no dependencies, no network requests, no cookies.
 * The site is fully readable and navigable without this file.
 *
 * Loaded synchronously in <head> so that the saved theme is applied and the
 * root page redirects before the first paint; everything else waits for
 * DOMContentLoaded.
 */
(function () {
  'use strict';

  var doc = document.documentElement;
  var LANGS = ['kk', 'ru', 'en'];

  doc.classList.remove('no-js');
  doc.classList.add('js');

  /* ---------- storage (localStorage only: "lang" and "theme") ---------- */
  var store = {
    get: function (key) {
      try { return window.localStorage.getItem(key); } catch (err) { return null; }
    },
    set: function (key, value) {
      try { window.localStorage.setItem(key, value); } catch (err) { /* storage disabled */ }
    }
  };

  function media(query) {
    return window.matchMedia ? window.matchMedia(query) : { matches: false, addEventListener: null };
  }
  var reducedMotionQuery = media('(prefers-reduced-motion: reduce)');
  var finePointerQuery = media('(hover: hover) and (pointer: fine)');
  function reducedMotion() { return reducedMotionQuery.matches; }
  function onMediaChange(mq, fn) {
    if (mq.addEventListener) mq.addEventListener('change', fn);
    else if (mq.addListener) mq.addListener(fn);
  }

  /* ---------- theme: applied before paint ---------- */
  var savedTheme = store.get('theme');
  if (savedTheme === 'light' || savedTheme === 'dark') doc.setAttribute('data-theme', savedTheme);

  /* ---------- root page: redirect to preferred language ---------- */
  function preferredLang() {
    var saved = store.get('lang');
    if (LANGS.indexOf(saved) !== -1) return saved;
    var list = (navigator.languages && navigator.languages.length) ? navigator.languages : [navigator.language || ''];
    for (var i = 0; i < list.length; i++) {
      var code = String(list[i]).toLowerCase();
      if (code.indexOf('kk') === 0) return 'kk';
      if (code.indexOf('ru') === 0) return 'ru';
      if (code.indexOf('en') === 0) return 'en';
    }
    return 'en';
  }
  if (doc.getAttribute('data-page') === 'root') {
    // Parsing may stop here because of the redirect, so nothing else is initialised.
    window.location.replace(preferredLang() + '/index.html');
    return;
  }

  /* ---------- theme toggle ---------- */
  function initTheme() {
    var btn = document.querySelector('.theme-toggle');
    var meta = document.querySelector('meta[name="theme-color"]');
    function sync() {
      var light = doc.getAttribute('data-theme') === 'light';
      if (meta) meta.setAttribute('content', light ? '#f6f5fb' : '#08070f');
      if (btn) btn.setAttribute('aria-pressed', light ? 'true' : 'false');
    }
    sync();
    if (!btn) return;
    btn.addEventListener('click', function () {
      var next = doc.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
      doc.setAttribute('data-theme', next);
      store.set('theme', next);
      sync();
      document.dispatchEvent(new CustomEvent('themechange'));
    });
  }

  /* ---------- mobile menu: aria-expanded, Esc closes, focus returns ---------- */
  function initMenu() {
    var btn = document.querySelector('.menu-btn');
    var nav = document.getElementById('site-nav');
    if (!btn || !nav) return;
    var desktop = media('(min-width: 1080px)');
    var outside = [document.querySelector('main'), document.querySelector('.site-footer')];

    function isOpen() { return btn.getAttribute('aria-expanded') === 'true'; }
    function setOpen(open, returnFocus) {
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      btn.setAttribute('aria-label', btn.getAttribute(open ? 'data-label-close' : 'data-label-open'));
      doc.classList.toggle('menu-open', open);
      outside.forEach(function (el) {
        if (!el) return;
        if (open) el.setAttribute('inert', ''); else el.removeAttribute('inert');
      });
      if (open) {
        var first = nav.querySelector('a');
        if (first) first.focus();
      } else if (returnFocus) {
        btn.focus();
      }
    }

    btn.addEventListener('click', function () { setOpen(!isOpen(), false); });
    document.addEventListener('keydown', function (ev) {
      if ((ev.key === 'Escape' || ev.key === 'Esc') && isOpen()) {
        ev.preventDefault();
        setOpen(false, true);
      }
    });
    nav.addEventListener('click', function (ev) {
      if (ev.target.closest && ev.target.closest('a') && isOpen()) setOpen(false, false);
    });
    onMediaChange(desktop, function () { if (desktop.matches && isOpen()) setOpen(false, false); });
  }

  /* ---------- language switcher: remember the choice ---------- */
  function initLangSwitch() {
    var links = document.querySelectorAll('a[data-lang]');
    Array.prototype.forEach.call(links, function (a) {
      a.addEventListener('click', function () {
        var lang = a.getAttribute('data-lang');
        if (LANGS.indexOf(lang) !== -1) store.set('lang', lang);
      });
    });
  }

  /* ---------- scroll reveal ---------- */
  function initReveal() {
    var items = document.querySelectorAll('.reveal');
    if (!items.length) return;
    if (reducedMotion() || !('IntersectionObserver' in window)) {
      Array.prototype.forEach.call(items, function (el) { el.classList.add('is-visible'); });
      return;
    }
    // Stagger siblings that enter together.
    Array.prototype.forEach.call(items, function (el) {
      var parent = el.parentElement;
      var siblings = parent ? Array.prototype.filter.call(parent.children, function (c) { return c.classList.contains('reveal'); }) : [];
      var index = siblings.indexOf(el);
      if (index > 0) el.style.setProperty('--reveal-delay', Math.min(index, 6) * 70 + 'ms');
    });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    Array.prototype.forEach.call(items, function (el) { io.observe(el); });
    onMediaChange(reducedMotionQuery, function () {
      if (reducedMotion()) Array.prototype.forEach.call(items, function (el) { el.classList.add('is-visible'); });
    });
  }

  /* ---------- aurora background on canvas ---------- */
  function initAurora() {
    var canvas = document.getElementById('aurora');
    if (!canvas || !canvas.getContext) return;
    var ctx = canvas.getContext('2d');
    if (!ctx) return;
    var SCALE = 0.22; // draw at low resolution; gradients are smooth anyway
    var w = 0, h = 0, colors = [], raf = 0, last = 0, start = performance.now();
    var blobs = [
      { x: 0.18, y: 0.12, r: 0.62, c: 0, sx: 0.00011, sy: 0.00009, p: 0.0 },
      { x: 0.86, y: 0.22, r: 0.52, c: 2, sx: 0.00008, sy: 0.00012, p: 1.7 },
      { x: 0.55, y: 0.78, r: 0.66, c: 1, sx: 0.00010, sy: 0.00007, p: 3.1 },
      { x: 0.12, y: 0.82, r: 0.48, c: 3, sx: 0.00013, sy: 0.00010, p: 4.4 }
    ];

    function readColors() {
      var cs = getComputedStyle(doc);
      colors = ['--aurora-1', '--aurora-2', '--aurora-3', '--aurora-4'].map(function (name) {
        return (cs.getPropertyValue(name) || '120, 88, 255').trim();
      });
    }
    function resize() {
      w = Math.max(1, Math.round(window.innerWidth * SCALE));
      h = Math.max(1, Math.round(window.innerHeight * SCALE));
      canvas.width = w;
      canvas.height = h;
    }
    function draw(t) {
      ctx.clearRect(0, 0, w, h);
      var size = Math.max(w, h);
      for (var i = 0; i < blobs.length; i++) {
        var b = blobs[i];
        var cx = (b.x + Math.sin(t * b.sx + b.p) * 0.16) * w;
        var cy = (b.y + Math.cos(t * b.sy + b.p) * 0.14) * h;
        var r = b.r * size * (1 + 0.1 * Math.sin(t * 0.00025 + b.p));
        var g = ctx.createRadialGradient(cx, cy, 0, cx, cy, r);
        g.addColorStop(0, 'rgba(' + colors[b.c] + ', 0.55)');
        g.addColorStop(0.5, 'rgba(' + colors[b.c] + ', 0.18)');
        g.addColorStop(1, 'rgba(' + colors[b.c] + ', 0)');
        ctx.fillStyle = g;
        ctx.fillRect(0, 0, w, h);
      }
    }
    function frame(now) {
      raf = 0;
      if (now - last > 33) { // ~30 fps is plenty for a slow background
        last = now;
        draw(now - start);
      }
      schedule();
    }
    function schedule() {
      if (!raf && !reducedMotion() && !document.hidden) raf = requestAnimationFrame(frame);
    }
    function stop() { if (raf) { cancelAnimationFrame(raf); raf = 0; } }
    function redrawStatic() { draw(0); }

    readColors();
    resize();
    redrawStatic();
    schedule();

    var resizeTimer = 0;
    window.addEventListener('resize', function () {
      clearTimeout(resizeTimer);
      resizeTimer = setTimeout(function () { resize(); draw(performance.now() - start); }, 120);
    });
    document.addEventListener('visibilitychange', function () { if (document.hidden) stop(); else schedule(); });
    document.addEventListener('themechange', function () { readColors(); draw(performance.now() - start); });
    onMediaChange(reducedMotionQuery, function () {
      if (reducedMotion()) { stop(); redrawStatic(); } else schedule();
    });
  }

  /* ---------- animated stat counters ---------- */
  /* ---------- pause/play for the skills marquee (WCAG 2.2.2) ---------- */
  function initMarqueeToggle() {
    var btn = document.querySelector('.marquee-toggle');
    var marquee = document.querySelector('.marquee');
    if (!btn || !marquee) return;
    btn.addEventListener('click', function () {
      var paused = marquee.classList.toggle('is-paused');
      btn.setAttribute('aria-pressed', paused ? 'true' : 'false');
      btn.textContent = btn.getAttribute(paused ? 'data-label-play' : 'data-label-pause');
    });
  }

  function initCounters() {
    var nums = document.querySelectorAll('[data-count]');
    if (!nums.length || reducedMotion() || !('IntersectionObserver' in window)) return;
    function run(el) {
      var target = parseInt(el.getAttribute('data-count'), 10);
      if (!isFinite(target)) return;
      var duration = 1400, t0 = performance.now();
      function step(now) {
        var k = Math.min(1, (now - t0) / duration);
        var eased = 1 - Math.pow(1 - k, 3);
        el.textContent = String(Math.round(target * eased));
        if (k < 1) requestAnimationFrame(step);
      }
      el.textContent = '0';
      requestAnimationFrame(step);
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { run(entry.target); io.unobserve(entry.target); }
      });
    }, { threshold: 0.6 });
    Array.prototype.forEach.call(nums, function (el) { io.observe(el); });
  }

  /* ---------- card tilt + pointer glow, cursor spotlight ---------- */
  function initTilt() {
    if (!finePointerQuery.matches) return;
    var cards = document.querySelectorAll('.card');
    var MAX = 5; // degrees
    Array.prototype.forEach.call(cards, function (card) {
      var tilt = card.classList.contains('tilt');
      card.addEventListener('pointermove', function (ev) {
        var r = card.getBoundingClientRect();
        var px = (ev.clientX - r.left) / r.width;
        var py = (ev.clientY - r.top) / r.height;
        card.style.setProperty('--mx', (px * 100).toFixed(1) + '%');
        card.style.setProperty('--my', (py * 100).toFixed(1) + '%');
        if (tilt && !reducedMotion()) {
          card.classList.add('is-tilting');
          card.style.setProperty('--ry', ((px - 0.5) * MAX * 2).toFixed(2) + 'deg');
          card.style.setProperty('--rx', ((0.5 - py) * MAX * 2).toFixed(2) + 'deg');
        }
      });
      card.addEventListener('pointerleave', function () {
        card.classList.remove('is-tilting');
        card.style.setProperty('--rx', '0deg');
        card.style.setProperty('--ry', '0deg');
      });
    });
  }

  function initCursorGlow() {
    if (!document.body || !finePointerQuery.matches || reducedMotion()) return;
    var glow = document.createElement('div');
    glow.className = 'cursor-glow';
    glow.setAttribute('aria-hidden', 'true');
    document.body.appendChild(glow);
    var x = 0, y = 0, pending = false;
    window.addEventListener('pointermove', function (ev) {
      x = ev.clientX; y = ev.clientY;
      if (!glow.classList.contains('is-active')) glow.classList.add('is-active');
      if (!pending) {
        pending = true;
        requestAnimationFrame(function () {
          glow.style.transform = 'translate3d(' + x + 'px,' + y + 'px,0)';
          pending = false;
        });
      }
    }, { passive: true });
    document.addEventListener('pointerleave', function () { glow.classList.remove('is-active'); });
  }

  /* ---------- e-mail: assembled from parts, never present in the HTML ---------- */
  function emailAddress() {
    var el = document.querySelector('[data-eu][data-ed]');
    if (!el) return '';
    return el.getAttribute('data-eu') + '@' + el.getAttribute('data-ed');
  }

  function initEmail() {
    var address = emailAddress();
    if (!address) return;
    Array.prototype.forEach.call(document.querySelectorAll('.js-email'), function (a) {
      a.setAttribute('href', 'mailto:' + address);
      a.textContent = address;
    });
    Array.prototype.forEach.call(document.querySelectorAll('.js-copy'), function (btn) {
      var status = btn.parentNode.querySelector('.copy-status');
      function say(text) { if (status) status.textContent = text; }
      btn.addEventListener('click', function () {
        var ok = function () { say(btn.getAttribute('data-copied')); };
        var fail = function () { say(btn.getAttribute('data-failed')); };
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(address).then(ok, fail);
        } else {
          fail();
        }
      });
    });
  }

  /* ---------- contact form: localized validation + mailto ---------- */
  function initContactForm() {
    var form = document.getElementById('contact-form');
    if (!form) return;
    var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
    var fields = {
      name: form.querySelector('#cf-name'),
      email: form.querySelector('#cf-email'),
      message: form.querySelector('#cf-message')
    };
    var status = form.querySelector('.form-status');
    var attempted = false;

    function msg(key) { return form.getAttribute('data-msg-' + key) || ''; }

    function errorFor(name) {
      var v = fields[name].value.trim();
      if (name === 'name') {
        if (!v) return msg('name-required');
        if (v.length < 2) return msg('name-short');
      } else if (name === 'email') {
        if (!v) return msg('email-required');
        if (!EMAIL_RE.test(v)) return msg('email-invalid');
      } else if (name === 'message') {
        if (!v) return msg('message-required');
        if (v.length < 10) return msg('message-short');
      }
      return '';
    }

    function show(name, text) {
      var input = fields[name];
      var out = document.getElementById(input.id + '-error');
      if (out) out.textContent = text; // textContent only — never innerHTML
      if (text) input.setAttribute('aria-invalid', 'true');
      else input.removeAttribute('aria-invalid');
    }

    function setStatus(text, kind) {
      if (!status) return;
      status.textContent = text;
      status.classList.toggle('is-error', kind === 'error');
      status.classList.toggle('is-success', kind === 'success');
    }

    Object.keys(fields).forEach(function (name) {
      var handler = function () { if (attempted) show(name, errorFor(name)); };
      fields[name].addEventListener('input', handler);
      fields[name].addEventListener('blur', handler);
    });

    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      attempted = true;
      var firstInvalid = null;
      Object.keys(fields).forEach(function (name) {
        var err = errorFor(name);
        show(name, err);
        if (err && !firstInvalid) firstInvalid = fields[name];
      });
      if (firstInvalid) {
        setStatus(msg('summary'), 'error');
        firstInvalid.focus();
        return;
      }
      var address = emailAddress();
      var name = fields.name.value.trim();
      var from = fields.email.value.trim();
      var subject = (form.getAttribute('data-mail-subject') || '{name}').split('{name}').join(name);
      var body = fields.message.value.trim() + '\n\n— ' + (form.getAttribute('data-mail-from') || 'From') + ': ' + name + ' <' + from + '>';
      setStatus(msg('success'), 'success');
      if (address) {
        window.location.href = 'mailto:' + address +
          '?subject=' + encodeURIComponent(subject) +
          '&body=' + encodeURIComponent(body);
      }
    });
  }

  function init() {
    initTheme();
    initMenu();
    initLangSwitch();
    initReveal();
    initAurora();
    initCounters();
    initMarqueeToggle();
    initTilt();
    initCursorGlow();
    initEmail();
    initContactForm();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
