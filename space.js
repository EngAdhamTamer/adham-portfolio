/* space.js — Sculptural 3D LiDAR Topographic Depth Field (hand-written WebGL, zero dependencies).
   An atmospheric undulating point-cloud terrain + depth contours that glides smoothly with scroll & cursor. */
(function () {
  var canvas = document.getElementById('space');
  if (!canvas) return;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var gl = canvas.getContext('webgl', { antialias: false, alpha: false, powerPreference: 'high-performance' })
        || canvas.getContext('experimental-webgl', { antialias: false, alpha: false });
  if (!gl) { document.documentElement.classList.add('no-webgl'); return; }

  var mobile = window.matchMedia('(max-width: 820px)').matches;
  var COLS = mobile ? 66 : 112;
  var ROWS = mobile ? 64 : 88;
  var TERRAIN_COUNT = COLS * ROWS;
  var RING_COUNT = mobile ? 420 : 960;
  var COUNT = TERRAIN_COUNT + RING_COUNT;
  var DEPTH = 165;
  var TRAVEL = 92;

  var pos = new Float32Array(COUNT * 3);
  var col = new Float32Array(COUNT * 3);
  var seed = new Float32Array(COUNT);

  var idx = 0;
  for (var r = 0; r < ROWS; r++) {
    var v = r / (ROWS - 1);
    var z = 8 - v * DEPTH;
    for (var c = 0; c < COLS; c++) {
      var u = c / (COLS - 1) - 0.5;
      var x = u * (34 + v * 28);
      // Organic dual-ridge topographic canyon inspired by LiDAR elevation sweeps
      var valley = Math.pow(Math.abs(u * 2.1), 1.65) * 4.2;
      var ridge = Math.sin(x * 0.16 + z * 0.065) * 1.35 + Math.cos(x * 0.09 - z * 0.09) * 1.1;
      var y = -3.8 + valley + ridge;

      pos[idx * 3] = x;
      pos[idx * 3 + 1] = y;
      pos[idx * 3 + 2] = z;

      // Subtle elevation contour bands: vermilion crests, warm alabaster slopes, basalt floor
      var contour = Math.abs(((y + 4.0) * 1.35) % 1.0 - 0.5);
      if (contour < 0.045 && Math.abs(u) > 0.14) {
        col[idx * 3] = 1.0; col[idx * 3 + 1] = 0.37; col[idx * 3 + 2] = 0.13;
      } else if (y > 0.5) {
        col[idx * 3] = 0.90; col[idx * 3 + 1] = 0.87; col[idx * 3 + 2] = 0.82;
      } else {
        col[idx * 3] = 0.44; col[idx * 3 + 1] = 0.41; col[idx * 3 + 2] = 0.38;
      }
      seed[idx] = Math.random();
      idx++;
    }
  }

  // Sparse LiDAR depth arcs sweeping softly overhead
  for (var k = 0; k < RING_COUNT; k++) {
    var arc = Math.floor(k / 40);
    var rz = -6 - arc * 6.5;
    var ang = (Math.random() - 0.5) * Math.PI * 1.15;
    var rad = 8.5 + (arc % 5) * 1.4;
    pos[idx * 3] = Math.sin(ang) * rad;
    pos[idx * 3 + 1] = Math.cos(ang) * rad * 0.52 + 0.6;
    pos[idx * 3 + 2] = rz;
    col[idx * 3] = 1.0; col[idx * 3 + 1] = 0.38; col[idx * 3 + 2] = 0.14;
    seed[idx] = 0.6 + Math.random() * 0.4;
    idx++;
  }

  var vs = [
    'attribute vec3 aPos; attribute vec3 aCol; attribute float aSeed;',
    'uniform mat4 uProj, uView; uniform float uTime; uniform float uAccent;',
    'varying vec3 vCol; varying float vFog;',
    'void main(){',
    '  vec3 p = aPos;',
    '  float wave = sin(uTime * 0.38 + p.x * 0.11 + p.z * 0.08) * 0.34;',
    '  p.y += wave;',
    '  vec4 mv = uView * vec4(p, 1.0);',
    '  gl_Position = uProj * mv;',
    '  float d = -mv.z;',
    '  gl_PointSize = clamp((1.35 + aSeed * 1.45) * 44.0 / max(d, 0.2), 0.7, 6.2);',
    '  float isHot = step(0.95, aCol.r) * (1.0 - step(0.5, aCol.b));',
    '  vCol = mix(aCol, aCol * (1.0 + uAccent * 0.55), isHot);',
    '  vFog = smoothstep(105.0, 14.0, d) * smoothstep(1.2, 6.0, d) * 0.52;',
    '}'
  ].join('\n');

  var fs = [
    'precision mediump float;',
    'varying vec3 vCol; varying float vFog;',
    'void main(){',
    '  vec2 c = gl_PointCoord - 0.5;',
    '  float a = smoothstep(0.5, 0.12, length(c));',
    '  if (a <= 0.004) discard;',
    '  gl_FragColor = vec4(vCol, a * vFog);',
    '}'
  ].join('\n');

  function sh(type, src) {
    var s = gl.createShader(type);
    gl.shaderSource(s, src);
    gl.compileShader(s);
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
  buf(pos, 'aPos', 3);
  buf(col, 'aCol', 3);
  buf(seed, 'aSeed', 1);

  var uProj = gl.getUniformLocation(prog, 'uProj');
  var uView = gl.getUniformLocation(prog, 'uView');
  var uTime = gl.getUniformLocation(prog, 'uTime');
  var uAccent = gl.getUniformLocation(prog, 'uAccent');

  gl.enable(gl.BLEND);
  gl.blendFunc(gl.SRC_ALPHA, gl.ONE);
  gl.clearColor(0.039, 0.035, 0.031, 1);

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

  var dpr = Math.min(window.devicePixelRatio || 1, mobile ? 1.4 : 1.75);
  var W = 1, H = 1;
  function resize() {
    W = canvas.clientWidth || window.innerWidth;
    H = canvas.clientHeight || window.innerHeight;
    canvas.width = Math.round(W * dpr);
    canvas.height = Math.round(H * dpr);
    gl.viewport(0, 0, canvas.width, canvas.height);
  }
  resize();
  window.addEventListener('resize', function () {
    dpr = Math.min(window.devicePixelRatio || 1, mobile ? 1.4 : 1.75);
    resize();
    if (reduce) draw(performance.now());
  });

  var px = 0, py = 0, tx = 0, ty = 0;
  var accentTarget = 0, accentVal = 0;
  window.__setSpaceMood = function (v) { accentTarget = v ? 1 : 0; };

  window.addEventListener('pointermove', function (e) {
    tx = (e.clientX / window.innerWidth) * 2 - 1;
    ty = (e.clientY / window.innerHeight) * 2 - 1;
  }, { passive: true });

  function progress() {
    var max = document.documentElement.scrollHeight - window.innerHeight;
    return max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
  }

  var start = performance.now();
  var smoothP = progress();

  function draw(now) {
    var t = (now - start) / 1000;
    px += (tx - px) * 0.04;
    py += (ty - py) * 0.04;
    accentVal += (accentTarget - accentVal) * 0.06;

    var p = progress();
    smoothP += (p - smoothP) * 0.08;
    var zPos = -smoothP * TRAVEL;

    var eye = [px * 2.2, 1.9 - py * 1.0, zPos + 5];
    var target = [1.8 + px * 3.4, -1.6 - py * 1.4, zPos - 26];
    var roll = px * 0.035 + smoothP * 0.14;
    var up = [Math.sin(roll), Math.cos(roll), 0];

    var proj = perspective(56 * Math.PI / 180, W / Math.max(H, 1), 0.1, 360);
    var view = lookAt(eye, target, up);

    gl.clear(gl.COLOR_BUFFER_BIT);
    gl.uniformMatrix4fv(uProj, false, proj);
    gl.uniformMatrix4fv(uView, false, view);
    gl.uniform1f(uTime, reduce ? 0 : t);
    gl.uniform1f(uAccent, accentVal);
    gl.drawArrays(gl.POINTS, 0, COUNT);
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
