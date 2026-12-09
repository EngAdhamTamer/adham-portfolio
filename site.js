/* Small, dependency-free. Motion only where it helps reading. */
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* nav + progress */
  var top = document.querySelector('.top');
  var bar = document.querySelector('.progress');
  var ticking = false;
  function onScroll() {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(function () {
      var y = window.scrollY || document.documentElement.scrollTop;
      if (top) top.classList.toggle('solid', y > 24);
      if (bar && !reduce) {
        var h = document.documentElement.scrollHeight - window.innerHeight;
        bar.style.transform = 'scaleX(' + (h > 0 ? Math.min(1, y / h) : 0) + ')';
      }
      ticking = false;
    });
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* reveal */
  var items = [].slice.call(document.querySelectorAll('[data-reveal]'));
  if (reduce || !('IntersectionObserver' in window)) {
    items.forEach(function (el) { el.classList.add('is-in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        var el = e.target;
        el.classList.add('is-in');
        io.unobserve(el);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
    items.forEach(function (el, i) {
      if (!el.style.getPropertyValue('--d')) {
        var sibs = el.parentElement ? [].slice.call(el.parentElement.children).filter(function (c) { return c.hasAttribute('data-reveal'); }) : [];
        var idx = sibs.indexOf(el);
        if (idx > 0) el.style.setProperty('--d', Math.min(idx * 70, 420) + 'ms');
      }
      io.observe(el);
    });
  }

  /* counters */
  var counters = [].slice.call(document.querySelectorAll('[data-count]'));
  function runCounter(el) {
    var target = parseFloat(el.getAttribute('data-count'));
    var dec = (el.getAttribute('data-dec') || '0') | 0;
    var pre = el.getAttribute('data-pre') || '';
    var post = el.getAttribute('data-post') || '';
    if (reduce || isNaN(target)) { el.textContent = pre + target.toFixed(dec) + post; return; }
    var start = performance.now(), dur = 1100;
    function step(now) {
      var p = Math.min(1, (now - start) / dur);
      var eased = 1 - Math.pow(1 - p, 3);
      el.textContent = pre + (target * eased).toFixed(dec) + post;
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  if (counters.length) {
    if (!('IntersectionObserver' in window)) counters.forEach(runCounter);
    else {
      var cio = new IntersectionObserver(function (es) {
        es.forEach(function (e) { if (e.isIntersecting) { runCounter(e.target); cio.unobserve(e.target); } });
      }, { threshold: 0.6 });
      counters.forEach(function (c) { cio.observe(c); });
    }
  }

  /* Ismailia clock */
  var clocks = [].slice.call(document.querySelectorAll('[data-clock]'));
  if (clocks.length) {
    var fmt = new Intl.DateTimeFormat('en-GB', {
      timeZone: 'Africa/Cairo', hour: '2-digit', minute: '2-digit', hour12: false
    });
    var tick = function () {
      var t = fmt.format(new Date());
      clocks.forEach(function (c) { c.textContent = t + ' EET'; });
    };
    tick();
    setInterval(tick, 30000);
  }

  /* copy email */
  var copy = document.querySelector('[data-copy]');
  if (copy) {
    copy.addEventListener('click', function (ev) {
      var val = copy.getAttribute('data-copy');
      if (!navigator.clipboard) return;
      ev.preventDefault();
      navigator.clipboard.writeText(val).then(function () {
        var old = copy.getAttribute('data-label') || copy.textContent;
        copy.textContent = 'Copied';
        setTimeout(function () { copy.textContent = old; }, 1600);
      });
    });
  }

  /* year */
  [].slice.call(document.querySelectorAll('[data-year]')).forEach(function (el) {
    el.textContent = String(new Date().getFullYear());
  });
})();
