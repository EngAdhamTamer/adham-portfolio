(function () {
  'use strict';

  var state = { run: null, runs: [], eventIdx: 0, timer: null, alerted: null };

  var el = {
    switcher: document.getElementById('switcher'),
    video: document.getElementById('video'),
    wrap: document.getElementById('videoWrap'),
    play: document.getElementById('playBtn'),
    restart: document.getElementById('restartBtn'),
    timeline: document.getElementById('timeline'),
    clock: document.getElementById('clock'),
    banner: document.getElementById('alertBanner'),
    alertText: document.getElementById('alertText'),
    inspected: document.getElementById('kInspected'),
    passed: document.getElementById('kPassed'),
    defects: document.getElementById('kDefects'),
    rate: document.getElementById('kRate'),
    engine: document.getElementById('kEngine'),
    fps: document.getElementById('kFps'),
    latency: document.getElementById('kLatency'),
    kpiMeta: document.getElementById('kpiMeta'),
    feedMeta: document.getElementById('feedMeta'),
    log: document.getElementById('log'),
    logEmpty: document.getElementById('logEmpty'),
    logMeta: document.getElementById('logMeta'),
    plcLast: document.getElementById('plcLast'),
    led001: document.getElementById('led001'),
    led002: document.getElementById('led002'),
    led003: document.getElementById('led003'),
    source: document.getElementById('sourceNote'),
    status: document.getElementById('statusPill')
  };

  function fmt(t) {
    var m = Math.floor(t / 60), s = t - m * 60;
    return (m < 10 ? '0' : '') + m + ':' + (s < 10 ? '0' : '') + s.toFixed(2);
  }

  function setKpi(node, value) {
    var v = String(value);
    if (node.textContent !== v) {
      node.textContent = v;
      node.classList.remove('bump');
      void node.offsetWidth;
      node.classList.add('bump');
    }
  }

  function renderTabs() {
    el.switcher.innerHTML = '';
    state.runs.forEach(function (run) {
      var b = document.createElement('button');
      b.className = 'tab';
      b.type = 'button';
      b.setAttribute('role', 'tab');
      b.setAttribute('aria-selected', run.id === state.run.id ? 'true' : 'false');
      b.innerHTML = '<b>' + run.label + '</b><span>' + run.title + ' · ' + run.aspect + '</span>';
      b.addEventListener('click', function () { selectRun(run); });
      el.switcher.appendChild(b);
    });
  }

  function selectRun(run) {
    state.run = run;
    state.eventIdx = 0;
    state.alerted = null;
    renderTabs();
    el.video.pause();
    el.video.src = run.video;
    el.video.load();
    el.wrap.classList.toggle('portrait', run.aspect === '9:16');
    el.engine.textContent = run.engine;
    el.latency.textContent = run.totals.latencyMs ? run.totals.latencyMs + ' ms' : 'not shown in clip';
    el.kpiMeta.textContent = run.label.toUpperCase() + ' · ' + run.title.toUpperCase();
    el.feedMeta.textContent = run.aspect + ' · 15 s recorded run';
    el.source.textContent = 'Source clip: ' + run.source;
    el.status.textContent = 'REPLAY · ' + run.label.toUpperCase();
    el.play.textContent = 'Play run';
    resetView();
    buildMarks(run);
  }

  function buildMarks(run) {
    el.timeline.querySelectorAll('.mark').forEach(function (m) { m.remove(); });
    var dur = 15;
    run.events.forEach(function (ev) {
      var m = document.createElement('span');
      m.className = 'mark';
      m.style.left = (ev.t / dur * 100) + '%';
      el.timeline.appendChild(m);
    });
    var prog = document.createElement('span');
    prog.className = 'prog';
    el.timeline.appendChild(prog);
  }

  function resetView() {
    el.log.innerHTML = '';
    el.logEmpty.style.display = '';
    el.logMeta.textContent = '0 events';
    el.banner.classList.remove('on');
    el.alertText.textContent = '';
    el.plcLast.textContent = 'no defect yet';
    [el.led001, el.led002, el.led003].forEach(function (l) { l.classList.remove('on'); });
    el.clock.textContent = '00:00.00';
    var c = state.run.checkpoints[0];
    el.inspected.textContent = c.inspected;
    el.passed.textContent = c.passed;
    el.defects.textContent = c.defects;
    el.rate.textContent = c.rate;
    el.fps.textContent = c.fps;
    var p = el.timeline.querySelector('.prog');
    if (p) p.style.width = '0%';
  }

  function currentCheckpoint(t) {
    var cps = state.run.checkpoints, pick = cps[0];
    for (var i = 0; i < cps.length; i++) { if (t + 0.001 >= cps[i].t) pick = cps[i]; }
    return pick;
  }

  function fireEvent(ev) {
    var li = document.createElement('li');
    li.className = 'new';
    li.innerHTML =
      '<span class="t">' + fmt(ev.t) + '</span>' +
      '<span class="item">' + ev.item + '</span>' +
      '<span class="type">' + ev.type + '</span>' +
      '<span class="conf">' + ev.confidence + '</span>' +
      '<span class="sev ' + ev.severity + '">' + ev.severity + '</span>';
    el.log.appendChild(li);
    el.logEmpty.style.display = 'none';
    el.logMeta.textContent = el.log.children.length + ' event' + (el.log.children.length === 1 ? '' : 's');
    el.log.scrollTop = el.log.scrollHeight;

    el.alertText.textContent = 'DEFECT ALERT — ' + state.run.label.toUpperCase() + ' — ' + ev.type + ' (' + ev.confidence + ') | REJECTOR ARMED';
    el.banner.classList.add('on');
    el.plcLast.textContent = ev.item + ' · ' + ev.type + ' · ' + fmt(ev.t);

    [el.led001, el.led002, el.led003].forEach(function (l) { l.classList.add('on'); });
    window.clearTimeout(state.alertTimer);
    state.alertTimer = window.setTimeout(function () {
      el.banner.classList.remove('on');
      el.led001.classList.remove('on');
      el.led003.classList.remove('on');
    }, 1400);
  }

  function tick() {
    var v = el.video, t = v.currentTime;
    el.clock.textContent = fmt(t);
    var prog = el.timeline.querySelector('.prog');
    if (prog) prog.style.width = (Math.min(t / 15, 1) * 100) + '%';

    var cp = currentCheckpoint(t);
    setKpi(el.inspected, cp.inspected);
    setKpi(el.passed, cp.passed);
    setKpi(el.defects, cp.defects);
    setKpi(el.rate, cp.rate);
    setKpi(el.fps, cp.fps);

    var evs = state.run.events;
    while (state.eventIdx < evs.length && t + 0.02 >= evs[state.eventIdx].t) {
      fireEvent(evs[state.eventIdx]);
      state.eventIdx++;
    }
    if (!v.paused && !v.ended) {
      state.timer = window.requestAnimationFrame(tick);
    }
  }

  function play() {
    var v = el.video;
    if (v.ended) { v.currentTime = 0; state.eventIdx = 0; resetView(); }
    v.play().then(function () {
      el.play.textContent = 'Pause';
      state.timer = window.requestAnimationFrame(tick);
    }).catch(function () {
      el.play.textContent = 'Play run';
    });
  }

  el.play.addEventListener('click', function () {
    var v = el.video;
    if (v.paused) { play(); } else { v.pause(); el.play.textContent = 'Play run'; }
  });

  el.restart.addEventListener('click', function () {
    var v = el.video;
    v.pause();
    v.currentTime = 0;
    state.eventIdx = 0;
    resetView();
    el.play.textContent = 'Play run';
    play();
  });

  el.video.addEventListener('ended', function () {
    el.play.textContent = 'Replay run';
    el.banner.classList.remove('on');
    el.led001.classList.remove('on');
    el.led003.classList.remove('on');
  });

  el.video.addEventListener('pause', function () {
    window.cancelAnimationFrame(state.timer);
    if (!el.video.ended) el.play.textContent = 'Resume';
  });

  fetch('runs.json')
    .then(function (r) { return r.json(); })
    .then(function (data) {
      state.runs = data.runs;
      selectRun(state.runs[0]);
    })
    .catch(function (err) {
      el.feedMeta.textContent = 'data/runs.json failed to load';
      console.error(err);
    });
})();
