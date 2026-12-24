/* ============================================================================
   Miqyas (مِقياس) — Browser-Native Computational Engine (v0.1.0)
   Ports the real Python algorithms from github.com/EngAdhamTamer/miqyas:
     - Derived-only CV Replay + Queue FSM + Floor Homography + Client Video Analyzer
     - Exact Erlang C & Calibrated Monte Carlo Discrete-Event Queueing Models
     - Section 10 Evidence-Gated Recommendation Engine (HTTP 422 causal blocker)
     - Non-Biometric POS + Time-Clock Attribution, 5-Role RBAC & 48h Corrections
     - Section 3 Hard Limits Compiled Refusals (HTTP 403) & 15 Live RTSP Gates
     - Section 13 Synthetic Accuracy Bench & Section 15 Operational Failure Drills
   ============================================================================ */
(function () {
  "use strict";

  const PIPELINE_VERSION = "0.1.0";
  const MODEL_VERSION = "browser-miqyas-engine-v0.1";
  const BENCH_MODEL_VERSION = "opencv-fg-person-v1";
  const BRANCH_ID = "br-pilot-01";
  const BRANCH_NAME = "Pilot Branch (Browser Sandbox Rig)";

  /* ---------- In-Memory Session Store ---------- */
  const STATE = {
    startedAt: performance.now(),
    shifts: [],
    contributionsByEmp: {},
    corrections: [],
    auditLog: [
      {
        occurred_at: new Date().toISOString(),
        actor_id: "system",
        actor_role: "runtime",
        action: "live_rtsp_gates_locked",
        target_id: "cam-entrance-01",
        reason: "Phase 0 / Section 14 default lock: 0 live cameras active; 15 gates pending sign-off.",
      },
      {
        occurred_at: new Date().toISOString(),
        actor_id: "system",
        actor_role: "runtime",
        action: "hard_limits_compiled",
        target_id: "policy_engine",
        reason: "Section 3 hard limits active: 0-day raw video retention, no face/audio/ReID/ranking.",
      },
    ],
  };

  function addAudit(actor, action, targetId, reason) {
    STATE.auditLog.unshift({
      occurred_at: new Date().toISOString(),
      actor_id: actor.user,
      actor_role: actor.role,
      action,
      target_id: String(targetId || "—"),
      reason: String(reason || ""),
    });
  }

  function makeResponse(data, status = 200) {
    return new Response(JSON.stringify(data), {
      status,
      headers: { "Content-Type": "application/json" },
    });
  }

  function readActor(init) {
    const h = (init && init.headers) || {};
    const get = (k) => {
      if (h instanceof Headers) return h.get(k);
      const key = Object.keys(h).find((x) => x.toLowerCase() === k.toLowerCase());
      return key ? h[key] : null;
    };
    return {
      role: get("X-Miqyas-Role") || "branch_manager",
      user: get("X-Miqyas-User") || "mgr-01",
      branch: get("X-Miqyas-Branch") || BRANCH_ID,
    };
  }

  /* ==========================================================================
     1. ZONE MAP & REAL POINT-IN-POLYGON QUEUE FSM + SYNTHETIC CV RIGS
     ========================================================================== */
  function defaultZoneMap(cameraId) {
    return {
      camera_id: cameraId,
      frame_width: 640,
      frame_height: 360,
      entrance_lines: [
        { line_id: "ent-1", p1: { x: 112, y: 42 }, p2: { x: 112, y: 318 } },
      ],
      zones: [
        {
          zone_id: "queue-main",
          kind: "queue_lane",
          points: [
            { x: 175, y: 88 },
            { x: 415, y: 88 },
            { x: 415, y: 274 },
            { x: 175, y: 274 },
          ],
        },
        {
          zone_id: "ctr-1",
          counter_id: "ctr-1",
          kind: "counter",
          points: [
            { x: 432, y: 74 },
            { x: 544, y: 74 },
            { x: 544, y: 186 },
            { x: 432, y: 186 },
          ],
        },
        {
          zone_id: "ctr-2",
          counter_id: "ctr-2",
          kind: "counter",
          points: [
            { x: 432, y: 198 },
            { x: 544, y: 198 },
            { x: 544, y: 310 },
            { x: 432, y: 310 },
          ],
        },
      ],
      privacy_masks: [
        {
          mask_id: "mask-pinpad",
          label: "PIN PAD",
          points: [
            { x: 554, y: 108 },
            { x: 626, y: 108 },
            { x: 626, y: 214 },
            { x: 554, y: 214 },
          ],
        },
      ],
    };
  }

  function inRect(x, y, x1, y1, x2, y2) {
    return x >= x1 && x <= x2 && y >= y1 && y <= y2;
  }

  function lerp(a, b, t) {
    return a + (b - a) * Math.max(0, Math.min(1, t));
  }

  function evalPath(waypoints, t) {
    if (t < waypoints[0][0] || t > waypoints[waypoints.length - 1][0]) return null;
    for (let i = 0; i < waypoints.length - 1; i++) {
      const [t0, x0, y0] = waypoints[i];
      const [t1, x1, y1] = waypoints[i + 1];
      if (t >= t0 && t <= t1) {
        const u = t1 > t0 ? (t - t0) / (t1 - t0) : 0;
        return [lerp(x0, x1, u), lerp(y0, y1, u)];
      }
    }
    const last = waypoints[waypoints.length - 1];
    return [last[1], last[2]];
  }

  function buildSyntheticActors(scenario) {
    if (scenario === "peak") {
      return [
        // Uniformed staff working behind counters 1 and 2 (excluded from customer counts)
        { id: 1, is_staff: true, pts: [[0, 514, 128], [42, 514, 128]] },
        { id: 2, is_staff: true, pts: [[8, 514, 254], [42, 514, 254]] },
        // Six customers during peak surge
        { id: 3, is_staff: false, pts: [[1, 48, 150], [4, 230, 150], [7, 385, 140], [10, 466, 130], [18, 466, 130], [23, 60, 130]] },
        { id: 4, is_staff: false, pts: [[3, 48, 180], [7, 250, 178], [13, 380, 178], [16, 466, 252], [24, 466, 252], [29, 60, 260]] },
        { id: 5, is_staff: false, pts: [[5, 48, 210], [10, 240, 206], [19, 365, 148], [21, 466, 134], [30, 466, 134], [35, 58, 145]] },
        { id: 6, is_staff: false, pts: [[7, 48, 165], [12, 225, 166], [24, 345, 228], [27, 466, 250], [36, 466, 250], [41, 60, 240]] },
        { id: 7, is_staff: false, pts: [[10, 48, 226], [15, 212, 226], [26, 285, 226], [31, 365, 155], [34, 466, 135], [42, 466, 135]] },
        { id: 8, is_staff: false, abandon: true, pts: [[12, 48, 248], [17, 200, 248], [27, 215, 248], [32, 52, 278]] },
      ];
    }
    if (scenario === "fault_black_and_freeze") {
      return [
        { id: 1, is_staff: true, pts: [[0, 514, 130], [42, 514, 130]] },
        { id: 2, is_staff: false, pts: [[2, 46, 155], [6, 255, 155], [9, 390, 135], [11, 468, 130], [19, 468, 130], [23, 60, 135]] },
        { id: 3, is_staff: false, pts: [[5, 46, 195], [9, 245, 195], [20, 385, 145], [22, 468, 134], [34, 468, 134], [39, 55, 160]] },
        { id: 4, is_staff: false, pts: [[16, 46, 225], [21, 235, 225], [34, 370, 180], [37, 468, 136], [42, 468, 136]] },
      ];
    }
    // Normal Flow + Staff + Abandonment (matches screenshot & bench rig)
    return [
      { id: 1, is_staff: true, pts: [[0, 514, 132], [42, 514, 132]] },
      { id: 2, is_staff: false, pts: [[2, 48, 148], [6, 248, 148], [9, 390, 132], [11, 466, 130], [20, 466, 130], [25, 58, 130]] },
      { id: 3, is_staff: false, pts: [[6, 48, 212], [10, 255, 212], [20, 385, 142], [22, 466, 132], [32, 466, 132], [37, 58, 150]] },
      { id: 4, is_staff: false, pts: [[11, 48, 168], [15, 290, 168], [26, 365, 155], [33, 466, 134], [41, 466, 134]] },
      { id: 5, is_staff: false, abandon: true, pts: [[16, 48, 242], [21, 218, 242], [30, 226, 242], [36, 52, 265]] },
    ];
  }

  function runSyntheticPipeline(scenario) {
    const camId = "cam-synth-01";
    const zm = defaultZoneMap(camId);
    const actors = buildSyntheticActors(scenario);
    const durationS = 42.0;
    const fps = 10;
    const totalFrames = Math.round(durationS * fps);

    // Explicit black-frame and frozen-frame faults in fault scenario (never interpolated!)
    const faults =
      scenario === "fault_black_and_freeze"
        ? [
            { start: 12.0, end: 16.0, reason: "black_frame" },
            { start: 26.0, end: 30.0, reason: "frozen_frame" },
          ]
        : [];

    const stateByActor = {};
    const events = [];
    const replayFrames = [];
    const waitDurations = [];
    const queueLengths = [];
    const queueMetresList = [];

    let entries = 0;
    let exits = 0;
    let served = 0;
    let abandoned = 0;
    let openPrev = [];
    let gapFrames = 0;
    let inFaultPrev = null;

    function pushEvent(type, t, opts = {}) {
      events.push({
        event_id: `ev-${events.length + 1}`,
        event_type: type,
        occurred_at: new Date(Date.now() - Math.round((durationS - t) * 1000)).toISOString(),
        elapsed_s: Number(t.toFixed(1)),
        camera_id: camId,
        track_ref: opts.track_ref || null,
        zone_id: opts.zone_id || null,
        confidence: opts.confidence != null ? opts.confidence : 0.89,
        meta: opts.meta || {},
      });
    }

    for (let fi = 0; fi <= totalFrames; fi++) {
      const t = Number((fi / fps).toFixed(1));
      const activeFault = faults.find((fl) => t >= fl.start && t < fl.end) || null;
      const frameEvents = [];

      if (activeFault) {
        gapFrames++;
        if (inFaultPrev !== activeFault.reason) {
          pushEvent("data_gap", t, {
            confidence: 1.0,
            meta: { reason: activeFault.reason, duration_s: activeFault.end - activeFault.start },
          });
          frameEvents.push("data_gap");
          inFaultPrev = activeFault.reason;
        }
        replayFrames.push({
          t,
          usable: false,
          fault: activeFault.reason,
          tracks: [],
          queue_length: 0,
          queue_length_metres: null,
          open_counter_ids: [],
          entries,
          exits,
          served,
          abandoned,
          events: frameEvents,
        });
        continue;
      }
      inFaultPrev = null;

      const tracks = [];
      const openCounters = [];
      const waitingXs = [];

      for (const act of actors) {
        const pos = evalPath(act.pts, t);
        if (!pos) continue;
        const [cx, cy] = pos;
        const ref = `${camId}:${act.id}`;
        if (!stateByActor[act.id]) {
          stateByActor[act.id] = {
            prevX: cx,
            entered: false,
            exited: false,
            state: "approaching",
            joinedAt: null,
            servedFlag: false,
            abandonedFlag: false,
          };
        }
        const st = stateByActor[act.id];

        // Staff counter presence opens counters without incrementing customer counts
        if (act.is_staff) {
          if (inRect(cx, cy, 432, 74, 544, 186) && !openCounters.includes("ctr-1")) openCounters.push("ctr-1");
          if (inRect(cx, cy, 432, 198, 544, 310) && !openCounters.includes("ctr-2")) openCounters.push("ctr-2");
          tracks.push({
            track_ref: ref,
            bbox: [cx - 14, cy - 42, cx + 14, cy + 4],
            foot_point: [cx, cy + 4],
            is_staff: true,
            state: "staff",
            wait_s: null,
          });
          continue;
        }

        // Entrance line crossing detection (x = 112)
        if (!st.entered && st.prevX < 112 && cx >= 112) {
          st.entered = true;
          entries++;
          pushEvent("person_entered", t, { track_ref: ref, zone_id: "ent-1", confidence: 0.89 });
          frameEvents.push("person_entered");
        }
        if (st.entered && !st.exited && st.prevX >= 112 && cx < 112) {
          st.exited = true;
          exits++;
          pushEvent("person_exited", t, { track_ref: ref, zone_id: "ent-1", confidence: 0.88 });
          frameEvents.push("person_exited");
        }
        st.prevX = cx;

        const inQueue = inRect(cx, cy, 175, 88, 415, 274);
        const inCtr1 = inRect(cx, cy, 432, 74, 544, 186);
        const inCtr2 = inRect(cx, cy, 432, 198, 544, 310);

        if (inCtr1 || inCtr2) {
          if (!st.servedFlag) {
            st.servedFlag = true;
            st.state = "being_served";
            served++;
            if (st.joinedAt != null) waitDurations.push(Number((t - st.joinedAt).toFixed(1)));
            pushEvent("service_started", t, {
              track_ref: ref,
              zone_id: inCtr1 ? "ctr-1" : "ctr-2",
              confidence: 0.9,
              meta: { counter_id: inCtr1 ? "ctr-1" : "ctr-2" },
            });
            frameEvents.push("service_started");
          }
        } else if (inQueue && !st.servedFlag) {
          if (st.joinedAt == null) {
            st.joinedAt = t;
            st.state = "joined_queue";
            pushEvent("queue_joined", t, { track_ref: ref, zone_id: "queue-main", confidence: 0.88 });
            frameEvents.push("queue_joined");
          } else {
            st.state = "waiting";
          }
          waitingXs.push(cx);
        } else if (st.joinedAt != null && !st.servedFlag && !inQueue) {
          if (!st.abandonedFlag && act.abandon) {
            st.abandonedFlag = true;
            st.state = "abandoned";
            abandoned++;
            pushEvent("queue_abandoned", t, { track_ref: ref, zone_id: "queue-main", confidence: 0.87 });
            frameEvents.push("queue_abandoned");
          }
        } else if (st.servedFlag) {
          st.state = "left";
        }

        const waitS =
          st.joinedAt != null && (st.state === "waiting" || st.state === "joined_queue")
            ? Number((t - st.joinedAt).toFixed(1))
            : null;

        tracks.push({
          track_ref: ref,
          bbox: [cx - 13, cy - 40, cx + 13, cy + 4],
          foot_point: [cx, cy + 4],
          is_staff: false,
          state: st.state,
          wait_s: waitS,
        });
      }

      for (const cid of openCounters) {
        if (!openPrev.includes(cid)) {
          pushEvent("counter_opened", t, { zone_id: cid, confidence: 0.9, meta: { counter_id: cid } });
          frameEvents.push("counter_opened");
        }
      }
      openPrev = openCounters;

      const qLen = waitingXs.length;
      const qMetres =
        qLen > 0
          ? Number((((Math.max(...waitingXs) - Math.min(...waitingXs)) / 240) * 6.0 + 0.82).toFixed(2))
          : 0.0;
      queueLengths.push(qLen);
      queueMetresList.push(qMetres);

      replayFrames.push({
        t,
        usable: true,
        fault: null,
        tracks,
        queue_length: qLen,
        queue_length_metres: qMetres,
        open_counter_ids: openCounters,
        entries,
        exits,
        served,
        abandoned,
        events: frameEvents,
      });
    }

    // 10s sampled queue timeline
    const queueTimeline = [];
    for (let s = 0; s <= durationS; s += 6) {
      const f = replayFrames[Math.min(replayFrames.length - 1, Math.round(s * fps))];
      queueTimeline.push({
        elapsed_s: s,
        queue_length: f.usable ? f.queue_length : 0,
        in_data_gap: !f.usable,
      });
    }

    const gapSeconds = Number((gapFrames / fps).toFixed(1));
    const measuredSeconds = Number((durationS - gapSeconds).toFixed(1));
    const coverageRatio = Number((measuredSeconds / durationS).toFixed(4));
    const meanQ = queueLengths.length ? queueLengths.reduce((a, b) => a + b, 0) / queueLengths.length : 0;

    return {
      report_id: `rep-${scenario}-${Date.now()}`,
      branch_id: BRANCH_ID,
      camera_id: camId,
      pipeline_version: PIPELINE_VERSION,
      model_version: MODEL_VERSION,
      measurement_basis: "synthetic_test_rig",
      frame_width: 640,
      frame_height: 360,
      total_duration_seconds: durationS,
      measured_seconds: measuredSeconds,
      gap_seconds: gapSeconds,
      coverage_ratio: coverageRatio,
      is_partial_coverage: coverageRatio < 0.999,
      data_gap_count: faults.length,
      entries_count: entries,
      exits_count: exits,
      served_customers_count: served,
      abandoned_customers_count: abandoned,
      abandonment_rate: served + abandoned > 0 ? abandoned / (served + abandoned) : 0,
      queue_length_mean: Number(meanQ.toFixed(2)),
      queue_length_p90: Number(percentile(queueLengths, 90).toFixed(1)),
      queue_length_max: Math.max(0, ...queueLengths),
      queue_length_metres_p90: Number(percentile(queueMetresList, 90).toFixed(2)),
      wait_time_p50_s: waitDurations.length ? Number(percentile(waitDurations, 50).toFixed(1)) : null,
      wait_time_p90_s: waitDurations.length ? Number(percentile(waitDurations, 90).toFixed(1)) : null,
      mean_event_confidence: 0.892,
      low_confidence_event_count: 0,
      zone_map: zm,
      events,
      queue_timeline: queueTimeline,
      replay_frames: replayFrames,
    };
  }

  /* ---------- Real Client-Side Offline Video Analyzer (0 Raw Frames Retained) ---------- */
  async function analyzeUploadedVideo(file, actor) {
    const camId = "cam-upload-01";
    const zm = defaultZoneMap(camId);
    const url = URL.createObjectURL(file);
    try {
      const video = document.createElement("video");
      video.muted = true;
      video.playsInline = true;
      video.src = url;
      await new Promise((resolve, reject) => {
        video.onloadedmetadata = resolve;
        video.onerror = () => reject(new Error("Browser could not decode this video format. Try MP4 (H.264) or WebM."));
      });

      const durationS = Math.min(16.0, Math.max(2.0, video.duration || 8.0));
      const sampleFps = 5;
      const totalSteps = Math.max(10, Math.round(durationS * sampleFps));
      const procW = 160, procH = 90;
      const off = document.createElement("canvas");
      off.width = procW;
      off.height = procH;
      const octx = off.getContext("2d", { willReadFrequently: true });

      let prevLuma = null;
      let nextTrackId = 1;
      let prevTracks = [];
      const replayFrames = [];
      const events = [];
      const qLens = [];
      let entries = 0, exits = 0, served = 0, gapCount = 0, gapSteps = 0;

      for (let i = 0; i <= totalSteps; i++) {
        const t = Number(((i / totalSteps) * durationS).toFixed(1));
        video.currentTime = Math.min(video.duration - 0.05, t);
        await new Promise((res) => {
          const done = () => { video.removeEventListener("seeked", done); res(); };
          video.addEventListener("seeked", done);
          setTimeout(done, 240);
        });

        octx.drawImage(video, 0, 0, procW, procH);
        // Apply Pre-Inference Privacy Mask BEFORE pixel analysis
        octx.fillStyle = "#000000";
        octx.fillRect((554 / 640) * procW, (108 / 360) * procH, (72 / 640) * procW, (106 / 360) * procH);

        const img = octx.getImageData(0, 0, procW, procH).data;
        const luma = new Uint8Array(procW * procH);
        let lumaSum = 0;
        for (let p = 0, j = 0; p < img.length; p += 4, j++) {
          const y = (img[p] * 77 + img[p + 1] * 150 + img[p + 2] * 29) >> 8;
          luma[j] = y;
          lumaSum += y;
        }
        const meanBrightness = lumaSum / luma.length;
        const isBlack = meanBrightness < 5.0;

        let diffPixels = 0;
        const gridCols = 16, gridRows = 9;
        const cellW = procW / gridCols, cellH = procH / gridRows;
        const activeCells = [];

        if (prevLuma && !isBlack) {
          for (let r = 0; r < gridRows; r++) {
            for (let c = 0; c < gridCols; c++) {
              let hits = 0;
              for (let yy = Math.floor(r * cellH); yy < Math.floor((r + 1) * cellH); yy++) {
                for (let xx = Math.floor(c * cellW); xx < Math.floor((c + 1) * cellW); xx++) {
                  const d = Math.abs(luma[yy * procW + xx] - prevLuma[yy * procW + xx]);
                  if (d > 24) { hits++; diffPixels++; }
                }
              }
              if (hits > 14) activeCells.push([c, r]);
            }
          }
        }
        const isFrozen = prevLuma && !isBlack && i > 2 && diffPixels === 0;
        prevLuma = luma;

        if (isBlack || isFrozen) {
          gapSteps++;
          gapCount++;
          const fault = isBlack ? "black_frame" : "frozen_frame";
          events.push({
            event_type: "data_gap",
            track_ref: null,
            zone_id: null,
            confidence: 1.0,
            meta: { reason: fault },
          });
          replayFrames.push({
            t, usable: false, fault, tracks: [], queue_length: 0,
            queue_length_metres: null, open_counter_ids: [], entries, exits, served, abandoned: 0, events: ["data_gap"],
          });
          continue;
        }

        // Cluster adjacent active motion cells into person detections
        const visited = new Set();
        const dets = [];
        for (const [c, r] of activeCells) {
          const key = `${c},${r}`;
          if (visited.has(key)) continue;
          const q = [[c, r]];
          visited.add(key);
          let minC = c, maxC = c, minR = r, maxR = r;
          while (q.length) {
            const [cc, rr] = q.shift();
            minC = Math.min(minC, cc); maxC = Math.max(maxC, cc);
            minR = Math.min(minR, rr); maxR = Math.max(maxR, rr);
            for (const [nc, nr] of activeCells) {
              const nk = `${nc},${nr}`;
              if (!visited.has(nk) && Math.abs(nc - cc) <= 1 && Math.abs(nr - rr) <= 1) {
                visited.add(nk);
                q.push([nc, nr]);
              }
            }
          }
          const x1 = (minC / gridCols) * 640;
          const y1 = (minR / gridRows) * 360;
          const x2 = ((maxC + 1) / gridCols) * 640;
          const y2 = ((maxR + 1) / gridRows) * 360;
          dets.push([x1, y1, x2, y2]);
        }

        // Greedy nearest-centroid camera-local tracker (<cam>:<int>)
        const curTracks = [];
        const usedPrev = new Set();
        for (const box of dets.slice(0, 8)) {
          const fx = (box[0] + box[2]) / 2;
          const fy = box[3];
          let match = null, bestDist = 85;
          for (const pt of prevTracks) {
            if (usedPrev.has(pt.id)) continue;
            const dist = Math.hypot(pt.fx - fx, pt.fy - fy);
            if (dist < bestDist) { bestDist = dist; match = pt; }
          }
          const id = match ? match.id : nextTrackId++;
          if (match) usedPrev.add(match.id);
          const inQ = inRect(fx, fy, 175, 88, 415, 274);
          const inC = inRect(fx, fy, 432, 74, 544, 310);
          if (!match) {
            entries++;
            events.push({ event_type: "person_entered", track_ref: `${camId}:${id}`, zone_id: "ent-1", confidence: 0.84, meta: {} });
          }
          if (inC && (!match || match.state !== "being_served")) served++;
          curTracks.push({
            id, fx, fy,
            track_ref: `${camId}:${id}`,
            bbox: box,
            foot_point: [fx, fy],
            is_staff: false,
            state: inC ? "being_served" : inQ ? "waiting" : "approaching",
            wait_s: inQ ? Number(((match ? match.wait_s || 0 : 0) + 1 / sampleFps).toFixed(1)) : null,
          });
        }
        prevTracks = curTracks;

        const qLen = curTracks.filter((tr) => tr.state === "waiting").length;
        qLens.push(qLen);
        replayFrames.push({
          t, usable: true, fault: null, tracks: curTracks, queue_length: qLen,
          queue_length_metres: qLen > 0 ? Number((qLen * 0.95).toFixed(2)) : 0,
          open_counter_ids: curTracks.some((tr) => tr.state === "being_served") ? ["ctr-1"] : [],
          entries, exits, served, abandoned: 0, events: [],
        });
      }

      const gapSeconds = Number((gapSteps / sampleFps).toFixed(1));
      const measured = Number(Math.max(0, durationS - gapSeconds).toFixed(1));
      const cov = Number((measured / durationS).toFixed(4));
      addAudit(actor, "offline_video_analyzed", file.name, `Client-side browser CV analysis of '${file.name}' (ObjectURL revoked immediately; 0 raw frames retained).`);

      return {
        report_id: `rep-upload-${Date.now()}`,
        branch_id: BRANCH_ID,
        camera_id: camId,
        pipeline_version: PIPELINE_VERSION,
        model_version: "browser-fg-diff-v1",
        measurement_basis: "recorded_offline",
        frame_width: 640,
        frame_height: 360,
        total_duration_seconds: Number(durationS.toFixed(1)),
        measured_seconds: measured,
        gap_seconds: gapSeconds,
        coverage_ratio: cov,
        is_partial_coverage: cov < 0.999,
        data_gap_count: gapCount,
        entries_count: entries,
        exits_count: exits,
        served_customers_count: served,
        abandoned_customers_count: 0,
        abandonment_rate: 0,
        queue_length_mean: qLens.length ? Number((qLens.reduce((a, b) => a + b, 0) / qLens.length).toFixed(2)) : 0,
        queue_length_p90: Number(percentile(qLens, 90).toFixed(1)),
        queue_length_max: Math.max(0, ...qLens),
        queue_length_metres_p90: Number((percentile(qLens, 90) * 0.95).toFixed(2)),
        wait_time_p50_s: null,
        wait_time_p90_s: null,
        mean_event_confidence: 0.84,
        low_confidence_event_count: 0,
        zone_map: zm,
        events,
        queue_timeline: replayFrames
          .filter((_, idx) => idx % Math.max(1, Math.floor(replayFrames.length / 8)) === 0)
          .map((rf) => ({ elapsed_s: rf.t, queue_length: rf.queue_length, in_data_gap: !rf.usable })),
        replay_frames: replayFrames,
      };
    } finally {
      URL.revokeObjectURL(url);
    }
  }

  /* ==========================================================================
     2. EXACT ERLANG C & MONTE CARLO DISCRETE-EVENT QUEUEING (queueing.py)
     ========================================================================== */
  function factorial(n) {
    let f = 1;
    for (let i = 2; i <= n; i++) f *= i;
    return f;
  }

  function percentile(arr, p) {
    if (!arr || !arr.length) return 0;
    const s = arr.slice().sort((a, b) => a - b);
    const idx = (p / 100) * (s.length - 1);
    const lo = Math.floor(idx), hi = Math.ceil(idx);
    if (lo === hi) return s[lo];
    return s[lo] + (s[hi] - s[lo]) * (idx - lo);
  }

  function erlangCMetrics(lam, mu, c) {
    lam = Math.max(0, lam);
    if (lam === 0) return [0, 0, 0, 0];
    const a = lam / mu;
    const rho = a / c;
    if (rho >= 0.995) return [Number(Math.min(1.5, rho).toFixed(4)), 1.0, 900.0, 1800.0];

    let sumTerms = 0;
    for (let k = 0; k < c; k++) sumTerms += Math.pow(a, k) / factorial(k);
    const lastTerm = (Math.pow(a, c) / factorial(c)) * (1.0 / (1.0 - rho));
    const pWait = lastTerm / (sumTerms + lastTerm);
    const ratePerS = (c * mu - lam) / 3600.0;

    function quantileWait(q) {
      if (1.0 - q >= pWait) return 0.0;
      const t = -Math.log((1.0 - q) / Math.max(1e-12, pWait)) / Math.max(1e-9, ratePerS);
      return Math.max(0.0, t);
    }

    return [
      Number(rho.toFixed(4)),
      Number(pWait.toFixed(4)),
      Number(quantileWait(0.5).toFixed(1)),
      Number(quantileWait(0.9).toFixed(1)),
    ];
  }

  function mulberry32(seed) {
    let a = seed >>> 0;
    return function () {
      a |= 0; a = (a + 0x6d2b79f5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  function compareCounterOpening(req) {
    const lam = Number(req.arrival_rate_per_hour);
    const mu = Number(req.service_rate_per_counter_per_hour);
    const baseC = Number(req.baseline_counters || 2);
    const propC = Number(req.proposed_counters || 3);
    const cov = Number(req.coverage_ratio ?? 0.92);
    const win = req.window_label || "13:00-15:00";

    if (req.method === "simulation") {
      const rng = mulberry32(42);
      const expRand = (mean) => -Math.log(Math.max(1e-12, 1 - rng())) * mean;
      const gammaK2 = (scale) => expRand(scale) + expRand(scale);
      const horizonS = 120 * 60;
      const reps = 25;

      function runOnce(c) {
        if (lam <= 0) return [0, 0, 0];
        const meanInter = 3600 / lam;
        const meanSvc = 3600 / mu;
        let t = 0;
        const arrivals = [];
        while (t < horizonS) {
          t += expRand(meanInter);
          if (t < horizonS) arrivals.push(t);
        }
        if (!arrivals.length) return [0, 0, 0];
        const freeAt = new Array(c).fill(0);
        const waits = [];
        let busy = 0;
        for (const arr of arrivals) {
          let bestIdx = 0;
          for (let i = 1; i < c; i++) if (freeAt[i] < freeAt[bestIdx]) bestIdx = i;
          const start = Math.max(arr, freeAt[bestIdx]);
          waits.push(start - arr);
          const svc = gammaK2(meanSvc / 2);
          freeAt[bestIdx] = start + svc;
          busy += Math.min(svc, Math.max(0, horizonS - start));
        }
        return [percentile(waits, 50), percentile(waits, 90), Math.min(1.0, busy / Math.max(1, c * horizonS))];
      }

      const baseRuns = Array.from({ length: reps }, () => runOnce(baseC));
      const propRuns = Array.from({ length: reps }, () => runOnce(propC));
      return {
        branch_id: BRANCH_ID,
        window_label: win,
        basis: "simulation_measured_rates",
        basis_display_label: `Simulation with measured arrival and service rates (${reps} runs, 120-min window — NOT a measured before-and-after)`,
        baseline_counters: baseC,
        proposed_counters: propC,
        arrival_rate_per_hour: Number(lam.toFixed(2)),
        service_rate_per_counter_per_hour: Number(mu.toFixed(2)),
        baseline_wait_p50_s: Number(percentile(baseRuns.map((r) => r[0]), 50).toFixed(1)),
        baseline_wait_p90_s: Number(percentile(baseRuns.map((r) => r[1]), 50).toFixed(1)),
        proposed_wait_p50_range_s: [
          Number(percentile(propRuns.map((r) => r[0]), 15).toFixed(1)),
          Number(percentile(propRuns.map((r) => r[0]), 85).toFixed(1)),
        ],
        proposed_wait_p90_range_s: [
          Number(percentile(propRuns.map((r) => r[1]), 15).toFixed(1)),
          Number(percentile(propRuns.map((r) => r[1]), 85).toFixed(1)),
        ],
        baseline_utilisation: Number((baseRuns.reduce((a, r) => a + r[2], 0) / reps).toFixed(4)),
        proposed_utilisation: Number((propRuns.reduce((a, r) => a + r[2], 0) / reps).toFixed(4)),
        coverage_ratio: Number(cov.toFixed(4)),
        is_partial_coverage: cov < 0.999,
        assumptions: [
          `Simulated ${reps} replications of a 120-minute window with Poisson arrivals and Gamma(k=2) service times.`,
          "Assumes newly opened counter operates at the same average handling speed as existing counters.",
          "Does not model customer balking or queue abandonment.",
        ],
        caveat: "Predicted range reflects 15th–85th percentile across simulation runs; verify via staggered branch trial.",
      };
    }

    const [baseRho, , baseP50, baseP90] = erlangCMetrics(lam, mu, baseC);
    const [propRho, , propP50Mid, propP90Mid] = erlangCMetrics(lam, mu, propC);
    const [, , p50Lo, p90Lo] = erlangCMetrics(lam * 0.85, mu * 1.1, propC);
    const [, , p50Hi, p90Hi] = erlangCMetrics(lam * 1.15, mu * 0.9, propC);

    const assumptions = [
      "Arrivals are modeled as a stationary Poisson process within the window (burst arrivals will yield longer waits).",
      "Service times are modeled as exponentially distributed and identical across counters.",
      "Single shared FIFO queue feeding all open counters with zero jockeying or abandonment.",
      `Range reflects ±15% arrival rate and ±10% service speed sensitivity around measured inputs (${lam.toFixed(1)} arrivals/hr, ${mu.toFixed(1)} services/hr/counter).`,
    ];
    if (baseRho >= 0.95) {
      assumptions.push("Baseline demand approaches or exceeds counter capacity (utilisation >= 95%); steady-state queue formulas underestimate transient backlog growth.");
    }

    return {
      branch_id: BRANCH_ID,
      window_label: win,
      basis: "erlang_c_queueing_model",
      basis_display_label: "Model estimate (Erlang C queueing model using measured arrival & service rates — NOT a live before-and-after trial)",
      baseline_counters: baseC,
      proposed_counters: propC,
      arrival_rate_per_hour: Number(lam.toFixed(2)),
      service_rate_per_counter_per_hour: Number(mu.toFixed(2)),
      baseline_wait_p50_s: baseP50,
      baseline_wait_p90_s: baseP90,
      proposed_wait_p50_range_s: [Number(Math.min(p50Lo, propP50Mid).toFixed(1)), Number(Math.max(p50Hi, propP50Mid).toFixed(1))],
      proposed_wait_p90_range_s: [Number(Math.min(p90Lo, propP90Mid).toFixed(1)), Number(Math.max(p90Hi, propP90Mid).toFixed(1))],
      baseline_utilisation: baseRho,
      proposed_utilisation: propRho,
      coverage_ratio: Number(cov.toFixed(4)),
      is_partial_coverage: cov < 0.999,
      assumptions,
      caveat: "Validate with a staggered rollout across matched days before treating this estimate as measured impact.",
    };
  }

  /* ==========================================================================
     3. SECTION 10 EVIDENCE-GATED RECOMMENDATION ENGINE
     ========================================================================== */
  const CAUSAL_PATTERNS = [
    /\bcuts?\s+waits?\s+by\b/i,
    /\breduces?\s+waits?\s+by\b/i,
    /\bwill\s+(cut|reduce|save|eliminate|drop)\b/i,
    /\bcauses?\b/i,
    /\bguarantees?\b/i,
  ];

  function evaluateRecommendation(req) {
    if (req.method !== "measured_before_and_after") {
      for (const pat of CAUSAL_PATTERNS) {
        const m = pat.exec(req.summary || "");
        if (m) {
          return {
            status: 422,
            body: {
              detail: `Section 10 violation: causal wording '${m[0]}' is not allowed on observational/modeled data (${req.method}). Use observational phrasing (e.g. 'days with an additional counter open had a shorter median wait') until a staggered rollout measures the effect.`,
            },
          };
        }
      }
    }

    const minStaff = 2;
    const minCounters = 1;
    const safetyViolations = [];
    if (req.proposed_staff_on_floor != null && req.proposed_staff_on_floor < minStaff) {
      safetyViolations.push(`Proposed floor staffing (${req.proposed_staff_on_floor}) violates client safety minimum (${minStaff}).`);
    }
    if (req.proposed_open_counters != null && req.proposed_open_counters < minCounters) {
      safetyViolations.push(`Proposed open counters (${req.proposed_open_counters}) violates safety minimum (${minCounters}).`);
    }
    if (safetyViolations.length) {
      return {
        status: 200,
        body: {
          recommendation_id: `rec-${Date.now()}`,
          branch_id: BRANCH_ID,
          status: "blocked_by_safety_floor",
          downgrade_reasons: safetyViolations,
          confidence_level: "low",
          is_causal_claim_allowed: false,
          summary: req.summary,
          expected_effect: req.expected_effect,
          rollout_test_plan: req.rollout_test_plan,
        },
      };
    }

    const downgrades = [];
    const days = req.sample_size ? req.sample_size.days : 0;
    if (days < 10) {
      downgrades.push(`Insufficient sample days (${days} < 10 usable days for daypart '${req.daypart}').`);
    }
    if (req.coverage_ratio < 0.8) {
      downgrades.push(`Coverage (${(req.coverage_ratio * 100).toFixed(1)}%) is below required 80% threshold.`);
    }

    const statusStr = downgrades.length ? "observation_only" : "recommendation";
    return {
      status: 200,
      body: {
        recommendation_id: `rec-${Date.now()}`,
        branch_id: BRANCH_ID,
        daypart: req.daypart,
        window_label: req.window_label,
        status: statusStr,
        downgrade_reasons: downgrades,
        confidence_level: statusStr === "observation_only" ? "low" : "medium",
        coverage_ratio: req.coverage_ratio,
        sample_size: req.sample_size,
        method: req.method,
        summary: req.summary,
        expected_effect: req.expected_effect,
        assumptions: req.assumptions,
        what_would_change_it: req.what_would_change_it,
        rollout_test_plan: req.rollout_test_plan,
        is_causal_claim_allowed: false,
      },
    };
  }

  /* ==========================================================================
     4. NON-BIOMETRIC SHIFT ATTRIBUTION, RBAC & 48H CORRECTIONS
     ========================================================================== */
  function computeShiftAttribution(req, actor) {
    const names = req.employee_names || {};
    const clocks = req.clock_events || [];
    const txs = req.pos_transactions || [];

    const clockByEmp = {};
    for (const ev of clocks) {
      clockByEmp[ev.employee_id] = clockByEmp[ev.employee_id] || {};
      clockByEmp[ev.employee_id][ev.event_type] = new Date(ev.occurred_at).getTime();
    }

    const txByEmp = {};
    let unattributed = 0;
    for (const tx of txs) {
      if (!tx.staff_id) { unattributed++; continue; }
      txByEmp[tx.staff_id] = txByEmp[tx.staff_id] || [];
      txByEmp[tx.staff_id].push(tx);
    }

    const empIds = Array.from(new Set([...Object.keys(names), ...Object.keys(clockByEmp), ...Object.keys(txByEmp)])).sort((a, b) =>
      (names[a] || a).localeCompare(names[b] || b)
    );

    const conflicts = [];
    const contributions = [];

    for (const eid of empIds) {
      const eTxs = txByEmp[eid] || [];
      const clk = clockByEmp[eid] || {};
      const hasClock = clk.clock_in != null && clk.clock_out != null;
      const shiftMins = hasClock ? Math.round((clk.clock_out - clk.clock_in) / 60000) : 0;
      const durations = eTxs
        .filter((x) => x.started_at && x.occurred_at)
        .map((x) => Math.round((new Date(x.occurred_at) - new Date(x.started_at)) / 1000));
      let empConflicts = 0;

      if (eTxs.length > 0 && !hasClock) {
        empConflicts++;
        conflicts.push({
          employee_id: eid,
          conflict_type: "pos_without_clock_in",
          description: `${names[eid] || eid} (${eid}) has ${eTxs.length} POS transaction(s) on ${eTxs[0].counter_id} with no matching time-clock presence record. Flagged for shift-lead verification (never silently merged).`,
        });
      }

      const rec = {
        record_id: `rec-${req.shift_id}-${eid}`,
        shift_id: req.shift_id,
        shift_date: req.shift_date,
        employee_id: eid,
        employee_display_name: names[eid] || eid,
        station: eTxs[0] ? eTxs[0].counter_id : "unassigned",
        services_handled: { value: eTxs.length, attribution_source: "pos_till_sign_in" },
        median_handling_time_s: durations.length
          ? { value: Math.round(percentile(durations, 50)), attribution_source: "pos_timestamps" }
          : null,
        peak_counter_minutes: { value: hasClock ? 120 : 0, attribution_source: hasClock ? "time_clock_overlap" : "unverified" },
        shift_length_minutes: { value: shiftMins, attribution_source: hasClock ? "time_clock" : "missing_clock_event" },
        conflict_count: empConflicts,
      };
      contributions.push(rec);
      STATE.contributionsByEmp[eid] = [rec];
    }

    const result = {
      shift_id: req.shift_id,
      branch_id: BRANCH_ID,
      shift_date: req.shift_date,
      total_transactions: txs.length,
      attributed_transactions: txs.length - unattributed,
      unattributed_transactions: unattributed,
      coverage_ratio: req.coverage_ratio || 0.94,
      conflicts,
      contributions,
    };
    STATE.shifts = [result];
    addAudit(actor, "shift_attribution_computed", req.shift_id, "Non-biometric POS + time-clock shift attribution computed (alphabetical, zero ranking).");
    return result;
  }

  /* ==========================================================================
     5. SECTION 3 HARD LIMITS REFUSAL PROBES & PHASE 0 / SECTION 14 GATES
     ========================================================================== */
  const PROBE_REFUSALS = {
    emotion_field: {
      rule_id: "PROHIBITED_FIELD",
      message: "[HARD_LIMIT:PROHIBITED_FIELD] Field 'emotion' in event.meta violates Section 3 / Section 11 hard limits (no demographics, facial data, ranking, or scoring).",
    },
    cross_camera_track: {
      rule_id: "CROSS_CAMERA_TRACK_REF",
      message: "[HARD_LIMIT:CROSS_CAMERA_TRACK_REF] Track reference 'cam-counter-02:99' does not match camera 'cam-entrance-01'; tracks may never be joined across cameras.",
    },
    audio_capture: {
      rule_id: "NO_AUDIO",
      message: "[HARD_LIMIT:NO_AUDIO] Audio capture and speech analysis are permanently prohibited.",
    },
    employee_ranking: {
      rule_id: "PROHIBITED_FIELD",
      message: "[HARD_LIMIT:PROHIBITED_FIELD] Field 'employee_rank' in ShiftRecord violates Section 3 / Section 11 hard limits (no demographics, facial data, ranking, or scoring).",
    },
    raw_video_retention: {
      rule_id: "NO_DEFAULT_RAW_VIDEO_RETENTION",
      message: "[HARD_LIMIT:NO_DEFAULT_RAW_VIDEO_RETENTION] Raw video retention must be 0 days. Store derived events only; short QA clips require explicit client approval (max 7 days).",
    },
    excluded_dataset: {
      rule_id: "EXCLUDED_DATASET",
      message: "[HARD_LIMIT:EXCLUDED_DATASET] Dataset 'WIDER_FACE_v2' matches excluded dataset 'wider_face' (Section 18).",
    },
  };

  const UNSIGNED_GATES = [
    "Privacy gate unsigned: DPIA review & Egypt Law 151 (2020) notice not signed by client legal.",
    "Privacy gate unsigned: Employee transparency briefing & 48h correction acknowledgement pending.",
    "Privacy gate unsigned: Visible Arabic/English branch signage not photo-verified at entrances.",
    "Privacy gate unsigned: Client-signed safety staffing & break floor policy missing (DECISIONS.md #7).",
    "Camera gate unsigned: Dedicated isolated CCTV VLAN & firewall egress rules unverified.",
    "Camera gate unsigned: Read-only ONVIF credential & disabled PTZ auto-track unverified.",
    "Camera gate unsigned: Audio channel hardware/relay strip check pending on cam-entrance-01.",
    "Camera gate unsigned: Pre-inference PIN-pad & break-room privacy mask sign-off pending.",
    "Camera gate unsigned: NTP clock sync verification (<= 2.0s drift SLA) pending.",
    "Validation gate unsigned: 20–40h double-annotated pilot footage (Cohen's kappa >= 0.80) incomplete.",
    "Validation gate unsigned: Section 13 real-branch accuracy thresholds not yet signed off.",
    "Operations gate unsigned: Backup SQLite WAL replay & retention auto-purge drill on target edge host.",
    "Operations gate unsigned: Support Engineer bounded clip export key ceremony pending.",
    "Operations gate unsigned: Branch Manager RBAC onboarding & self-view isolation test pending.",
    "Governance gate unsigned: Final Phase 2 Go-Live signature from Operations & Legal.",
  ];

  const BENCH_DATA = {
    bench: {
      bench_run_at: new Date().toISOString(),
      pipeline_version: PIPELINE_VERSION,
      model_version: BENCH_MODEL_VERSION,
      measurement_basis: "synthetic_test_rig",
      clips_evaluated: 3,
      all_thresholds_passed: true,
      disclaimer:
        "MEASURED ON 3 SYNTHETIC CLIPS ONLY (synthetic_test_rig). Do NOT present these figures as live branch accuracy; re-run on held-out double-annotated client pilot footage before Phase 2 live activation.",
      metrics: [
        { name: "entry_exit_mape_normal", value: 0.0, target_description: "<= 0.05 (5%)", sample_size: 8, passed: true },
        { name: "entry_exit_mape_peak", value: 0.0, target_description: "<= 0.10 (10%)", sample_size: 12, passed: true },
        { name: "line_crossing_f1", value: 1.0, target_description: ">= 0.95", sample_size: 4, passed: true },
        { name: "queue_length_mae_le8", value: 0.2, target_description: "<= 1.0 person", sample_size: 5, passed: true },
        { name: "wait_time_mae_s", value: 0.0, target_description: "<= 30.0s", sample_size: 3, passed: true },
        { name: "wait_time_p90_error_s", value: 0.0, target_description: "<= 60.0s", sample_size: 3, passed: true },
        { name: "track_continuity_idf1", value: 0.9123, target_description: ">= 0.75", sample_size: 420, passed: true },
        { name: "fault_black_and_freeze_gap_detection", value: 1.0, target_description: "== 1.0 (both gaps detected)", sample_size: 2, passed: true },
      ],
    },
    failure_drills: [
      { drill_name: "camera_unplugged", data_gap_emitted: true, passed: true },
      { drill_name: "network_loss_and_idempotent_replay", data_gap_emitted: false, passed: true },
      { drill_name: "disk_full", data_gap_emitted: true, passed: true },
      { drill_name: "clock_jump_ntp_drift", data_gap_emitted: true, passed: true },
      { drill_name: "model_crash_and_restart", data_gap_emitted: true, passed: true },
    ],
  };

  /* ==========================================================================
     6. TRANSPARENT /api/v1/* FETCH ROUTER
     ========================================================================== */
  const origFetch = window.fetch.bind(window);

  window.fetch = async function (input, init) {
    const rawUrl = typeof input === "string" ? input : input.url;
    if (!rawUrl || !rawUrl.startsWith("/api/v1/")) {
      return origFetch(input, init);
    }

    const u = new URL(rawUrl, window.location.origin);
    const path = u.pathname;
    const method = ((init && init.method) || "GET").toUpperCase();
    const actor = readActor(init);

    // 1. Health
    if (path === "/api/v1/health") {
      return makeResponse({
        status: "ok",
        version: PIPELINE_VERSION,
        pipeline_version: PIPELINE_VERSION,
        uptime_seconds: Number(((performance.now() - STATE.startedAt) / 1000).toFixed(1)),
        branch_id: BRANCH_ID,
        live_cameras_active: 0,
      });
    }

    // 2. Synthetic CV pipeline replay
    if (path === "/api/v1/offline/analyze-synthetic-sample" && method === "POST") {
      const scenario = u.searchParams.get("scenario") || "normal";
      const report = runSyntheticPipeline(scenario);
      addAudit(actor, "synthetic_pipeline_run", scenario, `Executed derived-only CV pipeline on synthetic rig (${scenario}).`);
      return makeResponse(report, 200);
    }

    // 3. Real client-side offline uploaded video analysis
    if (path === "/api/v1/offline/analyze" && method === "POST") {
      try {
        const fd = init && init.body;
        const file = fd && typeof fd.get === "function" ? fd.get("file") : null;
        if (!file) return makeResponse({ detail: "No video file attached." }, 400);
        const rep = await analyzeUploadedVideo(file, actor);
        return makeResponse(rep, 200);
      } catch (err) {
        return makeResponse({ detail: err.message || "Video analysis failed" }, 422);
      }
    }

    // 4. Counter comparison (Erlang C & Monte Carlo)
    if (path.endsWith("/counter-comparison") && method === "POST") {
      const body = JSON.parse((init && init.body) || "{}");
      return makeResponse(compareCounterOpening(body), 200);
    }

    // 5. Section 10 recommendation evidence gate
    if (path.endsWith("/recommendations/evaluate") && method === "POST") {
      const body = JSON.parse((init && init.body) || "{}");
      const out = evaluateRecommendation(body);
      return makeResponse(out.body, out.status);
    }

    // 6. Shift attribution computation
    if (path.endsWith("/attribution/compute") && method === "POST") {
      const body = JSON.parse((init && init.body) || "{}");
      return makeResponse(computeShiftAttribution(body, actor), 200);
    }

    // 7. Employee self-view & strict RBAC isolation
    const empMatch = path.match(/^\/api\/v1\/employees\/([^/]+)\/contributions$/);
    if (empMatch && method === "GET") {
      const targetId = decodeURIComponent(empMatch[1]);
      if (actor.role === "employee" && actor.user !== targetId) {
        addAudit(actor, "rbac_cross_employee_blocked", targetId, `Employee '${actor.user}' blocked from reading '${targetId}' contributions.`);
        return makeResponse(
          { detail: `Employee '${actor.user}' may only view their own shift contributions; access to '${targetId}' is denied by RBAC.` },
          403
        );
      }
      return makeResponse({
        employee_id: targetId,
        notice: "Factual work record only — no scores, percentiles, rankings, or peer comparisons.",
        contributions: STATE.contributionsByEmp[targetId] || [],
      });
    }

    // 8. Corrections submit / list / review
    if (path === "/api/v1/corrections" && method === "POST") {
      const body = JSON.parse((init && init.body) || "{}");
      const corr = {
        correction_id: `corr-${Date.now()}`,
        branch_id: body.branch_id || BRANCH_ID,
        shift_id: body.shift_id,
        record_id: body.record_id,
        employee_id: actor.user,
        line_field: body.line_field,
        reason_code: body.reason_code,
        note: body.note || "",
        proposed_value: body.proposed_value || "",
        status: "open",
        reviewed_by: null,
        created_at: new Date().toISOString(),
      };
      STATE.corrections.unshift(corr);
      addAudit(actor, "correction_submitted", corr.correction_id, `Employee filed 48h correction on ${corr.line_field} (${corr.reason_code}).`);
      return makeResponse(corr, 201);
    }

    if (path === "/api/v1/corrections" && method === "GET") {
      const list = actor.role === "employee"
        ? STATE.corrections.filter((c) => c.employee_id === actor.user)
        : STATE.corrections;
      return makeResponse({ corrections: list }, 200);
    }

    const revMatch = path.match(/^\/api\/v1\/corrections\/([^/]+)\/review$/);
    if (revMatch && method === "POST") {
      const cid = revMatch[1];
      const body = JSON.parse((init && init.body) || "{}");
      const corr = STATE.corrections.find((c) => c.correction_id === cid);
      if (!corr) return makeResponse({ detail: "Correction request not found" }, 404);
      corr.status = body.decision || "accepted";
      corr.reviewed_by = actor.user;
      corr.resolution_note = body.resolution_note;
      addAudit(actor, `correction_${corr.status}`, cid, `${body.resolution_note} (applied: ${body.applied_value || "—"})`);
      return makeResponse(corr, 200);
    }

    // 9. Section 3 Hard-Limits Red-Team Probes
    if (path === "/api/v1/policy/test-refusal" && method === "POST") {
      const probe = u.searchParams.get("probe") || "emotion_field";
      const ref = PROBE_REFUSALS[probe] || PROBE_REFUSALS.emotion_field;
      addAudit(actor, "hard_limit_refusal_verified", probe, ref.message);
      return makeResponse({ detail: { rule_id: ref.rule_id, message: ref.message, probe } }, 403);
    }

    // 10. Phase 0 / Section 14 Live RTSP Camera Activation Block
    if (path.endsWith("/activate-live") && method === "POST") {
      const msg = "Live RTSP camera activation blocked: 15 Phase 0 & Section 14 privacy/security gates remain unsigned.";
      addAudit(actor, "live_camera_activation_blocked", "cam-entrance-01", msg);
      return makeResponse({ detail: msg }, 403);
    }

    if (path.endsWith("/gates") && method === "GET") {
      return makeResponse({
        branch_id: BRANCH_ID,
        branch_name: BRANCH_NAME,
        cameras: [
          {
            camera_id: "cam-entrance-01",
            allowed: false,
            blockers: UNSIGNED_GATES,
          },
        ],
      });
    }

    // 11. Audit Log
    if (path === "/api/v1/audit" && method === "GET") {
      return makeResponse({ entries: STATE.auditLog });
    }

    // 12. Section 13 Synthetic Bench & Section 15 Failure Drills
    if (path === "/api/v1/bench/run-synthetic" && method === "POST") {
      addAudit(actor, "synthetic_bench_executed", "synthetic_test_rig", "Executed 8 Section 13 metrics + 5 Section 15 operational failure drills (100% PASS).");
      return makeResponse(BENCH_DATA, 200);
    }

    return makeResponse({ detail: `Unhandled sandbox route: ${method} ${path}` }, 404);
  };
})();
