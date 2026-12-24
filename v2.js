/* v2.js — Interactive engine: telemetry clock, scroll progress, custom cursor,
   magnets, flagship explorers, 16-system filter + floating preview, stack-to-proof
   explorer, Apex spotlights, case TOC scroll-spy, command palette & toast. */
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  /* ---------- Toast notification ---------- */
  var toastEl = document.getElementById('toast');
  var toastTimer = 0;
  function showToast(msg) {
    if (!toastEl) return;
    toastEl.textContent = msg;
    toastEl.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toastEl.classList.remove('show'); }, 2200);
  }

  /* ---------- Live Cairo clock ---------- */
  var clocks = document.querySelectorAll('[data-clock]');
  function tick() {
    var s = new Date().toLocaleTimeString('en-GB', {
      timeZone: 'Africa/Cairo', hour: '2-digit', minute: '2-digit'
    });
    clocks.forEach(function (c) { c.textContent = s + ' EET'; });
  }
  tick();
  setInterval(tick, 20000);

  /* ---------- Top bar + Scroll progress rail ---------- */
  var topBar = document.getElementById('top');
  var railBar = document.querySelector('.scroll-rail i');
  function onScroll() {
    var y = window.scrollY || 0;
    if (topBar) topBar.classList.toggle('solid', y > 36);
    if (railBar) {
      var max = document.documentElement.scrollHeight - window.innerHeight;
      var pct = max > 0 ? Math.min(1, Math.max(0, y / max)) : 0;
      railBar.style.transform = 'scaleX(' + pct.toFixed(4) + ')';
    }
  }
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  /* ---------- Copy buttons (email, share URL) ---------- */
  document.querySelectorAll('[data-copy]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var val = btn.getAttribute('data-copy');
      if (val === '__URL__') val = window.location.href;
      var msg = btn.getAttribute('data-copy-msg') || 'Copied to clipboard';
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(val).then(function () { showToast(msg); }, function () { showToast(val); });
      } else {
        showToast(val);
      }
    });
  });

  /* ---------- Precision custom cursor ---------- */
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
      dx += (mx - dx) * 0.52; dy += (my - dy) * 0.52;
      rx += (mx - rx) * 0.14; ry += (my - ry) * 0.14;
      dot.style.transform = 'translate(' + dx + 'px,' + dy + 'px) translate(-50%,-50%)';
      ring.style.transform = 'translate(' + rx + 'px,' + ry + 'px) translate(-50%,-50%)';
      label.style.transform = 'translate(' + rx + 'px,' + ry + 'px) translate(26px,18px)';
      requestAnimationFrame(loop);
    })();
    var labelMap = { open: 'case', demo: 'live', mail: 'write', copy: 'copy' };
    document.addEventListener('pointerover', function (e) {
      var t = e.target && e.target.closest ? e.target.closest('[data-cursor],a,button') : null;
      var state = '', text = '';
      if (t) {
        if (t.dataset && t.dataset.cursor) {
          state = t.dataset.cursor;
          text = labelMap[state] || state;
        } else {
          state = 'link';
        }
      }
      cur.setAttribute('data-state', state);
      label.textContent = text;
    }, { passive: true });
  }

  /* ---------- Magnetic buttons ---------- */
  if (fine && !reduce) {
    document.querySelectorAll('[data-magnet]').forEach(function (el) {
      var tx = 0, ty = 0, cx = 0, cy = 0, active = false;
      el.addEventListener('pointerenter', function () { active = true; });
      el.addEventListener('pointerleave', function () { active = false; tx = 0; ty = 0; });
      el.addEventListener('pointermove', function (e) {
        var r = el.getBoundingClientRect();
        tx = (e.clientX - (r.left + r.width / 2)) * 0.14;
        ty = (e.clientY - (r.top + r.height / 2)) * 0.22;
      });
      (function run() {
        cx += (tx - cx) * 0.15; cy += (ty - cy) * 0.15;
        if (Math.abs(cx) > 0.01 || Math.abs(cy) > 0.01 || active) {
          el.style.transform = 'translate3d(' + cx.toFixed(2) + 'px,' + cy.toFixed(2) + 'px,0)';
        }
        requestAnimationFrame(run);
      })();
    });
  }

  /* ---------- Warm radial spotlight on Apex monolith cards ---------- */
  if (fine) {
    document.querySelectorAll('.apex-card').forEach(function (card) {
      card.addEventListener('pointermove', function (e) {
        var r = card.getBoundingClientRect();
        card.style.setProperty('--lx', (e.clientX - r.left).toFixed(1) + 'px');
        card.style.setProperty('--ly', (e.clientY - r.top).toFixed(1) + 'px');
      }, { passive: true });
    });
  }

  /* ---------- AI Doctor Friend Interactive 5-Step Clinical Pipeline ---------- */
  var pipeSteps = document.querySelectorAll('[data-pipe-step]');
  var pipeKey = document.getElementById('pipe-inspector-k');
  var pipeVal = document.getElementById('pipe-inspector-v');
  if (pipeSteps.length && pipeKey && pipeVal) {
    function selectPipe(btn) {
      pipeSteps.forEach(function (b) {
        var isSel = b === btn;
        b.classList.toggle('active', isSel);
        b.setAttribute('aria-pressed', isSel ? 'true' : 'false');
      });
      pipeKey.textContent = btn.getAttribute('data-pipe-title') || '';
      pipeVal.textContent = btn.getAttribute('data-pipe-note') || '';
    }
    pipeSteps.forEach(function (btn) {
      btn.addEventListener('click', function () { selectPipe(btn); });
      btn.addEventListener('mouseenter', function () { if (fine) selectPipe(btn); });
    });
  }

  /* ---------- FIRE-EDGE Interactive Sensor Fusion Telemetry ---------- */
  var sensorTabs = document.querySelectorAll('[data-sensor-tab]');
  var sensorSpec = document.getElementById('sensor-spec');
  var sensorVal = document.getElementById('sensor-val');
  if (sensorTabs.length && sensorSpec && sensorVal) {
    sensorTabs.forEach(function (tab) {
      tab.addEventListener('click', function () {
        sensorTabs.forEach(function (t) {
          var on = t === tab;
          t.classList.toggle('active', on);
          t.setAttribute('aria-selected', on ? 'true' : 'false');
        });
        sensorSpec.textContent = tab.getAttribute('data-spec') || '';
        sensorVal.textContent = tab.getAttribute('data-val') || '';
      });
    });
  }

  /* ---------- 16-System Domain Filter Bar ---------- */
  var filterBtns = document.querySelectorAll('[data-filter]');
  var projRows = document.querySelectorAll('[data-proj]');
  var catalogCount = document.getElementById('catalog-count');
  if (filterBtns.length && projRows.length) {
    filterBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var cat = btn.getAttribute('data-filter');
        filterBtns.forEach(function (b) {
          var on = b === btn;
          b.classList.toggle('active', on);
          b.setAttribute('aria-pressed', on ? 'true' : 'false');
        });
        var shownCount = 0;
        projRows.forEach(function (row) {
          var match = cat === 'all' || row.getAttribute('data-cat') === cat;
          row.hidden = !match;
          if (match) shownCount++;
        });
        if (catalogCount) catalogCount.textContent = shownCount + ' ' + (shownCount === 1 ? 'system' : 'systems');
      });
    });
  }

  /* ---------- Desktop Floating Hover Preview for Project Catalog ---------- */
  var preview = document.getElementById('hover-preview');
  if (preview && fine && !reduce) {
    var hpMedia = preview.querySelector('.hp-media');
    var hpImg = preview.querySelector('.hp-media img');
    var hpCat = preview.querySelector('.hp-cat');
    var hpYear = preview.querySelector('.hp-year');
    var hpStack = preview.querySelector('.hp-stack');
    var px = 0, py = 0, tx = 0, ty = 0, visible = false;

    function posLoop() {
      if (visible) {
        px += (tx - px) * 0.16;
        py += (ty - py) * 0.16;
        preview.style.transform = 'translate3d(' + px.toFixed(1) + 'px,' + py.toFixed(1) + 'px,0) scale(1)';
      }
      requestAnimationFrame(posLoop);
    }
    requestAnimationFrame(posLoop);

    projRows.forEach(function (row) {
      row.addEventListener('pointerenter', function (e) {
        var imgSrc = row.getAttribute('data-img') || '';
        hpCat.textContent = row.getAttribute('data-cat-label') || 'System';
        hpYear.textContent = row.getAttribute('data-year') || '';
        hpStack.textContent = row.getAttribute('data-stack') || '';
        if (imgSrc) {
          hpImg.src = imgSrc;
          hpMedia.classList.add('has-img');
        } else {
          hpMedia.classList.remove('has-img');
        }
        tx = Math.min(window.innerWidth - 332, e.clientX + 26);
        ty = Math.max(76, Math.min(window.innerHeight - 240, e.clientY - 70));
        px = tx; py = ty;
        visible = true;
        preview.classList.add('on');
        if (window.__setSpaceMood) window.__setSpaceMood(row.getAttribute('data-cat') === 'edge-vision');
      });
      row.addEventListener('pointermove', function (e) {
        tx = Math.min(window.innerWidth - 332, e.clientX + 26);
        ty = Math.max(76, Math.min(window.innerHeight - 240, e.clientY - 70));
      }, { passive: true });
      row.addEventListener('pointerleave', function () {
        visible = false;
        preview.classList.remove('on');
        if (window.__setSpaceMood) window.__setSpaceMood(false);
      });
    });
  }

  /* ---------- Interactive Stack-to-Proof Matrix ---------- */
  var stackBtns = document.querySelectorAll('[data-stack-key]');
  var stackProofBox = document.getElementById('stack-proof-links');
  var stackProofLbl = document.getElementById('stack-proof-label');
  if (stackBtns.length && stackProofBox && stackProofLbl) {
    function renderStackProof(btn) {
      stackBtns.forEach(function (b) {
        var on = b === btn;
        b.classList.toggle('active', on);
        b.setAttribute('aria-pressed', on ? 'true' : 'false');
      });
      var name = btn.getAttribute('data-stack-name') || '';
      var links = [];
      try { links = JSON.parse(btn.getAttribute('data-stack-projects') || '[]'); } catch (e) {}
      stackProofLbl.textContent = 'Built with ' + name + ' (' + links.length + ')';
      stackProofBox.innerHTML = links.map(function (it) {
        var attrs = it.ext ? ' target="_blank" rel="noopener"' : '';
        return '<a href="' + it.href + '"' + attrs + '>' + it.title + (it.ext ? ' ↗' : ' →') + '</a>';
      }).join('');
    }
    stackBtns.forEach(function (btn) {
      btn.addEventListener('click', function () { renderStackProof(btn); });
    });
  }

  /* ---------- Scroll Reveals ---------- */
  var revealTargets = document.querySelectorAll('.station > *, .flagship-card, .case-body, .pager, .foot-inner, .proof-band');
  if (!reduce && 'IntersectionObserver' in window) {
    revealTargets.forEach(function (el) { el.setAttribute('data-reveal', ''); });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          en.target.classList.add('in');
          io.unobserve(en.target);
        }
      });
    }, { rootMargin: '0px 0px 80px 0px', threshold: 0.01 });
    revealTargets.forEach(function (el) { io.observe(el); });
  }

  /* ---------- Active Nav & Case Study TOC Scroll-Spy ---------- */
  if ('IntersectionObserver' in window) {
    var navLinks = [].slice.call(document.querySelectorAll('.top nav a[href*="#"]'));
    var stations = [].slice.call(document.querySelectorAll('section.station[id]'));
    if (navLinks.length && stations.length) {
      var navIo = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) {
            var id = en.target.id;
            navLinks.forEach(function (a) {
              a.classList.toggle('active', (a.getAttribute('href') || '').endsWith('#' + id));
            });
          }
        });
      }, { rootMargin: '-30% 0px -55% 0px' });
      stations.forEach(function (s) { navIo.observe(s); });
    }

    var tocLinks = [].slice.call(document.querySelectorAll('.case-toc a[href^="#"]'));
    var caseSecs = [].slice.call(document.querySelectorAll('.case-body[id]'));
    if (tocLinks.length && caseSecs.length) {
      var tocIo = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) {
            var id = '#' + en.target.id;
            tocLinks.forEach(function (a) { a.classList.toggle('active', a.getAttribute('href') === id); });
          }
        });
      }, { rootMargin: '-22% 0px -65% 0px' });
      caseSecs.forEach(function (s) { tocIo.observe(s); });
    }
  }

  /* ---------- Kinetic Display Variable Weight on Scroll ---------- */
  var displays = [].slice.call(document.querySelectorAll('.display'));
  if (displays.length && !reduce && fine) {
    var ticking = false;
    function morph() {
      ticking = false;
      displays.forEach(function (d) {
        var r = d.getBoundingClientRect();
        var vh = innerHeight;
        var t = 1 - Math.min(1, Math.max(0, (r.top + r.height * 0.35) / vh));
        var w = Math.round(320 + t * 400);
        var wd = Math.round(95 + t * 5);
        d.style.fontVariationSettings = '"wght" ' + w + ',"wdth" ' + wd;
      });
    }
    window.addEventListener('scroll', function () {
      if (!ticking) { ticking = true; requestAnimationFrame(morph); }
    }, { passive: true });
    morph();
  }

  /* ---------- Clear lingering custom cursor badge on scroll ---------- */
  if (cur && fine && !reduce) {
    window.addEventListener('scroll', function () {
      cur.setAttribute('data-state', '');
      var lb = cur.querySelector('.label');
      if (lb) lb.textContent = '';
    }, { passive: true });
  }

  /* ---------- View Transition Fallback ---------- */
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
      setTimeout(function () { location.href = href; }, 180);
    });
    window.addEventListener('pageshow', function () {
      document.documentElement.classList.remove('leaving');
    });
  }

  /* ---------- Mobile Menu (with background scroll lock) ---------- */
  var menu = document.getElementById('menu');
  var menuBtn = document.querySelector('[data-menu-open]');
  if (menu && menuBtn && menu.showModal) {
    menuBtn.addEventListener('click', function () {
      document.documentElement.style.overflow = 'hidden';
      menu.showModal();
      menuBtn.setAttribute('aria-expanded', 'true');
    });
    menu.addEventListener('close', function () {
      document.documentElement.style.overflow = '';
      menuBtn.setAttribute('aria-expanded', 'false');
    });
    menu.querySelectorAll('[data-menu-close], a').forEach(function (el) {
      el.addEventListener('click', function () { menu.close(); });
    });
  }

  /* ---------- Command Palette (⌘K / Ctrl+K) ---------- */
  var dlg = document.getElementById('palette');
  if (dlg && typeof dlg.showModal === 'function') {
    var input = document.getElementById('palette-input');
    var list = document.getElementById('palette-list');
    var items = [].slice.call(list.querySelectorAll('li'));
    var sel = 0;

    function visible() { return items.filter(function (li) { return !li.hidden; }); }
    function getAct(li) { return li.querySelector('a, button'); }
    function paint() {
      items.forEach(function (li) { var el = getAct(li); if (el) el.removeAttribute('aria-selected'); });
      var v = visible();
      if (v[sel]) {
        var el = getAct(v[sel]);
        if (el) {
          el.setAttribute('aria-selected', 'true');
          el.scrollIntoView({ block: 'nearest' });
        }
      }
    }
    function filter(q) {
      q = q.trim().toLowerCase();
      items.forEach(function (li) {
        var hay = (li.textContent + ' ' + (li.getAttribute('data-search') || '')).toLowerCase();
        li.hidden = q.length > 0 && hay.indexOf(q) === -1;
      });
      sel = 0;
      paint();
    }
    function open() {
      dlg.showModal();
      input.value = '';
      filter('');
      setTimeout(function () { input.focus(); }, 20);
    }
    function close() { dlg.close(); }

    document.querySelectorAll('[data-palette-open]').forEach(function (b) { b.addEventListener('click', open); });
    document.addEventListener('keydown', function (e) {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        dlg.open ? close() : open();
      }
      if (!dlg.open) return;
      if (e.key === 'Escape') { e.preventDefault(); close(); }
      if (e.key === 'ArrowDown') { e.preventDefault(); sel = Math.min(visible().length - 1, sel + 1); paint(); }
      if (e.key === 'ArrowUp') { e.preventDefault(); sel = Math.max(0, sel - 1); paint(); }
      if (e.key === 'Enter') {
        var v = visible();
        if (v[sel]) {
          e.preventDefault();
          var el = getAct(v[sel]);
          close();
          if (el.tagName === 'BUTTON') el.click();
          else if (el.target === '_blank') window.open(el.href, '_blank', 'noopener');
          else location.href = el.getAttribute('href');
        }
      }
    });
    input.addEventListener('input', function () { filter(input.value); });
    dlg.addEventListener('click', function (e) { if (e.target === dlg) close(); });
    list.querySelectorAll('button').forEach(function (b) {
      b.addEventListener('click', function () { close(); });
    });
  }

  /* ---------- Split display headlines into rising lines ---------- */
  document.querySelectorAll('[data-split]').forEach(function (el) {
    var html = el.innerHTML.split(/<br\s*\/?>/i);
    el.innerHTML = html.map(function (line) {
      return '<span class="ln"><span>' + line + '</span></span>';
    }).join('');
  });
})();
