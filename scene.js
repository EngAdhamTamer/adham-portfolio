/* Perception field: a WebGL point cloud, hand-written, no library.
   Runs only when visible, renders one frame when motion is reduced. */
(function () {
  var canvas = document.getElementById('field');
  if (!canvas) return;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var gl = canvas.getContext('webgl', { alpha: true, antialias: false, depth: true, powerPreference: 'low-power' });
  if (!gl) { canvas.style.display = 'none'; document.documentElement.classList.add('no-gl'); return; }

  var N = 64, SIZE = 1.55;

  var vs = [
    'attribute vec3 aPos;', 'attribute float aRnd;',
    'uniform mat4 uMVP; uniform float uTime; uniform float uSweep; uniform float uScale;',
    'varying float vGlow; varying float vFade;',
    'void main(){',
    '  vec3 p = aPos;',
    '  p.y += 0.34 * sin(p.x * 2.4 + uTime * 0.5) * cos(p.z * 2.1 - uTime * 0.36)',
    '       + 0.10 * sin((p.x + p.z) * 5.2 + uTime * 0.85);',
    '  vec4 clip = uMVP * vec4(p, 1.0);',
    '  gl_Position = clip;',
    '  gl_PointSize = uScale * (1.0 / max(0.2, clip.w)) * (0.65 + 0.7 * aRnd);',
    '  vGlow = smoothstep(0.30, 0.0, abs(p.x - uSweep));',
    '  vFade = clamp(1.0 - (clip.w - 1.1) / 3.0, 0.0, 1.0);',
    '}'
  ].join('\n');

  var fs = [
    'precision mediump float;',
    'uniform vec3 uInk; uniform vec3 uAccent;',
    'varying float vGlow; varying float vFade;',
    'void main(){',
    '  vec2 c = gl_PointCoord - 0.5;',
    '  float r = length(c);',
    '  if (r > 0.5) discard;',
    '  float a = smoothstep(0.5, 0.08, r);',
    '  vec3 col = mix(uInk, uAccent, vGlow * 0.9);',
    '  gl_FragColor = vec4(col, a * (0.30 + 0.45 * vFade + 0.55 * vGlow));',
    '}'
  ].join('\n');

  function shader(type, src) {
    var s = gl.createShader(type);
    gl.shaderSource(s, src); gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) { return null; }
    return s;
  }
  var v = shader(gl.VERTEX_SHADER, vs), f = shader(gl.FRAGMENT_SHADER, fs);
  if (!v || !f) { canvas.style.display = 'none'; return; }
  var prog = gl.createProgram();
  gl.attachShader(prog, v); gl.attachShader(prog, f); gl.linkProgram(prog);
  if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) { canvas.style.display = 'none'; return; }
  gl.useProgram(prog);

  var pos = new Float32Array(N * N * 3), rnd = new Float32Array(N * N);
  var i = 0;
  for (var x = 0; x < N; x++) {
    for (var z = 0; z < N; z++) {
      pos[i * 3] = (x / (N - 1) - 0.5) * 2 * SIZE;
      pos[i * 3 + 1] = 0;
      pos[i * 3 + 2] = (z / (N - 1) - 0.5) * 2 * SIZE;
      rnd[i] = ((x * 7919 + z * 104729) % 1000) / 1000;
      i++;
    }
  }

  var buf = gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER, buf);
  gl.bufferData(gl.ARRAY_BUFFER, pos, gl.STATIC_DRAW);
  var aPos = gl.getAttribLocation(prog, 'aPos');
  gl.enableVertexAttribArray(aPos);
  gl.vertexAttribPointer(aPos, 3, gl.FLOAT, false, 0, 0);

  var buf2 = gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER, buf2);
  gl.bufferData(gl.ARRAY_BUFFER, rnd, gl.STATIC_DRAW);
  var aRnd = gl.getAttribLocation(prog, 'aRnd');
  gl.enableVertexAttribArray(aRnd);
  gl.vertexAttribPointer(aRnd, 1, gl.FLOAT, false, 0, 0);

  var uMVP = gl.getUniformLocation(prog, 'uMVP');
  var uTime = gl.getUniformLocation(prog, 'uTime');
  var uSweep = gl.getUniformLocation(prog, 'uSweep');
  var uScale = gl.getUniformLocation(prog, 'uScale');
  var uInk = gl.getUniformLocation(prog, 'uInk');
  var uAccent = gl.getUniformLocation(prog, 'uAccent');

  gl.uniform3f(uInk, 0.09, 0.085, 0.075);
  gl.uniform3f(uAccent, 0.85, 0.28, 0.11);
  gl.enable(gl.BLEND);
  gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
  gl.clearColor(0, 0, 0, 0);

  function perspective(fovy, aspect, near, far) {
    var t = 1 / Math.tan(fovy / 2), nf = 1 / (near - far);
    return new Float32Array([t / aspect, 0, 0, 0, 0, t, 0, 0, 0, 0, (far + near) * nf, -1, 0, 0, 2 * far * near * nf, 0]);
  }
  function lookAt(eye, center, up) {
    var z0 = eye[0] - center[0], z1 = eye[1] - center[1], z2 = eye[2] - center[2];
    var l = Math.hypot(z0, z1, z2) || 1; z0 /= l; z1 /= l; z2 /= l;
    var x0 = up[1] * z2 - up[2] * z1, x1 = up[2] * z0 - up[0] * z2, x2 = up[0] * z1 - up[1] * z0;
    l = Math.hypot(x0, x1, x2) || 1; x0 /= l; x1 /= l; x2 /= l;
    var y0 = z1 * x2 - z2 * x1, y1 = z2 * x0 - z0 * x2, y2 = z0 * x1 - z1 * x0;
    return new Float32Array([x0, y0, z0, 0, x1, y1, z1, 0, x2, y2, z2, 0,
      -(x0 * eye[0] + x1 * eye[1] + x2 * eye[2]),
      -(y0 * eye[0] + y1 * eye[1] + y2 * eye[2]),
      -(z0 * eye[0] + z1 * eye[1] + z2 * eye[2]), 1]);
  }
  function mul(a, b) {
    var o = new Float32Array(16);
    for (var c = 0; c < 4; c++) for (var r = 0; r < 4; r++) {
      o[c * 4 + r] = a[r] * b[c * 4] + a[4 + r] * b[c * 4 + 1] + a[8 + r] * b[c * 4 + 2] + a[12 + r] * b[c * 4 + 3];
    }
    return o;
  }

  var dpr = Math.min(window.devicePixelRatio || 1, 1.6);
  var w = 0, h = 0;
  function resize() {
    var r = canvas.getBoundingClientRect();
    w = Math.max(1, Math.round(r.width * dpr));
    h = Math.max(1, Math.round(r.height * dpr));
    if (canvas.width !== w || canvas.height !== h) {
      canvas.width = w; canvas.height = h;
      gl.viewport(0, 0, w, h);
    }
  }

  var px = 0, py = 0, tx = 0, ty = 0;
  window.addEventListener('pointermove', function (e) {
    var r = canvas.getBoundingClientRect();
    if (e.clientY < r.top - 200 || e.clientY > r.bottom + 200) return;
    tx = ((e.clientX / window.innerWidth) - 0.5) * 0.9;
    ty = ((e.clientY / window.innerHeight) - 0.5) * 0.5;
  }, { passive: true });

  var start = performance.now(), raf = null, visible = true, frames = 0, fpsT = 0, fps = 0;

  function draw(now) {
    resize();
    var t = (now - start) / 1000;
    px += (tx - px) * 0.05; py += (ty - py) * 0.05;
    var angle = 0.35 + Math.sin(t * 0.07) * 0.45 + px * 0.6;
    var eye = [Math.sin(angle) * 2.45, 0.92 + py * 0.30, Math.cos(angle) * 2.45];
    var proj = perspective(0.86, w / h, 0.1, 14);
    var view = lookAt(eye, [0, 0.06, 0], [0, 1, 0]);
    gl.uniformMatrix4fv(uMVP, false, mul(proj, view));
    gl.uniform1f(uTime, t);
    gl.uniform1f(uSweep, Math.sin(t * 0.45) * SIZE * 1.15);
    gl.uniform1f(uScale, h * 0.016);
    gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.drawArrays(gl.POINTS, 0, N * N);

    frames++;
    if (now - fpsT > 1000) { fps = Math.round(frames * 1000 / (now - fpsT)); frames = 0; fpsT = now; window.__fieldFps = fps; }
  }

  function loop(now) {
    draw(now);
    if (visible && !document.hidden) raf = requestAnimationFrame(loop);
    else raf = null;
  }

  function startLoop() {
    if (raf) return;
    fpsT = performance.now(); frames = 0;
    raf = requestAnimationFrame(loop);
  }

  if (reduce) {
    resize();
    draw(start + 1);
    window.addEventListener('resize', function () { resize(); draw(start + 1); });
  } else if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        visible = e.isIntersecting;
        if (visible) startLoop();
        else if (raf) { cancelAnimationFrame(raf); raf = null; }
      });
    }, { threshold: 0.05 });
    io.observe(canvas);
    document.addEventListener('visibilitychange', function () {
      if (!document.hidden && visible) startLoop();
    });
  } else {
    startLoop();
  }
})();
