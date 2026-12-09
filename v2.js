/* v2.js — pointer, magnets, palette, type, reveals. */
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  /* ---------- clock ---------- */
  var clocks = document.querySelectorAll('[data-clock]');
  function tick() {
    var s = new Date().toLocaleTimeString('en-GB', { timeZone: 'Africa/Cairo', hour: '2-digit', minute: '2-digit' });
    clocks.forEach(function (c) { c.textContent = s; });
  }
  tick(); setInterval(tick, 20000);

  /* ---------- top bar ---------- */
  var top = document.getElementById('top');
  function onScroll() { if (top) top.classList.toggle('solid', window.scrollY > 40); }
  onScroll(); window.addEventListener('scroll', onScroll, { passive: true });

  /* ---------- cursor ---------- */
  var cur = document.querySelector('.cursor');
  if (cur && fine && !reduce) {
    var dot = cur.querySelector('.dot'), ring = cur.querySelector('.ring'), label = cur.querySelector('.label');
    var mx = innerWidth / 2, my = innerHeight / 2, rx = mx, ry = my, dx = mx, dy = my, shown = false;
    document.addEventListener('pointermove', function (e) {
      mx = e.clientX; my = e.clientY;
      if (!shown) { cur.classList.add('on'); shown = true; }
    }, { passive: true });
    document.addEventListener('pointerleave', function () { cur.classList.remove('on'); shown = false; });
    (function loop() {
      dx += (mx - dx) * 0.55; dy += (my - dy) * 0.55;
      rx += (mx - rx) * 0.14; ry += (my - ry) * 0.14;
      dot.style.transform = 'translate(' + dx + 'px,' + dy + 'px) translate(-50%,-50%)';
      ring.style.transform = 'translate(' + rx + 'px,' + ry + 'px) translate(-50%,-50%)';
      label.style.transform = 'translate(' + rx + 'px,' + ry + 'px) translate(26px,18px)';
      requestAnimationFrame(loop);
    })();
    function setState(el) {
      var t = el && el.closest ? el.closest('[data-cursor],a,button') : null;
      var state = '', text = '';
      if (t) {
        if (t.dataset && t.dataset.cursor) { state = t.dataset.cursor; text = state === 'mail' ? 'write' : 'open'; }
        else state = 'link';
      }
      cur.setAttribute('data-state', state);
      label.textContent = text;
    }
    document.addEventListener('pointerover', function (e) { setState(e.target); }, { passive: true });
  }

  /* ---------- magnetic elements ---------- */
  if (fine && !reduce) {
    var magnets = [].slice.call(document.querySelectorAll('[data-magnet]'));
    magnets.forEach(function (el) {
      var tx = 0, ty = 0, cx = 0, cy = 0, active = false;
      el.addEventListener('pointerenter', function () { active = true; });
      el.addEventListener('pointerleave', function () { active = false; tx = 0; ty = 0; });
      el.addEventListener('pointermove', function (e) {
        var r = el.getBoundingClientRect();
        tx = (e.clientX - (r.left + r.width / 2)) * 0.18;
        ty = (e.clientY - (r.top + r.height / 2)) * 0.28;
      });
      (function run() {
        cx += (tx - cx) * 0.16; cy += (ty - cy) * 0.16;
        if (Math.abs(cx) > 0.01 || Math.abs(cy) > 0.01 || active) {
          el.style.transform = 'translate3d(' + cx.toFixed(2) + 'px,' + cy.toFixed(2) + 'px,0)';
        }
        requestAnimationFrame(run);
      })();
    });
  }

  /* ---------- reveals ---------- */
  var revealTargets = document.querySelectorAll('.station > *, .case-body, .pager, .foot-inner, .hero-row, .scroll-cue');
  if (!reduce && 'IntersectionObserver' in window) {
    revealTargets.forEach(function (el) { el.setAttribute('data-reveal', ''); });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -12% 0px', threshold: 0.05 });
    revealTargets.forEach(function (el) { io.observe(el); });
  }

  /* ---------- display type that changes weight as you move ---------- */
  var displays = [].slice.call(document.querySelectorAll('.display'));
  if (displays.length && !reduce && fine) {
    var ticking = false;
    function morph() {
      ticking = false;
      displays.forEach(function (d) {
        var r = d.getBoundingClientRect();
        var vh = innerHeight;
        var t = 1 - Math.min(1, Math.max(0, (r.top + r.height * 0.35) / vh));
        var w = Math.round(300 + t * 420);
        var wd = Math.round(96 + t * 4);
        d.style.fontVariationSettings = '"wght" ' + w + ',"wdth" ' + wd;
      });
    }
    window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(morph); } }, { passive: true });
    morph();
  }

  /* ---------- page transitions (fallback where the browser has none) ---------- */
  if (!document.startViewTransition) {
    document.addEventListener('click', function (e) {
      var a = e.target.closest ? e.target.closest('a') : null;
      if (!a) return;
      var href = a.getAttribute('href') || '';
      if (a.target || a.hasAttribute('download')) return;
      if (/^(mailto:|tel:|https?:|#)/.test(href)) return;
      if (!/\.html/.test(href)) return;
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
      e.preventDefault();
      document.documentElement.classList.add('leaving');
      setTimeout(function () { location.href = href; }, 190);
    });
    window.addEventListener('pageshow', function () {
      document.documentElement.classList.remove('leaving');
    });
  }

  /* ---------- phone menu ---------- */
  var menu = document.getElementById('menu');
  var menuBtn = document.querySelector('[data-menu-open]');
  if (menu && menuBtn && menu.showModal) {
    menuBtn.addEventListener('click', function () {
      menu.showModal();
      menuBtn.setAttribute('aria-expanded', 'true');
    });
    function shut() { menuBtn.setAttribute('aria-expanded', 'false'); }
    menu.addEventListener('close', shut);
    menu.querySelectorAll('[data-menu-close]').forEach(function (b) {
      b.addEventListener('click', function () { menu.close(); });
    });
    menu.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () { menu.close(); });
    });
  }

  /* ---------- palette ---------- */
  var dlg = document.getElementById('palette');
  if (dlg && typeof dlg.showModal === 'function') {
    var input = document.getElementById('palette-input');
    var list = document.getElementById('palette-list');
    var items = [].slice.call(list.querySelectorAll('li'));
    var sel = 0;
    function visible() { return items.filter(function (li) { return !li.hidden; }); }
    function paint() {
      items.forEach(function (li) { li.querySelector('a').removeAttribute('aria-selected'); });
      var v = visible();
      if (v[sel]) v[sel].querySelector('a').setAttribute('aria-selected', 'true');
    }
    function filter(q) {
      q = q.trim().toLowerCase();
      items.forEach(function (li) {
        var a = li.querySelector('a');
        var hay = (a.textContent + ' ' + (a.getAttribute('href') || '')).toLowerCase();
        li.hidden = q.length > 0 && hay.indexOf(q) === -1;
      });
      sel = 0; paint();
    }
    function open() { dlg.showModal(); input.value = ''; filter(''); setTimeout(function () { input.focus(); }, 20); }
    function close() { dlg.close(); }
    document.querySelectorAll('[data-palette-open]').forEach(function (b) { b.addEventListener('click', open); });
    document.addEventListener('keydown', function (e) {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); dlg.open ? close() : open(); }
      if (!dlg.open) return;
      if (e.key === 'Escape') { e.preventDefault(); close(); }
      if (e.key === 'ArrowDown') { e.preventDefault(); sel = Math.min(visible().length - 1, sel + 1); paint(); }
      if (e.key === 'ArrowUp') { e.preventDefault(); sel = Math.max(0, sel - 1); paint(); }
      if (e.key === 'Enter') {
        var v = visible();
        if (v[sel]) { e.preventDefault(); var href = v[sel].querySelector('a').getAttribute('href'); close(); location.href = href; }
      }
    });
    input.addEventListener('input', function () { filter(input.value); });
    dlg.addEventListener('click', function (e) { if (e.target === dlg) close(); });
  }

  /* ---------- split display type into lines for the rise ---------- */
  document.querySelectorAll('[data-split]').forEach(function (el) {
    var html = el.innerHTML.split(/<br\s*\/?>/i);
    el.innerHTML = html.map(function (line) {
      return '<span class="ln"><span>' + line + '</span></span>';
    }).join('');
  });
})();
