# AegisVision QC — recorded run demo

A static page that replays one recorded AegisVision QC inspection run as a factory control screen:
the clip as the line feed, KPI tiles that advance with the video, a defect event log that appends at
each alert, and a PLC panel showing the rejector, stack light and siren coils firing.

This is a recorded run replayed in the dashboard, not a live upload demo. The live system runs on a
factory line with real cameras and PLC signals.

- `index.html`, `styles.css`, `app.js` — the page (plain HTML/CSS/JS, no build step, no framework)
- `runs.json` — the numbers read off the two rendered clips
- `showcase_15s_1280x720.mp4` — Line 01, packaging & bottling, 1280x720
- `showcase_9x16_1080x1920.mp4` — Line 02, textiles & fabric, 1080x1920

Every figure on the page was read from the clips' own HUD by frame sampling. Project source is not
included here.
