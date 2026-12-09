/* space.js — the site's space. Hand-written WebGL, no library.
   A corridor of points the camera flies down as you scroll. */
(function () {
  var canvas = document.getElementById('space');
  if (!canvas) return;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var gl = canvas.getContext('webgl', { antialias: false, alpha: false, powerPreference: 'high-performance' })
        || canvas.getContext('experimental-webgl', { antialias: false, alpha: false });
  if (!gl) { document.documentElement.classList.add('no-webgl'); return; }

  var mobile = window.matchMedia('(max-width: 820px)').matches;
  var COUNT = mobile ? 4200 : 9000;
  var DEPTH = 190;                 // how far the corridor runs
  var TRAVEL = 150;                // how far the camera travels across the page

  /* ---------- geometry ---------- */
  var pos = new Float32Array(COUNT * 3);
  var col = new Float32Array(COUNT * 3);
  var seed = new Float32Array(COUNT);
  for (var i = 0; i < COUNT; i++) {
    var z, x, y;
    if (i % 5 === 4) {
      // scanner rings: cross-sections of the space, every 7 units
      var ringN = Math.floor(DEPTH / 7);
      var which = Math.floor(Math.random() * ringN);
      var rz = 4 - which * 7;
      var ra = Math.random() * Math.PI * 2;
      var rr = 3.0 + Math.sin(rz * 0.07) * 1.2 + Math.sin(rz * 0.021 + 1.7) * 1.8 + (which / ringN) * 9.0;
      z = rz; x = Math.cos(ra) * rr; y = Math.sin(ra) * rr * 0.72 - 0.4;
    } else if (i % 5 < 3) {
      // corridor: a tube the camera flies down
      var t = Math.random();
      z = 6 - t * DEPTH;
      var ang = Math.random() * Math.PI * 2;
      var rBase = 3.0 + Math.sin(z * 0.07) * 1.2 + Math.sin(z * 0.021 + 1.7) * 1.8 + t * 9.0;
      var r = rBase + Math.pow(Math.random(), 1.6) * 7.0;
      if (Math.random() < 0.10) r *= 0.35;
      x = Math.cos(ang) * r;
      y = Math.sin(ang) * r * 0.72;
    } else {
      // ground: a receding survey grid, the floor of the space
      var gz = 6 - Math.random() * DEPTH;
      var gx = (Math.random() * 2 - 1) * (8 + gz * -0.16);
      z = gz; x = gx; y = -2.6 + Math.sin(gz * 0.06) * 0.25;
    }
    pos[i * 3] = x; pos[i * 3 + 1] = y; pos[i * 3 + 2] = z;
    var pick = Math.random();
    if (i % 5 === 4) { col[i * 3] = 1.0; col[i * 3 + 1] = 0.42; col[i * 3 + 2] = 0.18; }
    else if (pick < 0.06) { col[i * 3] = 1.0; col[i * 3 + 1] = 0.35; col[i * 3 + 2] = 0.12; }
    else if (pick < 0.24) { col[i * 3] = 0.42; col[i * 3 + 1] = 0.40; col[i * 3 + 2] = 0.37; }
    else { col[i * 3] = 0.88; col[i * 3 + 1] = 0.86; col[i * 3 + 2] = 0.82; }
    seed[i] = Math.random();
  }

  var vs = [
    'attribute vec3 aPos; attribute vec3 aCol; attribute float aSeed;',
    'uniform mat4 uProj, uView; uniform float uTime;',
    'varying vec3 vCol; varying float vFog; varying vec2 vScreen;',
    'void main(){',
    '  vec3 p = aPos;',
    '  p.x += sin(uTime*0.16 + aSeed*6.283 + p.z*0.05)*0.32;',
    '  p.y += cos(uTime*0.13 + aSeed*6.283 + p.z*0.04)*0.28;',
    '  vec4 mv = uView * vec4(p, 1.0);',
    '  gl_Position = uProj * mv;',
    '  float d = -mv.z;',
    '  gl_PointSize = clamp((1.6 + aSeed*2.0) * 64.0 / max(d, 0.1), 0.8, 11.0);',
    '  vCol = aCol;',
    '  vFog = smoothstep(95.0, 14.0, d) * smoothstep(0.6, 4.0, d) * 0.85;',
    '  vScreen = gl_Position.xy / max(gl_Position.w, 0.001);',
    '}'
  ].join('\n');

  var fs = [
    'precision mediump float;',
    'varying vec3 vCol; varying float vFog; varying vec2 vScreen;',
    'uniform float uAberr;',
    'void main(){',
    '  vec2 c = gl_PointCoord - 0.5;',
    '  float a = smoothstep(0.5, 0.1, length(c));',
    '  if (a <= 0.002) discard;',
    '  float ab = uAberr * (0.004 + 0.02*length(vScreen));',
    '  float rr = smoothstep(0.5, 0.1, length(c - vec2(ab, 0.0)));',
    '  float bb = smoothstep(0.5, 0.1, length(c + vec2(ab, 0.0)));',
    '  vec3 col = vec3(vCol.r*rr, vCol.g*a, vCol.b*bb);',
    '  gl_FragColor = vec4(col, a*vFog);',
    '}'
  ].join('\n');

  function sh(type, src) {
    var s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s));
    return s;
  }
  var prog = gl.createProgram();
  gl.attachShader(prog, sh(gl.VERTEX_SHADER, vs));
  gl.attachShader(prog, sh(gl.FRAGMENT_SHADER, fs));
  gl.linkProgram(prog);
  if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(prog));
  gl.useProgram(prog);

  function buf(data, name, size) {
    var b = gl.createBuffer();
    gl.bindBuffer(gl.ARRAY_BUFFER, b);
    gl.bufferData(gl.ARRAY_BUFFER, data, gl.STATIC_DRAW);
    var loc = gl.getAttribLocation(prog, name);
    gl.enableVertexAttribArray(loc);
    gl.vertexAttribPointer(loc, size, gl.FLOAT, false, 0, 0);
    return b;
  }
  buf(pos, 'aPos', 3); buf(col, 'aCol', 3); buf(seed, 'aSeed', 1);

  var uProj = gl.getUniformLocation(prog, 'uProj');
  var uView = gl.getUniformLocation(prog, 'uView');
  var uTime = gl.getUniformLocation(prog, 'uTime');
  var uAberr = gl.getUniformLocation(prog, 'uAberr');

  gl.enable(gl.BLEND);
  gl.blendFunc(gl.SRC_ALPHA, gl.ONE);
  gl.clearColor(0.043, 0.039, 0.035, 1);

  /* ---------- maths ---------- */
  function perspective(fovy, aspect, near, far) {
    var f = 1 / Math.tan(fovy / 2), nf = 1 / (near - far);
    return new Float32Array([f / aspect, 0, 0, 0, 0, f, 0, 0, 0, 0, (far + near) * nf, -1, 0, 0, 2 * far * near * nf, 0]);
  }
  function lookAt(eye, center, up) {
    var zx = eye[0] - center[0], zy = eye[1] - center[1], zz = eye[2] - center[2];
    var l = Math.hypot(zx, zy, zz) || 1; zx /= l; zy /= l; zz /= l;
    var xx = up[1] * zz - up[2] * zy, xy = up[2] * zx - up[0] * zz, xz = up[0] * zy - up[1] * zx;
    l = Math.hypot(xx, xy, xz) || 1; xx /= l; xy /= l; xz /= l;
    var yx = zy * xz - zz * xy, yy = zz * xx - zx * xz, yz = zx * xy - zy * xx;
    return new Float32Array([
      xx, yx, zx, 0, xy, yy, zy, 0, xz, yz, zz, 0,
      -(xx * eye[0] + xy * eye[1] + xz * eye[2]),
      -(yx * eye[0] + yy * eye[1] + yz * eye[2]),
      -(zx * eye[0] + zy * eye[1] + zz * eye[2]), 1
    ]);
  }

  /* ---------- state ---------- */
  var dpr = Math.min(window.devicePixelRatio || 1, mobile ? 1.5 : 1.75);
  var W = 0, H = 0;
  function resize() {
    W = canvas.clientWidth; H = canvas.clientHeight;
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    gl.viewport(0, 0, canvas.width, canvas.height);
  }
  resize();
  window.addEventListener('resize', function () { dpr = Math.min(window.devicePixelRatio || 1, mobile ? 1.5 : 1.75); resize(); if (reduce) draw(0); });

  var px = 0, py = 0, tx = 0, ty = 0;
  window.addEventListener('pointermove', function (e) {
    tx = (e.clientX / window.innerWidth) * 2 - 1;
    ty = (e.clientY / window.innerHeight) * 2 - 1;
  }, { passive: true });

  function progress() {
    var max = document.documentElement.scrollHeight - window.innerHeight;
    return max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
  }

  var start = performance.now();
  function draw(now) {
    var t = (now - start) / 1000;
    px += (tx - px) * 0.045; py += (ty - py) * 0.045;
    var p = progress();
    var ease = p < 0.5 ? 2 * p * p : 1 - Math.pow(-2 * p + 2, 2) / 2;
    var eye = [px * 1.6, -py * 1.1, -ease * TRAVEL];
    var roll = ease * 0.55 + px * 0.06;
    var target = [2.6 + px * 3.0, -1.1 - py * 2.0, -ease * TRAVEL - 26];
    var up = [Math.sin(roll), Math.cos(roll), 0];
    var proj = perspective(62 * Math.PI / 180, W / H, 0.1, 400);
    var view = lookAt(eye, target, up);
    gl.clear(gl.COLOR_BUFFER_BIT);
    gl.uniformMatrix4fv(uProj, false, proj);
    gl.uniformMatrix4fv(uView, false, view);
    gl.uniform1f(uTime, reduce ? 0 : t);
    gl.uniform1f(uAberr, mobile ? 0.35 : 0.7);
    gl.drawArrays(gl.POINTS, 0, COUNT);
    window.__spaceFrames = (window.__spaceFrames || 0) + 1;
  }

  if (reduce) {
    draw(performance.now());
    window.addEventListener('scroll', function () { draw(performance.now()); }, { passive: true });
    return;
  }

  var running = true, raf = 0;
  function loop(now) {
    if (!running) return;
    draw(now);
    raf = requestAnimationFrame(loop);
  }
  document.addEventListener('visibilitychange', function () {
    if (document.hidden) { running = false; cancelAnimationFrame(raf); }
    else if (!running) { running = true; raf = requestAnimationFrame(loop); }
  });
  raf = requestAnimationFrame(loop);
})();
