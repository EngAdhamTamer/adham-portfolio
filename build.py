#!/usr/bin/env python3
"""Builds the static portfolio. One source of truth for nav, footer and case pages."""
import os, html, json, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://engadhamtamer.github.io/adham-portfolio"
EMAIL = "adhamt864@gmail.com"
PHONE_DISPLAY = "+20 109 827 7469"
PHONE_HREF = "+201098277469"
GH = "https://github.com/EngAdhamTamer"
LI = "https://linkedin.com/in/adhamtamer"
IG = "https://www.instagram.com/adham_tamer_/"
YT = "https://www.youtube.com/@OneMinuteHekaya"
APEX = "https://apexerp.dev"

# Canonical title, kept verbatim. This line and the four profile URLs above are
# the only places identity strings live: every page, every JSON-LD block and the
# footer derive from them, so switching host or rewording the title is one edit.
TITLE = ("AI Engineer | Machine Learning & Computer Vision | Building Real-World AI Systems "
         "| Python · PyTorch · Deep Learning")

# ---------------------------------------------------------------- content
PROJECTS = [
  dict(
    slug="fire-edge", n="01", title="FIRE-EDGE",
    short="Edge-AI AR for firefighters: fire and human detection on a Jetson, no cloud, no GPS.",
    metric="85% mAP", metric_label="at 35 ms on device",
    tagline="An AR system that shows a firefighter where the fire is when there is no GPS, no signal and no visibility.",
    role="Detection and sensor fusion, three-person research team",
    year="Apr – May 2025",
    stack="Python · ROS Noetic · YOLOv8n · TensorRT · Kalman filter · Jetson Xavier NX · Gazebo",
    links=[("GitHub", GH + "/FIRE-EDGE"), ("Architecture", GH + "/FIRE-EDGE/blob/main/ARCHITECTURE.md")],
    metrics=[("85%", "mAP@0.5"), ("35 ms", "inference"), ("0.3 m/min", "navigation drift"),
             ("$2,470", "total hardware"), ("12 W", "system draw"), ("45 min", "battery runtime")],
    sections=[
      ("01", "Context", """
        <p>Smoke does two things at once: it hides the room and it kills GPS. Cloud AR answers in 500 to 800 ms, which is too long when the answer is "the fire is behind that door". FIRE-EDGE was built to answer on the device, for under $2,500, with no connection at all.</p>
        <p>The system pairs a thermal camera, LiDAR, an IMU and ultrasonic range finders with an NVIDIA Jetson Xavier NX, and draws the result onto a 10,000-nit micro display that survives daylight.</p>"""),
      ("02", "My part", """
        <p>I built the real-time fire and hazard detection module, and the fusion that turns four noisy sensors into one position.</p>
        <ul>
          <li><b>Detection.</b> YOLOv8n trained on thermal frames with synthetic smoke augmentation, exported to TensorRT with FP16 and run on the Jetson GPU at 35 ms end to end.</li>
          <li><b>Fusion.</b> A 5-DoF Kalman filter combines the IMU at 100 Hz, LiDAR at 10 Hz and ultrasonic range at 5 Hz into a position that drifts 0.3 m per minute, 40% better than the IMU alone.</li>
          <li><b>Overlay.</b> Hazard boxes, a live mini map, heading and the recorded path back to the entrance are composited onto the display with OpenCV.</li>
          <li><b>Robustness.</b> Twelve ROS topics with custom message types, plus recovery modes for when a sensor drops mid-run.</li>
        </ul>"""),
      ("03", "How it runs", "PIPE"),
      ("04", "Result", """
        <p>85% mAP@0.5 across fire, human and hazard classes, 35 ms inference, 0.3 m/min drift, 12 W draw and 45 minutes on a 10,000 mAh pack, at a total hardware cost of $2,470 against $10,000+ commercial systems.</p>
        <p>The work was presented at The First Student Research Conference at New Ismailia National University, and the repository carries the full architecture document and the paper.</p>"""),
      ("05", "What it taught me", """
        <p>A model that is three points better and forty milliseconds slower is the worse product here. Latency is a safety property, not a benchmark column, and most of the engineering went into keeping it under 50 ms on a 15 W budget.</p>"""),
    ],
    pipe=[("01", "Thermal capture", "FLIR Lepton 3.5, 160×120, 30 Hz"),
          ("02", "Detection", "YOLOv8n + TensorRT FP16, 35 ms"),
          ("03", "Fusion", "5-DoF Kalman, IMU 100 Hz + LiDAR 10 Hz + ultrasonic 5 Hz"),
          ("04", "Render", "OpenCV overlay, homography aligned"),
          ("05", "Display", "Kopin OLED, 1280×720, 10,000 nits")],
  ),
  dict(
    slug="ai-doctor-friend", n="02", title="AI Doctor Friend",
    short="Clinical decision support for Egyptian-dialect consultations. First place, CU-AI NEXUS 2026.",
    metric="1st", metric_label="CU-AI NEXUS 2026",
    tagline="A clinical co-pilot that follows an Egyptian-dialect consultation, writes the record and checks the prescription, while the doctor keeps the decision.",
    role="AI engineering developer, Dengineers (seven-person team)",
    year="2026",
    stack="React 19 · FastAPI · Gemma 4 31B · Ollama · faster-whisper · Three.js · Docker",
    links=[("Live product · Yashfii", "https://doctor.yashfii.com")],
    metrics=[("1st", "place, CU-AI NEXUS 2026"), ("EGP 100,000", "team prize"), ("5", "clinical portals"),
             ("42", "avatar blendshapes"), ("2", "safety engines, shadow mode"), ("78", "commits")],
    sections=[
      ("01", "Context", """
        <p>AI Doctor Friend is my graduation project, running October to July.</p>
        <p>An Egyptian clinic runs on a conversation: part English medical vocabulary, part Egyptian Arabic, spoken fast, in a room with the next patient already waiting. The note gets written afterwards, from memory, and the prescription gets checked against whatever the doctor remembers of the patient's other medication.</p>
        <p>AI Doctor Ninu was built for that room rather than for a clean dictation demo. It has to hear the dialect, keep the record as the visit happens, and catch the interaction nobody has time to look up.</p>"""),
      ("02", "What it does", """
        <p>Five working portals, not five prototypes:</p>
        <ul>
          <li><b>Live consultation.</b> Continuous Egyptian Arabic speech recognition with doctor and patient separated, suggested follow-up questions that never repeat one already asked, live SOAP notes and a differential diagnosis with calibrated probabilities.</li>
          <li><b>Report templates.</b> A clinic's own .docx, .pdf or .html template is uploaded once, and the visit fills its placeholders into a certified A4 print layout.</li>
          <li><b>3D triage avatar.</b> A WebGL doctor with 42 blendshapes and sub-frame lip sync, speaking Egyptian Arabic, asking adaptive triage questions until the urgency is clear.</li>
          <li><b>Longitudinal EHR.</b> Patient dossiers, LOINC-coded labs, an imaging viewer, trend charts against reference corridors, and electronic prescriptions.</li>
          <li><b>Governance.</b> Role-based access, audit logs and a switchboard for the AI features per clinician.</li>
        </ul>"""),
      ("03", "The safety engine", """
        <p>Prescriptions are checked twice. A deterministic rule engine screens known drug interactions and contraindications; an LLM engine reasons about the cases rules miss, hepatic and renal dosing, polypharmacy, drug-condition combinations. Both run at once in shadow mode, their disagreements logged, and a single environment variable decides which one serves. That is a rollback that takes seconds, not a redeploy.</p>
        <p>Before either engine speaks, an anti-hallucination validator drops any alert that cites a drug the patient is not actually taking. A safety warning about a medication that is not in the record is worse than no warning: it teaches the doctor to ignore the panel.</p>"""),
      ("04", "My part", """
        <p>I worked as an AI engineering developer across the frontend, the backend and the models: features, bug fixes, and the builds on GitHub that supported the team's deployments on Azure and AWS.</p>
        <p>The repository is private (AI Doctor Ninu, after New Ismailia National University). What is public is the result.</p>"""),
      ("05", "Result", """
        <p>First place at CU-AI NEXUS 2026, Cairo University, with a seven-person team from different universities and an EGP 100,000 team prize. The event drew 1,033 students on 217 teams from 36 universities, judged by 40 experts.</p>
        <p>The win was covered on Egyptian television: Channel Four, Al-Qanat Al-Rabea, ran a report on the team and the prize on its Al-Qanal Al-Youm programme.</p>
        <p>Prof. Adel Hassan, President of New Ismailia National University, honoured the team for the first place and the EGP 100,000 prize, together with Prof. Osama Nassar, Dean of the Faculty of Engineering.</p>
        <p>The project did not stop at the competition. Under the name AIFriendDoc the system is live as a product at Yashfii: <a href="https://doctor.yashfii.com" target="_blank" rel="noopener">doctor.yashfii.com</a>. AI Doctor Friend is the project the team built and took to CU-AI NEXUS; AIFriendDoc is the name it ships under.</p>"""),
    ],
    pipe=[("01", "Listen", "Chrome Web Speech API in ar-EG, plus faster-whisper-medium with speaker diarization"),
          ("02", "Understand", "Gemma 4 31B on hosted inference, or gemma4:e4b locally through Ollama"),
          ("03", "Document", "Live SOAP notes, suggested questions, calibrated differential diagnosis"),
          ("04", "Check", "Rule engine and LLM reasoning in shadow mode, anti-hallucination filter in front"),
          ("05", "Hand over", "A4 report from the clinic's template, and the record in the EHR")],
  ),
  dict(
    slug="hieroglyph-detection", n="03", title="Hieroglyph Detection",
    short="Instance segmentation of ancient Egyptian hieroglyphs: 235,436 annotated instances.",
    metric="70.9% mAP", metric_label="instance segmentation",
    tagline="235,436 hieroglyphs outlined out of photographs of temple walls and artefacts.",
    role="Solo, computer vision",
    year="Nov – Dec 2025",
    stack="Python · YOLOv8n-seg · PyTorch · OpenCV · Tkinter",
    links=[("GitHub", GH + "/hieroglyph-detection")],
    metrics=[("70.9%", "mAP@0.5"), ("42.5%", "mAP@0.5:0.95"), ("235,436", "instances"),
             ("75%", "F1 at conf 0.398"), ("25", "epochs, 640 px"), ("8", "batch size")],
    sections=[
      ("01", "Context", """
        <p>Egypt's inscriptions are documented by hand, wall by wall. A bounding box around a hieroglyph is not much use to an epigrapher, who needs the outline, so this is a segmentation problem wearing a detection problem's clothes.</p>"""),
      ("02", "Approach", """
        <ul>
          <li><b>Instance segmentation.</b> YOLOv8n-seg rather than a detector, so every sign gets a mask and not a box.</li>
          <li><b>Preprocessing that mattered more than the model.</b> CLAHE contrast enhancement, non-local means denoising, normalisation and resize. Weathered stone is the real adversary.</li>
          <li><b>Training.</b> 25 epochs at 640 px, batch 8, SGD at 0.01, on a single GPU.</li>
          <li><b>Use.</b> A small Tkinter application for inference, with confidence overlays so the output can be checked against the photograph.</li>
        </ul>"""),
      ("03", "Result", """
        <p>70.9% mAP@0.5 and 42.5% mAP@0.5:0.95 on the validation set, with an F1 of 75% at a confidence threshold of 0.398. Recall sits at 62%, which is where the rare signs go missing and where the next round of work would start.</p>"""),
    ],
    pipe=[("01", "Capture", "Photographs of inscriptions and artefacts"),
          ("02", "Preprocess", "CLAHE · non-local means denoise · normalise"),
          ("03", "Segment", "YOLOv8n-seg, 25 epochs, 640 px"),
          ("04", "Review", "Tkinter GUI with confidence overlays")],
  ),
  dict(
    slug="smart-home-energy", n="04", title="Smart Home Energy",
    short="A Q-learning agent that cuts simulated household consumption by 10.78% and runs on a Pi.",
    metric="10.78%", metric_label="energy saved",
    tagline="A Q-learning agent that learns when to move a kilowatt hour, and does it on a Raspberry Pi.",
    role="Solo, reinforcement learning",
    year="Nov – Dec 2025",
    stack="Python · Q-learning · pandas · NumPy · Raspberry Pi",
    links=[("GitHub", GH + "/smart-home-energy-optimization")],
    metrics=[("10.78%", "consumption cut"), ("553.7 kWh", "saved in simulation"),
             ("2,075,259", "measurements"), ("47", "months of data"), ("3", "agent actions")],
    sections=[
      ("01", "Context", """
        <p>Egyptian electricity is billed in tiers, so crossing into the next tier makes the whole month more expensive. That turns the problem from using less into using it at a different hour, which is a decision an agent can learn.</p>"""),
      ("02", "Approach", """
        <ul>
          <li><b>State.</b> Hour of day plus recent consumption, kept small enough for a table.</li>
          <li><b>Actions.</b> Reduce, maintain or shift the current load.</li>
          <li><b>Learning.</b> Tabular Q-learning over the UCI individual household power dataset: 2,075,259 one-minute readings from December 2006 to November 2010.</li>
          <li><b>Deployment.</b> The trained policy runs on a Raspberry Pi, so the controller is a £40 board rather than a cloud bill.</li>
        </ul>"""),
      ("03", "Result", """
        <p>10.78% lower consumption against the same historical load, 553.7 kWh across the test period, with training curves and a consumption comparison kept in the repository.</p>
        <p>This is a simulation, not a meter trial: the saving is measured by replaying the same household data through the learned policy, which is the honest way to state it.</p>"""),
    ],
    pipe=[("01", "Replay", "4 years of minute-level household load"),
          ("02", "State", "hour of day + recent consumption"),
          ("03", "Policy", "Q-learning over reduce / maintain / shift"),
          ("04", "Run", "Raspberry Pi controller")],
  ),
  dict(
    slug="abdeen-barber-shop", n="05", title="Abdeen Barber Shop",
    short="A booking system a real shop uses: real-time slots, four steps, paid work.",
    metric="Live", metric_label="first paid client",
    tagline="A barber shop that takes its own bookings, built in a week and paid for.",
    role="Freelance, solo, end to end",
    year="Dec 2025",
    stack="Next.js 14 · React · Supabase · Tailwind CSS · Vercel",
    links=[("Live demo", "https://abdeen-barber-shop.vercel.app"), ("GitHub", GH + "/abdeen-barber-shop")],
    metrics=[("4", "steps to book"), ("Real time", "slot updates"), ("1st", "paid client"),
             ("11", "digit phone check"), ("2", "weekend days flagged")],
    sections=[
      ("01", "Context", """
        <p>The shop took bookings on WhatsApp and lost track of them. The requirement was not a website, it was a schedule that two people could trust at the same moment.</p>"""),
      ("02", "What it does", """
        <ul>
          <li><b>Booking.</b> Four steps: service, date, time, details. Slots come from Supabase and update live, so the same chair cannot be sold twice.</li>
          <li><b>Validation.</b> Egyptian mobile numbers checked on both client and server, 11 digits starting 01.</li>
          <li><b>Shop side.</b> Service list with prices, working hours from 11:00 to 01:00, Thursday and Friday flagged as the weekend, and a location map.</li>
          <li><b>Feedback.</b> Instant toasts on success and failure, because a booking that silently fails is worse than no booking.</li>
        </ul>"""),
      ("03", "My part", """
        <p>Everything: schema, frontend, real-time channel, validation, deployment. It was my first paid client project, and the constraint that shaped it was a phone on a slow connection, not a design brief.</p>"""),
    ],
    pipe=[("01", "Service", "Haircut, trim, shave, combo"),
          ("02", "Date", "Weekend flagged"),
          ("03", "Time", "Live availability from Supabase"),
          ("04", "Confirm", "Validated phone, instant receipt")],
  ),
  dict(
    slug="movie-knowledge-graph", n="06", title="Movie Knowledge Graph",
    short="Recommendations built from actor, director and genre relationships in FalkorDB.",
    metric="5", metric_label="recommendation strategies",
    tagline="Recommendations from relationships, not from a similarity score.",
    role="Solo, NLP and graph databases",
    year="2025",
    stack="Python · FalkorDB · spaCy · Streamlit · Docker · TMDb API",
    links=[("GitHub", GH + "/movie-knowledge-graph")],
    metrics=[("5", "strategies"), ("Graph", "native queries"), ("spaCy", "plot extraction"),
             ("Streamlit", "interface")],
    sections=[
      ("01", "Context", """
        <p>A recommender that only knows "people who watched this also watched that" cannot answer "who connects these two actors", and that is usually the question worth answering.</p>"""),
      ("02", "Approach", """
        <ul>
          <li><b>Graph first.</b> Films, people, genres and ratings modelled in FalkorDB, so a recommendation is a traversal rather than a scoring function.</li>
          <li><b>Text.</b> spaCy pulls entities and themes out of plot summaries and attaches them to the film node.</li>
          <li><b>Five ways in.</b> Shared attributes, genre with a rating floor, an actor's or director's filmography, actor collaborations, and degrees of separation between two people.</li>
          <li><b>Interface.</b> Streamlit, with interactive network views, running from a single Docker compose file.</li>
        </ul>"""),
      ("03", "Result", """
        <p>A working local application: load the graph, ask for a film, and walk outward through the people and genres attached to it. The queries are the product here, which is why the repo keeps them readable rather than hidden behind an ORM.</p>"""),
    ],
    pipe=[("01", "Collect", "TMDb API: films, credits, genres"),
          ("02", "Extract", "spaCy over plot summaries"),
          ("03", "Load", "FalkorDB graph schema"),
          ("04", "Query", "Five recommendation traversals"),
          ("05", "Explore", "Streamlit network views")],
  ),
  dict(
    slug="wordnet-falkordb", n="07", title="WordNet → FalkorDB",
    short="A generic RDF loader that puts 3.8 million triples into a graph database.",
    metric="3.8M", metric_label="triples loaded",
    tagline="3.8 million RDF triples into FalkorDB, without writing a new loader for every file.",
    role="Freelance",
    year="Jan 2026",
    stack="Python · FalkorDB · Docker · RDF / Turtle",
    links=[("GitHub", GH + "/wordnet-falkordb-project")],
    metrics=[("3.8M", "triples"), ("~200 MB", "source file"), ("6", "RDF formats"),
             ("1–2 h", "full load")],
    sections=[
      ("01", "Context", """
        <p>Open English WordNet ships as a 200 MB Turtle file with 3.8 million triples. Every project that needs it writes the same parser again, badly, and then waits.</p>"""),
      ("02", "Approach", """
        <ul>
          <li><b>Generic loader.</b> One function that takes any RDF file and loads it: .ttl, .rdf, .xml, .jsonld, .nt and .n3, with format detection, batching and progress tracking.</li>
          <li><b>Scale.</b> Batched writes that keep memory flat while loading the full WordNet in one to two hours.</li>
          <li><b>Comparison.</b> A second tool diffs two WordNet releases and reports entries added, removed and modified, which is what makes a new release usable rather than intimidating.</li>
          <li><b>Environment.</b> Docker compose brings up the database and its browser UI on one command.</li>
        </ul>"""),
      ("03", "Result", """
        <p>The 2024 WordNet loads end to end, the sample path runs in minutes for testing, and the loader has since been reused on other RDF sources without changes.</p>"""),
    ],
    pipe=[("01", "Input", "RDF in six formats"),
          ("02", "Detect", "Format and namespaces"),
          ("03", "Batch", "Flat-memory writes with progress"),
          ("04", "Query", "FalkorDB + browser UI")],
  ),
  dict(
    slug="falkormg", n="08", title="FalkorMG",
    short="Metagraph operations on a graph database, plus the app that loads DOLCE, OntoWordNet and the full WordNet into it.",
    metric="1.6M", metric_label="WordNet nodes",
    tagline="Metagraphs kept in a graph database instead of in memory, with an app that loads three ontologies and finds metapaths between them.",
    role="Library, API and UI",
    year="Mar 2026",
    stack="Python · FalkorDB · FastAPI · React · Cytoscape.js · spaCy",
    links=[("GitHub · library", GH + "/falkorMG"), ("GitHub · app", GH + "/falkorMG-UI")],
    metrics=[("1,626,547", "WordNet nodes"), ("3,854,624", "WordNet edges"),
             ("93 / 272", "DOLCE classes / edges"), ("162", "OntoWordNet edges")],
    sections=[
      ("01", "Context", """
        <p>A metagraph is a graph whose edges carry graphs of their own: a way to model conditional, context-dependent relationships that a plain node-and-edge store flattens. The usual implementations hold the whole structure in memory, which is fine for a textbook example and awkward as soon as the backing graph is an ontology with millions of nodes.</p>"""),
      ("02", "The library", """
        <p>FalkorMG re-implements mgtoolkit's metagraph API against FalkorDB, so the structure lives in the database instead of in a Python object. That is the honest description: it replicates an existing library's interface on a different backend, it does not invent new graph theory.</p>
        <ul>
          <li><b>Metagraph.</b> Edge and node access, adjacency and closure matrices, metapaths, projection, inverse, cut sets, bridges, minimal cut sets, dominance and equivalence.</li>
          <li><b>Conditional metagraph.</b> Context and connectivity on top of that: connected, fully connected, redundantly connected, non-redundant, conflicts and redundancies.</li>
          <li><b>Validation.</b> A script runs every operation against known-correct values and prints a PASS or FAIL line for each, so a refactor that breaks the algebra fails loudly instead of quietly.</li>
        </ul>"""),
      ("03", "The app", """
        <p>falkorMG-UI puts the library behind a FastAPI service and a React front end built on Cytoscape, then loads real ontologies into FalkorDB: DOLCE at 93 classes and 272 edges, OntoWordNet at 162 edges, and the full WordNet at 1,626,547 nodes and 3,854,624 edges.</p>
        <ul>
          <li><b>The canvas.</b> Several graphs at once, each in its own colour, a node sidebar grouped by edge label, metapath finding between graphs, adjacency and closure matrices.</li>
          <li><b>The small things.</b> Right-click to hide, double-click to expand, undo and redo, inline renaming, and saved state in localStorage, so a session survives a refresh.</li>
          <li><b>The language panel.</b> spaCy's en_core_web_sm over tokens and parts of speech, lemmas, named entities and sentences. This is not an LLM system: language is turned into a DocGraph checked against DOLCE, WordNet and FrameNet.</li>
        </ul>"""),
      ("04", "Result", """
        <p>The library and the app run against the same FalkorDB instance, so a metagraph built from the WordNet load is the same object the validation suite checks. The full 1.6 million node WordNet sits in one database, and metapaths can be found across it and the two smaller ontologies.</p>"""),
    ],
    pipe=[("01", "Load", "OWL and RDF into FalkorDB"),
          ("02", "Model", "Metagraph and conditional metagraph"),
          ("03", "Explore", "Metapaths, adjacency, closure"),
          ("04", "Check", "Every operation against known values")],
  ),
  dict(
    slug="sms-spam-detection", n="09", title="SMS Spam Detection",
    short="98.5% accuracy from TF-IDF plus hand-built linguistic features and XGBoost.",
    metric="98.5%", metric_label="test accuracy",
    tagline="98.5% accuracy on spam, with half the signal built by hand.",
    role="Team of six, NLP coursework",
    year="Apr – May 2025",
    stack="Python · scikit-learn · XGBoost · NLTK · TF-IDF",
    links=[("GitHub", GH + "/SMS-Spam-Detection")],
    metrics=[("98.5%", "accuracy"), ("97.8%", "precision"), ("90.6%", "recall"), ("99.1%", "AUC")],
    sections=[
      ("01", "Context", """
        <p>Rule-based filters lose to a spammer who changes one character. A classifier learns the pattern instead of the spelling.</p>"""),
      ("02", "Approach", """
        <p>We combined three signals: TF-IDF over the message text with dimensionality reduction, handcrafted linguistic features such as digit runs, currency symbols, casing and length, and an XGBoost classifier on top. NLTK handled tokenisation and stopwords.</p>"""),
      ("03", "Result", """
        <p>98.5% accuracy, 97.8% precision, 90.6% recall and 99.1% AUC on the held-out split, from a model small enough to run in a request. The confusion matrix was 963 true ham, 3 false spam, 14 missed spam and 135 caught spam.</p>"""),
    ],
    pipe=[("01", "Clean", "NLTK tokenise, stopwords"),
          ("02", "Features", "TF-IDF + digit runs, symbols, casing, length"),
          ("03", "Model", "XGBoost"),
          ("04", "Evaluate", "Accuracy, precision, recall, AUC")],
  ),
  dict(
    slug="cinematch",
    n="10",
    title="CineMatch",
    short="Five recommender approaches blended by tuned weights, at 0.3973 NDCG@10 on MovieLens 1M.",
    metric="0.3973",
    metric_label="NDCG@10, tuned hybrid",
    tagline="Five recommenders, one blend, and the test kept to users the tuning never saw.",
    role="Team course project. My part: React frontend, Approach Lab, evaluation page",
    year="2026",
    stack="React (Vite) · FastAPI · PostgreSQL · Docker Compose · scikit-learn",
    links=[("GitHub", "https://github.com/EngAdhamTamer/CineMatch")],
    metrics=[("0.3973", "NDCG@10"), ("0.3233", "Precision@10"), ("5", "approaches"), ("1,500", "test users")],
    sections=[
      ("01", "Context", """
        <p>One recommender is easy to make look good and hard to make useful. Collaborative filtering dies on a new user, content-based dies on taste, and neither explains itself. The project was to build five approaches, blend them, and then measure the blend on users the tuning never touched.</p>"""),
      ("02", "Approach", """
        <p>The team built content-based, collaborative, demographic, knowledge-based and matrix-factorisation recommenders, the last as an explicit biased MF for ratings and an implicit ALS/WRMF model for ranking. A weighted hybrid was tuned on 500 users and reported on 1,500 different ones. FastAPI and PostgreSQL behind a React front end, the whole stack in Docker Compose, with TMDB enrichment so new films are not invisible.</p>
        <p>My part was the React frontend, the Approach Lab that shows the five approaches side by side with the hybrid, and the evaluation page.</p>"""),
      ("03", "Result", """
        <p>The tuned hybrid reaches 0.3973 NDCG@10 and 0.3233 Precision@10 for returning users, against 0.0299 NDCG@10 for content-based alone, and holds up at cold start: 0.186 NDCG@10 with five ratings, against 0.136 for collaborative filtering.</p>"""),
    ],
    pipe=[("01", "Blend", "Five approaches, tuned weights"), ("02", "Serve", "FastAPI + PostgreSQL"), ("03", "Show", "React: Approach Lab, Evaluation"), ("04", "Measure", "NDCG@10 on 1,500 unseen users")],
  ),
  dict(
    slug="elesnawy-automotive", n="11", title="Elesnawy Automotive",
    short="An Arabic-first management system for a car service and inspection centre: bookings, tablet inspection sheets with printable PDF reports, POS, inventory and daily closing.",
    metric="9 modules", metric_label="live Arabic system",
    tagline="A car service and inspection centre that runs its bookings, inspections and money in one Arabic-first system.",
    role="Freelance build, end to end",
    year="2026",
    stack="Next.js 15 · React 19 · TypeScript · Tailwind CSS 4",
    links=[("Live demo", "https://elesnawy-automotive-demo.vercel.app")],
    metrics=[("9", "modules in one system"), ("2", "inspection sheet types"), ("PDF", "printable reports"), ("Arabic", "first interface"), ("Live", "public demo")],
    sections=[
      ("01", "Context", """
        <p>Reception takes the booking, the engineer fills the inspection sheet, and the cashier closes the day. Those are usually three records of the same car. Here they are one record, in Arabic, from the first booking to the daily close.</p>"""),
      ("02", "What it does", """
        <ul>
          <li><b>Booking and tracking.</b> Customers book a service or a full inspection online, then follow the job in a portal with their own customer code.</li>
          <li><b>Inspections.</b> Engineers fill the periodic and the comprehensive sheet on a tablet, and the report comes out as a printable PDF.</li>
          <li><b>Behind the counter.</b> POS, inventory, purchases and expenses sit in the same system as the bookings.</li>
          <li><b>People and the day.</b> HR records, the daily closing, and an approval step the admin signs off.</li>
          <li><b>Arabic first.</b> The interface is Arabic and right to left, written for the people who use it at the counter and in the workshop.</li>
        </ul>"""),
      ("03", "My part", """
        <p>I built it end to end: the data model, the Arabic right-to-left interface, the engineer's tablet sheets and the PDF reports they print, and the modules behind the counter from POS to the daily closing.</p>
        <p>The public demo runs on fake data and resets itself. The production system and the client's data stay private.</p>"""),
    ],
    pipe=[("01", "Book", "Online service & inspection scheduling with tracking code"),
          ("02", "Inspect", "Periodic & comprehensive tablet sheets"),
          ("03", "Report", "Certified printable Arabic PDF output"),
          ("04", "Close", "POS, inventory, HR & admin daily approval")],
  ),
  dict(
    slug="midad-fitout-routing", n="12", title="Midad · مَدَد",
    short="An Arabic RTL supply platform for fit-out work: every order line is routed by itself to the supplier that can cover it and pays the engineer the most, and the supplier and the customer never identify each other.",
    metric="routeLine", metric_label="blind multi-supplier routing",
    tagline="An Arabic RTL supply platform for fit-out work: the customer orders materials, every line is routed on its own to the supplier that can cover it and pays the engineer the most, and the two sides never identify each other.",
    role="Portfolio build, end to end",
    year="2026",
    stack="Plain HTML · CSS · JavaScript · no build step · IBM Plex Sans Arabic",
    links=[("Live demo", "https://engadhamtamer.github.io/midad-fitout-routing/"), ("GitHub", GH + "/midad-fitout-routing")],
    metrics=[("7", "screens, 4 open and 3 behind logins"), ("16", "materials in the storefront"), ("6", "suppliers, six delivery areas"), ("30/40/30", "payment plan per order"), ("Live", "public demo")],
    sections=[
      ("01", "Context", """
        <p>A fit-out order is not one purchase. It is a list of materials that no single supplier carries: one has the tiles, another the sanitary ware, a third the paint. The engineer taking the order holds an agreement with each supplier, and the commission is different in every one of them.</p>
        <p>Done by hand that means checking stock, coverage and lead time supplier by supplier, then picking one for each line. Done badly it means the customer and the supplier meet, and the engineer is cut out of the next order.</p>
        <p>Midad is the demo of both halves: routing every line to the supplier that can actually cover it and pays the engineer the most, and keeping the two sides from ever identifying each other.</p>"""),
      ("02", "What it does", """
        <ul>
          <li><b>Storefront.</b> The customer browses 16 finishing materials, builds a cart, optionally names the unit, picks a delivery area and a speed, and places the order. No supplier is ever named.</li>
          <li><b>Supplier.</b> One supplier signs in and sees only its own lines: quantity, delivery area, its contracted commission, and a button to mark a line ready for pickup. No customer name, phone, address or sale price.</li>
          <li><b>Engineer.</b> Every order, the supplier chosen for each line, the commission on each, and the courier status. Any line opens the full routing decision: every supplier, why it was excluded, and why the chosen one won.</li>
          <li><b>Courier.</b> The engineer's shipping arm collects from the supplier's warehouse and delivers to the customer. It is the only role that sees both sides, which is what keeps the other two apart.</li>
          <li><b>Accounts and admin.</b> A customer portal with invoices, a three-stage payment plan per order and spend grouped by unit, and a separate admin area that edits customers, orders, line statuses and each supplier's commission agreement.</li>
        </ul>"""),
      ("03", "The routing rule", """
        <p><code>routeLine</code> is the whole product, and the rest of the app is built around it.</p>
        <ol>
          <li><b>Exclude</b> any supplier whose stock for that product is below the quantity, whose coverage zones do not include the order's area, or whose lead time is longer than the delivery speed the customer picked.</li>
          <li><b>Rank</b> the survivors by the commission per unit in that supplier's own agreement, highest first, with ties broken on the shorter lead time and then on the larger stock.</li>
          <li><b>Assign</b> the winner to the line.</li>
        </ol>
        <p>When nothing survives, the line is not forced onto a supplier. It is flagged as needing the engineer's decision: extend the delivery window, or split the line.</p>
        <p>The commission is a contracted rate inside each supplier's agreement. It is not a percentage of the customer's sale price, and each supplier's terms are independent of the others. The interface says that where the money is shown.</p>"""),
      ("04", "Who sees what", """
        <ul>
          <li><b>Customer.</b> Own orders, own invoices, own payment stages, spend per unit. Never the supplier of a line, never a commission.</li>
          <li><b>Supplier.</b> Its own lines, quantities, delivery area and its own commission. Never the customer's name, phone, address or the sale price.</li>
          <li><b>Courier.</b> The line, the supplier's warehouse, the delivery area and the customer's contact. Never the commission or the sale price.</li>
          <li><b>Engineer and admin.</b> The engineer sees everything about routing and commission. The admin is the platform operator, not a supplier or a customer, so it is the one screen that holds both sides together.</li>
        </ul>"""),
      ("05", "What it is not", """
        <p>Every supplier, customer, price, phone number and agreement in it is fictional, there is no payment gateway, and no order leaves the page. The demo logins are printed on the screens because there is no server: accounts, sessions, orders and payments live in the browser's localStorage in plain text, with no hashing and no permission checks. The login screen, the admin login, the portal and the footer all say so, and a reset button in the admin header restores the seed data.</p>
        <p>The interface is Arabic and right to left throughout, in self-hosted IBM Plex Sans Arabic. Plain HTML, CSS and JavaScript, no framework and no build step, served by GitHub Pages from the repository root.</p>"""),
    ],
    pipe=[("01", "Order", "Customer selects finishing materials & delivery speed"),
          ("02", "Exclude", "Filter out suppliers lacking stock, zone, or lead time"),
          ("03", "Rank", "Sort survivors by commission, lead time & stock"),
          ("04", "Isolate", "Blind fulfillment via courier arm — sides never meet")],
  ),
  dict(
    slug="miqyas", n="13", title="Miqyas · مِقياس",
    short="Privacy-first CV queue analytics, Erlang C & Monte Carlo staffing counterfactuals, and non-biometric shift records — 0 days raw video retention, 9 hard limits compiled into code.",
    metric="Live Demo", metric_label="0-day video · 30 CI tests",
    tagline="Privacy-first branch operations, computer-vision queue analytics, counterfactual staffing models, and fair non-biometric shift records — with nine hard limits enforced in code.",
    role="End-to-end AI, CV pipeline, FastAPI backend & bilingual workbench",
    year="2026",
    stack="Python 3.12 · OpenCV · RT-DETR ONNX · ByteTrack · FastAPI · PostgreSQL · TimescaleDB · Valkey · MediaMTX · Docker",
    links=[("Live Workbench Demo", "miqyas-demo/index.html"), ("GitHub", GH + "/miqyas"), ("CI Workflow", GH + "/miqyas/actions/workflows/ci.yml")],
    metrics=[("0 days", "raw video retention"), ("9", "code-enforced hard limits"), ("30 / 30", "pytest & GitHub CI"), ("5 / 5", "operational failure drills"), ("0.9123", "track IDF1 (synthetic rig)"), ("15", "live RTSP activation gates")],
    sections=[
      ("01", "Context", """
        <p>Most retail analytics tools quietly cross into employee surveillance, publish unverified accuracy figures, or recommend staffing changes without statistical backing. <b>Miqyas</b> is engineered around three operational questions — and nine non-negotiable privacy and fairness boundaries compiled directly into Python code rather than toggleable settings.</p>
        <ul>
          <li><b>Where and when do queues build?</b> Entrance counting, polygon queue length with floor-plane homography metres, wait-time p50/p90, and separate abandonment tracking.</li>
          <li><b>What happens when a counter opens or closes?</b> Erlang C queueing and calibrated Monte Carlo discrete-event simulations outputting honest <code>[low, high]</code> wait-time ranges, basis labels, and plain-language assumptions.</li>
          <li><b>Who carried the rush fairly?</b> Non-biometric POS till sign-in and time-clock reconciliation with conflict surfacing, RBAC self-view isolation, and a 48-hour audited correction flow — zero scores, zero percentiles, zero leaderboards.</li>
        </ul>"""),
      ("02", "CV & Streaming Architecture", "PIPE"),
      ("03", "Hard Limits Enforced in Code", """
        <p>Every privacy and employment boundary lives in <code>src/miqyas/policy/hard_limits.py</code> and is verified by automated tests and live <code>HTTP 403</code> red-team probes:</p>
        <ul>
          <li><b>Zero facial or demographic analysis.</b> Model capability and recursive field validators block age, gender, emotion, and facial embeddings before execution.</li>
          <li><b>Zero audio &amp; zero cross-camera ReID.</b> MediaMTX strips audio at relay; tracker IDs stay strictly camera-local (<code>&lt;camera_id&gt;:&lt;int&gt;</code>) with expiring TTLs.</li>
          <li><b>Zero employee ranking or automated HR actions.</b> <code>ContributionRecord</code> uses <code>extra="forbid"</code>, UI records sort alphabetically, cross-employee reads return <code>HTTP 403</code>, and automated HR/payroll triggers are blocked.</li>
          <li><b>Evidence-gated recommendations.</b> Low-evidence windows (<code>&lt; 10 days</code> or <code>&lt; 80% coverage</code>) are downgraded, unproven causal phrasing is rejected with <code>HTTP 422</code>, and safety minimums cannot be overridden.</li>
          <li><b>Commercial-safe stack &amp; gated live RTSP.</b> Apache-2.0 RT-DETR ONNX / OpenCV (zero Ultralytics AGPL-3.0 weights, excluded datasets blocked in code), and all 15 live camera gates stay closed by default until signed.</li>
        </ul>"""),
      ("04", "Interactive Workbench", """
        <p>In the repository (<code>miqyas serve</code> / Docker Compose), the bilingual workbench (English LTR and Arabic RTL) runs against the Python CV pipeline, FastAPI REST, WebSockets, and TimescaleDB OSS — where the four screenshots below were captured.</p>
        <p>The public <a href="miqyas-demo/index.html">Live Workbench Demo</a> hosted on this portfolio is a standalone browser-native port (<code>miqyas-engine.js</code>) with no backend server: it runs the Erlang C and Monte Carlo queueing models, Queue FSM, client-side video motion analysis with pre-inference masking, RBAC isolation, and hard-limit refusals directly in your browser, with zero frames uploaded.</p>
        <div class="case-gallery">
          <figure><img src="assets/miqyas-01-cv-replay.webp" width="1440" height="980" alt="Miqyas CV Pipeline Replay Workbench showing derived telemetry, pre-inference privacy mask, and event stream" decoding="async"><figcaption class="mono">01 · Derived-Only CV Pipeline Replay &amp; Privacy Masking</figcaption></figure>
          <figure><img src="assets/miqyas-02-counterfactual.webp" width="1440" height="980" alt="Miqyas Erlang C and Monte Carlo counterfactual comparison with evidence gate" decoding="async"><figcaption class="mono">02 · Counterfactual Staffing &amp; Evidence-Gated Engine</figcaption></figure>
          <figure><img src="assets/miqyas-03-shift-rbac.webp" width="1440" height="980" alt="Miqyas non-biometric shift records with RBAC self-view isolation and 48h correction audit log" decoding="async"><figcaption class="mono">03 · Non-Biometric Shift Records &amp; 5-Role RBAC</figcaption></figure>
          <figure><img src="assets/miqyas-04-hard-limits-rtl.webp" width="1440" height="980" alt="Miqyas Arabic RTL Hard Limits Red-Team Lab returning HTTP 403 and synthetic accuracy bench" decoding="async"><figcaption class="mono">04 · Hard-Limits Red-Team Lab &amp; Full Arabic RTL</figcaption></figure>
        </div>"""),
      ("05", "Measured Verification & Transparency", """
        <p>All metrics are explicitly tagged with their source (<code>synthetic_test_rig</code>) and validated in GitHub Actions CI across 30 automated pytest cases:</p>
        <ul>
          <li><b>Section 13 Accuracy Bench (3 synthetic <code>.mp4</code> clips).</b> <code>0.00</code> normal &amp; peak entry/exit MAPE, <code>1.00</code> line-crossing F1, <code>0.20</code> queue-length MAE, <code>0.0s</code> wait-time MAE/p90 error, <code>0.9123</code> track continuity IDF1, and <code>1.00</code> black/freeze fault gap detection.</li>
          <li><b>5 Operational Failure Drills (zero silent interpolation).</b> Verified clean <code>DATA_GAP</code> logging and recovery across camera unplug (dead-stream alert ≤ 60s), network outage with idempotent SQLite WAL replay, disk-full <code>ENOSPC</code>, NTP clock drift &gt; 2s rejection, and model crash/restart.</li>
          <li><b>Deployment honesty.</b> Synthetic rig benchmarks validate math, tracking, and fault handling — not live branch accuracy. Real pilot accuracy requires 20–40 hours of double-annotated footage (<code>Cohen's kappa &gt;= 0.80</code>) before unlocking Phase 2 live RTSP gates.</li>
        </ul>"""),
    ],
    pipe=[("01", "Mask & Monitor", "MediaMTX audio-stripped RTSP, pre-inference PIN-pad blackout, NTP & DATA_GAP health"),
          ("02", "Detect & Track", "Apache-2.0 RT-DETR ONNX / OpenCV detectors + camera-local ByteTrack TTL IDs"),
          ("03", "Model & Gate", "Queue FSM, homography metres, Erlang C + Monte Carlo counterfactuals & evidence gate"),
          ("04", "Enforce & Audit", "9 hard limits in code, 5-role RBAC, 0-day raw video, 30 pytest + 5 failure drills in CI")],
  ),
  dict(
    slug="roadvision", n="14", title="RoadVision",
    short="Vehicle detection, tracking, line counts and homography speed estimates from one fixed traffic camera, recounted live in the browser.",
    metric="~75 ms", metric_label="recount, 402 frames",
    tagline="A fixed traffic camera turned into line counts, speed estimates and safety alerts, with the counting line redrawn live in the browser.",
    role="Solo: detection, tracking, calibration, alert rules and the browser viewer",
    year="Dec 2026",
    stack="Python \u00b7 YOLOv8n \u00b7 ByteTrack \u00b7 OpenCV \u00b7 FastAPI \u00b7 HTML5 Canvas",
    links=[("Live demo", "https://engadhamtamer.github.io/car-detection/"), ("GitHub", GH + "/car-detection")],
    metrics=[("402", "frames analysed"), ("68", "persistent tracks"), ("18", "line crossings"),
             ("11", "safety alerts"), ("144 m", "calibrated road length"), ("~75 ms", "recount in Python")],
    sections=[
      ("01", "Context", """
        <p>The camera was already on the gantry and the counting was still done by hand. A fixed view of a dual carriageway gives you most of what a traffic count needs \u2014 position, direction, and a road plane you can measure \u2014 provided you can keep one identity on each vehicle across frames.</p>
        <p>The constraint that shaped the build was the demo: it had to open in a browser with no install, no Python server and no GPU. So the detections are computed once and committed, and everything a visitor can change \u2014 the counting line, the calibration corners, the alert thresholds \u2014 is recomputed in the page while they drag it.</p>"""),
      ("02", "Approach", """
        <ul>
          <li><b>Detection.</b> YOLOv8n over the COCO traffic classes, with class-agnostic NMS so one van is not simultaneously a car and a truck, and weights loaded from disk only, never fetched at runtime.</li>
          <li><b>Tracking.</b> ByteTrack with a 45-frame track buffer and a 0.82 match threshold. Detections that live under three frames are dropped, and each track's class label is settled by a confidence-weighted majority vote, so ids and labels stop flickering.</li>
          <li><b>Counting.</b> A vehicle counts when its box centroid crosses the drawn segment: once per track per direction, with a 3 px hysteresis band so jitter on the line cannot count the same car twice. Counts are kept per class and per direction, live at the playhead and for the whole clip.</li>
          <li><b>Speed.</b> A four-point ground-plane homography calibrated on the road markings: 7.3 m across two 3.65 m lanes, 144 m along from sixteen 9 m dash cycles. Speed is a median of slopes over a sliding window, frame pairs whose box height changes out of proportion to their width are rejected as occlusion, acceleration is clamped to 8 m/s\u00b2, and every value is labelled an estimate.</li>
          <li><b>Alerts.</b> Four rules: over the speed limit, excessive speed, wrong-way against the calibrated direction, and entry into a drawn restricted zone. Each alert carries the track, class, frame, timestamp and estimated speed, and clicking one seeks the video to that frame.</li>
        </ul>"""),
      ("03", "Result and limits", """
        <p>On the 402-frame clip the tracker holds 68 tracks and the default line counts 18 crossings, 11 in one direction and 7 in the other. The four alert rules fire 11 times: 8 over the limit, 2 excessive, 1 restricted-zone entry and 0 wrong-way. Track #104 comes out at a median of 49.2 km/h and a maximum of 51.5.</p>
        <p>What it is not: the speeds are geometric estimates from a homography, never checked against radar, and they get worse at the far edge of the calibration quad. Classes come from a COCO model. The demo runs on a 16-second cached clip, and that clip has no wrong-way driver, so the rule honestly reads zero until the calibrated direction is flipped. The counting and alert logic in the page is a JavaScript port of the Python modules, and the repository keeps a Node-versus-Python parity test so the two cannot quietly disagree.</p>"""),
    ],
    pipe=[("01", "Detect", "YOLOv8n, COCO traffic classes, local weights"),
          ("02", "Track", "ByteTrack, persistent ids, per-track class vote"),
          ("03", "Count", "Centroid crossing of a drawn line, by class and direction"),
          ("04", "Estimate & alert", "4-point homography speed, four safety rules")],
  ),
]

CERT_ROWS = [
  ("NVIDIA Deep Learning Institute", [
    ("Generative AI", "", "Dec 2025"),
    ("Building RAG agents with LLMs", "", "Dec 2025"),
    ("LLM applications with prompt engineering", "", "Jan 2025"),
    ("AI for all: basics to GenAI practice", "", "Nov 2025"),
    ("Getting started with deep learning", "", "Sep 2025"),
  ]),
  ("Cloud and infrastructure", [
    ("Cloud Architect summer training, NTI", "120 h, 93%", "Jul 2025"),
    ("AI Practitioner, AWS via Manara", "", "Oct 2025"),
    ("Introduction to cloud computing, AWS via Manara", "", "Oct 2025"),
  ]),
  ("Programmes and professional", [
    ("ITIDA gigs freelancing programme", "", "Feb 2026"),
    ("Fundraising and sponsorship diploma, AAST", "", "Dec 2025"),
    ("Data analytics and BI, ITI", "162 h", "2026"),
    ("Machine learning, Syndicate of Engineers", "60 h", "Oct 2024"),
    ("Python programming basics, MaharaTech", "", ""),
  ]),
]

STACK = [
  ("Languages", "Python, C/C++, SQL, JavaScript, Assembly"),
  ("ML and deep learning", "PyTorch, TensorFlow, Keras, scikit-learn, XGBoost, TensorRT"),
  ("Computer vision", "YOLOv8, OpenCV, instance segmentation, thermal imaging"),
  ("NLP and generative AI", "Hugging Face, LLMs, RAG, prompt engineering, spaCy"),
  ("Cloud and DevOps", "AWS (SageMaker, EC2, Lambda), Docker, Git, Linux"),
  ("Edge and robotics", "Jetson, Raspberry Pi, ROS Noetic, sensor fusion, SLAM, Gazebo"),
  ("Web", "Next.js, React, Supabase, Tailwind CSS"),
  ("Business systems", "ERP customisation, integrations, workflow automation, reporting"),
]

TIMELINE = [
  ("Mar 2026 – now", "AI engineering intern, Yashfii", "Remote"),
  ("Jun 2026 – now", "Co-founder and CTO, Apex Group", "Ismailia, Egypt"),
  ("Dec 2025", "Freelance full-stack developer", "Remote"),
  ("Nov 2025 – Dec 2025", "Computer vision and RL projects", "New Ismailia National University"),
  ("Apr 2025 – May 2025", "AI engineering researcher and developer, intern", "New Ismailia National University"),
  ("Nov 2023 – Oct 2025", "Head of business development, Rally Society", "NINU branch, Ismailia"),
  ("Oct 2022 – May 2027", "Engineer's degree in Artificial Intelligence", "New Ismailia National University"),
]

# ---------------------------------------------------------------- helpers
FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E"
           "%3Crect width='32' height='32' fill='%23131211'/%3E%3Ctext x='16' y='22' "
           "font-family='monospace' font-size='13' fill='%23EFEAE0' text-anchor='middle'%3EAT%3C/text%3E%3C/svg%3E")

def head(title, desc, r="", canonical=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#EFEAE0">
<meta name="author" content="Adham Tamer">
<meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE}/assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&family=Space+Grotesk:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}site.css">
</head>
<body>
<script>document.documentElement.className+=" js";</script>
<a class="skip" href="#main">Skip to content</a>
<div class="progress" aria-hidden="true"></div>
<div class="rail" aria-hidden="true"><span>Adham Tamer · AI engineer · Ismailia, Egypt</span></div>
"""

def topnav(r=""):
    return f"""<header class="top" id="top">
  <a class="brand" href="{r}index.html" aria-label="Adham Tamer, home">
    <span class="brand-mark" aria-hidden="true">AT</span>
    <span class="brand-name">Adham Tamer</span>
  </a>
  <nav aria-label="Main">
    <a href="{r}index.html#work">Work</a>
    <a href="{r}index.html#apex">Apex</a>
    <a href="{r}index.html#about">About</a>
    <a href="{r}index.html#contact" class="hide-sm">Contact</a>
  </nav>
</header>
"""

def foot(r=""):
    return f"""<footer class="wrap">
  <div class="foot">
    <span class="mono">© <span data-year>2026</span> Adham Tamer · Ismailia, Egypt</span>
    <span class="mono"><span data-clock>--:--</span> local · <a class="to-top" href="#top">Back to top ↑</a></span>
  </div>
</footer>
<script src="{r}site.js" defer></script>
<script src="{r}scene.js" defer></script>
</body>
</html>
"""

def arrow():
    return '<svg class="arw" width="14" height="14" viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M3 11L11 3M11 3H5M11 3V9" stroke="currentColor" stroke-width="1.4"/></svg>'

def project_row(p):
    return f"""  <a class="row" href="{p['slug']}.html" data-reveal>
    <span class="idx">{p['n']}</span>
    <h3>{p['title']}</h3>
    <span class="desc">{p['short']}</span>
    <span class="metric"><b>{p['metric']}</b><span>{p['metric_label']}</span></span>
    <span class="arw">{arrow()}</span>
  </a>
"""

# ---------------------------------------------------------------- home
def build_home():
    rows = "".join(project_row(p) for p in PROJECTS)
    services = [
      ("01", "Business systems", "ERP implementation, customisation, migration and support, mostly Odoo, mapped to how the company actually works."),
      ("02", "Business advisory", "Financial and management consulting, operational review, audit support and feasibility studies."),
      ("03", "Web and digital", "Company sites, e-commerce, landing pages and search, built to be maintained rather than relaunched."),
      ("04", "Cloud and infrastructure", "Hosting, server setup, migrations and the boring availability work that nobody notices until it fails."),
    ]
    svc = "".join(f'<div><span class="n">{n}</span><h4>{t}</h4><p>{d}</p></div>' for n, t, d in services)
    sectors = "".join(f"<span>{s}</span>" for s in
        ["Construction", "Transport", "Trading", "Warehousing", "Accounting", "Manufacturing", "Retail", "Healthcare"])
    stack = "".join(f'<div><h4>{t}</h4><p>{v}</p></div>' for t, v in STACK)
    certs = "".join(f'<li><b>{n}</b><span>{d}</span></li>' for _, rows in CERT_ROWS for n, _, d in rows)
    tl = "".join(f'<div class="tl-row"><span class="when">{w}</span><div><h4>{t}</h4><p class="where">{p}</p></div></div>' for w, t, p in TIMELINE)

    return head(
      "Adham Tamer · AI engineer in Ismailia, Egypt",
      "Adham Tamer builds machine learning systems that run outside a notebook: edge AI, computer vision and the ERP systems behind real businesses. Co-founder and CTO of Apex Group.",
      canonical=BASE + "/") + topnav() + f"""
<main id="main">
  <section class="hero wrap">
    <div class="eyebrow mono">
      <span><i class="dot"></i>AI engineer</span>
      <span class="label">Ismailia, Egypt</span>
      <span class="label">Open to AI/ML roles</span>
    </div>
    <h1 class="name"><span class="line"><span>Adham</span></span><span class="line"><span>Tamer</span></span></h1>
    <div class="hero-grid">
      <div>
        <p class="lede">I build machine learning systems that have to work outside a notebook: detection on a Jetson inside a burning building, an agent that moves a kilowatt hour, <em>ERP that runs a warehouse</em>.</p>
        <p style="max-width:44ch;color:var(--ink-70);margin-bottom:2rem">Co-founder and CTO at Apex Group. Reading for an Engineer's degree in Artificial Intelligence, 2022 to 2027.</p>
        <div class="hero-actions">
          <a class="btn fill" href="#work">See the work {arrow()}</a>
          <a class="btn" href="mailto:{EMAIL}">Email me</a>
        </div>
        <dl class="facts mono">
          <div><dt class="label">Now</dt><dd>Co-founder and CTO, Apex Group</dd></div>
          <div><dt class="label">Focus</dt><dd>Edge AI · vision · business systems</dd></div>
          <div><dt class="label">Studying</dt><dd>Engineer's degree in Artificial Intelligence, 2022–2027</dd></div>
          <div><dt class="label">Local time</dt><dd><span data-clock>--:--</span></dd></div>
        </dl>
      </div>
      <figure class="portrait">
        <span class="cross tl" aria-hidden="true"></span><span class="cross br" aria-hidden="true"></span>
        <div class="frame">
          <picture>
            <source type="image/webp" srcset="adham-480.webp 480w, adham-900.webp 900w" sizes="(max-width: 860px) 78vw, 34vw">
            <img src="adham-900.jpg" srcset="adham-480.jpg 480w, adham-900.jpg 900w"
                 sizes="(max-width: 860px) 78vw, 34vw" width="900" height="854"
                 alt="Adham Tamer" fetchpriority="high" decoding="async">
          </picture>
        </div>
        <figcaption class="mono"><span>fig. 01</span><span>Ismailia, Egypt</span></figcaption>
      </figure>
    </div>
  </section>

  <section class="field" aria-label="Live point cloud, rendered in WebGL">
    <canvas id="field" class="field-canvas" aria-hidden="true"></canvas>
    <div class="field-meta mono">
      <span>fig. 02 — perception field</span>
      <span class="field-stat">4,096 points · webgl · runs on the gpu</span>
    </div>
  </section>

  <div class="marquee" aria-hidden="true">
    <div class="marquee-track">
      <ul>
        <li>85% mAP@0.5 on device</li><li>35 ms inference</li><li>0.3 m/min drift</li>
        <li>10.78% energy saved</li><li>235,436 hieroglyphs annotated</li><li>First place, CU-AI NEXUS 2026</li>
        <li>3.8M triples into FalkorDB</li><li>98.5% spam accuracy</li>
      </ul>
      <ul>
        <li>85% mAP@0.5 on device</li><li>35 ms inference</li><li>0.3 m/min drift</li>
        <li>10.78% energy saved</li><li>235,436 hieroglyphs annotated</li><li>First place, CU-AI NEXUS 2026</li>
        <li>3.8M triples into FalkorDB</li><li>98.5% spam accuracy</li>
      </ul>
    </div>
  </div>

  <section class="sec wrap" id="work">
    <div class="sec-head">
      <div><span class="mono num">02</span><span class="mono label">Selected work</span></div>
      <div>
        <h2>Nine systems, built to run outside a notebook.</h2>
        <p>Each one had a constraint that made it hard: no cloud, no GPS, no labelled data, or a client waiting on a live demo. Open any of them for the engineering.</p>
      </div>
    </div>
    <div class="rows">{rows}</div>
    <p class="mono label" style="margin-top:1.6rem;line-height:2">Also on GitHub: falkorMG, a Python library that reproduces metagraph operations on FalkorDB · falkorMG-UI, the interface for a rule-based semantic system · Premier League EDA. <a href="{GH}" style="color:var(--ink)">github.com/EngAdhamTamer</a></p>
  </section>

  <section class="sec wrap" id="award">
    <div class="sec-head">
      <div><span class="mono num">03</span><span class="mono label">Recognition</span></div>
      <div><h2>First place, and a team I would work with again.</h2></div>
    </div>
    <div class="award">
      <div class="big" data-reveal>1st<small>CU-AI NEXUS 2026<br>Cairo University, Nov 2026</small></div>
      <div data-reveal>
        <h3>Dengineers won the hackathon with AI Doctor Friend.</h3>
        <p style="color:var(--ink-70);max-width:52ch">Seven students from different universities, one clinical decision-support system that reads Egyptian-dialect doctor-patient conversations, documents the visit, suggests questions and flags drug interactions, while leaving every decision with the physician. The team prize was EGP 100,000.</p>
        <ul>
          <li><b>1,033</b><span>students entered</span></li>
          <li><b>217</b><span>teams</span></li>
          <li><b>36</b><span>universities</span></li>
        </ul>
        <p style="margin-top:1.6rem"><a href="ai-doctor-friend.html" style="color:var(--ink);text-decoration:none;border-bottom:1px solid var(--accent);padding-bottom:2px">How AI Doctor Friend works →</a></p>
      </div>
    </div>
  </section>

  <section class="band" id="apex">
    <div class="wrap">
      <div class="sec-head">
        <div><span class="mono num">04</span><span class="mono label">Apex Group</span></div>
        <div>
          <h2>The other half of the work: a company that ships business systems.</h2>
          <p>I co-founded Apex Group in June 2026 and lead the technical side. We implement and customise ERP, automate the workflows around it, connect systems that were never meant to talk, and build the websites and servers underneath.</p>
        </div>
      </div>
      <div class="services">{svc}</div>
      <div class="sectors">{sectors}</div>
      <a class="cta" href="{APEX}" target="_blank" rel="noopener">apexerp.dev {arrow()}</a>
    </div>
  </section>

  <section class="sec wrap" id="about">
    <div class="sec-head">
      <div><span class="mono num">05</span><span class="mono label">About</span></div>
      <div><h2>The model is the easy part.</h2></div>
    </div>
    <div class="about">
      <div data-reveal>
        <p class="first">I am an AI engineering student in Ismailia who kept getting asked to fix the thing after the model worked.</p>
        <p>Most of what I build starts from a constraint rather than a paper. FIRE-EDGE had to answer in 35 ms on a $600 board, because a firefighter cannot wait for a server. The energy agent had to run on a Raspberry Pi. The barber shop had to take a booking from a phone on a slow connection. That pressure is what makes the work interesting to me.</p>
        <p>At Apex Group the same pressure looks like a warehouse that counts stock by hand, or a finance team reconciling two systems that disagree. I like both ends of it: the model, and the Tuesday when somebody has to use it.</p>
        <p>I am looking for an AI or ML team where the work ships, and where the person who built it is still around when it does.</p>
      </div>
      <div data-reveal>
        <div class="tl">{tl}</div>
      </div>
    </div>
  </section>

  <section class="sec wrap" id="stack">
    <div class="sec-head">
      <div><span class="mono num">06</span><span class="mono label">Stack</span></div>
      <div><h2>What I actually use.</h2><p>Not everything I have touched. The tools that show up in the repositories and the client work.</p></div>
    </div>
    <div class="stack">{stack}</div>
    <h3 style="margin:clamp(36px,5vw,60px) 0 1rem;font-size:clamp(1.2rem,2.4vw,1.6rem)">Training and certifications</h3>
    <ul class="certs">{certs}</ul>
  </section>

  <section class="contact wrap" id="contact">
    <span class="mono num" style="color:var(--accent);display:block;margin-bottom:.6rem">07</span>
    <span class="mono label">Contact</span>
    <a class="big-mail" href="mailto:{EMAIL}"><span>{EMAIL}</span></a>
    <p style="max-width:46ch;color:var(--ink-70)">The fastest way to reach me is email. I answer in English or Arabic, and I would rather hear about a real problem than a formal brief.</p>
    <div class="links">
      <a href="mailto:{EMAIL}"><span class="k">Email</span><span class="v">Write to me</span></a>
      <a href="{GH}" target="_blank" rel="noopener"><span class="k">GitHub</span><span class="v">EngAdhamTamer</span></a>
      <a href="{LI}" target="_blank" rel="noopener"><span class="k">LinkedIn</span><span class="v">in/adhamtamer</span></a>
      <a href="{APEX}" target="_blank" rel="noopener"><span class="k">Company</span><span class="v">apexerp.dev</span></a>
    </div>
  </section>
</main>
""" + foot()

# ---------------------------------------------------------------- case pages
def build_case(p, prev, nxt):
    secs = ""
    for num, title, body in p["sections"]:
        if body == "PIPE":
            body = '<div class="pipe">' + "".join(
                f'<div><span class="n">{n}</span><div><b>{t}</b><span>{d}</span></div></div>'
                for n, t, d in p["pipe"]) + "</div>"
        secs += f"""
    <section class="case-body wrap">
      <div class="side"><span class="mono num">{num}</span><h3>{title}</h3></div>
      <div class="main">{body}</div>
    </section>"""

    metrics = ""
    if p["metrics"]:
        metrics = '<div class="metrics">' + "".join(
            f"<div><b>{v}</b><span>{l}</span></div>" for v, l in p["metrics"]) + "</div>"

    meta_links = " · ".join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t, u in p["links"]) or "Code private"
    meta = f"""<div class="case-meta">
      <div><span class="k">Role</span><span class="v">{p['role']}</span></div>
      <div><span class="k">Year</span><span class="v">{p['year']}</span></div>
      <div><span class="k">Stack</span><span class="v">{p['stack']}</span></div>
      <div><span class="k">Links</span><span class="v">{meta_links}</span></div>
    </div>"""

    pager = f"""<div class="pager wrap">
      <a class="prev" href="{prev['slug']}.html"><span class="k">← Previous</span><span class="t">{prev['title']}</span></a>
      <a class="next" href="{nxt['slug']}.html"><span class="k">Next →</span><span class="t">{nxt['title']}</span></a>
    </div>"""

    desc = p["short"]
    return head(f"{p['title']} · Adham Tamer", desc, r="", canonical=f"{BASE}/{p['slug']}.html") + topnav("") + f"""
<main id="main">
  <div class="case-head wrap">
    <a class="back mono" href="index.html#work">← All work</a>
    <p class="mono" style="color:var(--accent);margin-bottom:1rem">Project {p['n']} / 08</p>
    <h1>{p['title']}</h1>
    <p class="case-lede">{p['tagline']}</p>
    {meta}
    {metrics}
  </div>
  {secs}
  <div class="wrap" style="padding-bottom:clamp(48px,7vw,90px)"></div>
  {pager}
</main>
""" + foot("")

def build_404():
    return head("Not found · Adham Tamer", "That page does not exist.", canonical=BASE + "/404.html") + topnav() + """
<main id="main">
  <div class="nf wrap">
    <div class="code">404</div>
    <p class="mono label">This page does not exist, or it moved.</p>
    <p><a class="btn" href="/adham-portfolio/index.html">Back to the site</a></p>
  </div>
</main>
""" + foot()

def main():
    with open(os.path.join(ROOT, "index.html"), "w") as f:
        f.write(build_home())
    n = len(PROJECTS)
    for i, p in enumerate(PROJECTS):
        prev = PROJECTS[(i - 1) % n]
        nxt = PROJECTS[(i + 1) % n]
        with open(os.path.join(ROOT, p["slug"] + ".html"), "w") as f:
            f.write(build_case(p, prev, nxt))
    with open(os.path.join(ROOT, "404.html"), "w") as f:
        f.write(build_404())

    urls = [BASE + "/"] + [f"{BASE}/{p['slug']}.html" for p in PROJECTS]
    today = datetime.date.today().isoformat()
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u in urls:
        sm += f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n"
    sm += "</urlset>\n"
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write(sm)
    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    with open(os.path.join(ROOT, ".nojekyll"), "w") as f:
        f.write("")
    print("built", 1 + n + 1, "pages")

if __name__ == "__main__":
    main()


# ---------------------------------------------------------------------------
# Live demos. They are full projects whose interactive case lives on the live
# demo itself, so they render as project rows and palette entries with an
# external href instead of generating a local case page here.
DEMOS = [
  dict(n="15", title="Quotation · عرض سعر", href="https://engadhamtamer.github.io/boq-to-quote/",
       metric="Live", metric_label="public demo",
       stack="HTML · CSS · JavaScript · BOQ Costing Engine",
       short="A bill of quantities turned into a priced quotation for a fit-out contractor: every line costed from its material rate and labour hours, overhead and margin built on top, and the five rate assumptions changeable so the whole quote moves."),
  dict(n="16", title="Sufra · سُفرة", href="https://engadhamtamer.github.io/sufra-restaurant-orders/",
       metric="Live", metric_label="public demo",
       stack="HTML · CSS · JavaScript · Live Queue Dispatch",
       short="An Arabic RTL restaurant ordering system: a storefront, a live kitchen screen, a courier app and a customer account, built around one idea — the delivery time is computed from the kitchen's real queue, and when the kitchen is full the site offers the next slot it can actually keep instead of over-promising."),
  dict(n="17", title="Tahsil · تحصيل", href="https://engadhamtamer.github.io/tahsil-collections/",
       metric="Live", metric_label="public demo",
       stack="HTML · CSS · JavaScript · Receivables & Aging Engine",
       short="Collections for a Cairo distributor: every invoice carries its days late and its aging bucket, a partial receipt prints the amount in Arabic words, a promise that passes its date turns broken and climbs the list, and the reminder message is generated from the invoice's own numbers instead of being typed."),
  dict(n="18", title="Raseed · رصيد", href="https://engadhamtamer.github.io/raseed-stock-purchasing/",
       metric="Live", metric_label="public demo",
       stack="HTML · CSS · JavaScript · Inventory & PO Engine",
       short="Stock and purchasing for a small hardware shop: every suggested order quantity shows its arithmetic, the draft purchase order is grouped by supplier, and receiving updates stock and writes a movement."),
  dict(n="19", title="AegisVision QC", href="aegisvision/index.html",
       metric="8 items", metric_label="3 defects · 15 s run",
       stack="HTML · CSS · JavaScript · Recorded Run Replay",
       short="A recorded inspection run replayed as a factory control screen: the clip as the line feed, KPI tiles that advance with the video, a defect event log that appends at each alert, and a PLC panel firing the rejector, stack light and siren. Every figure on the page was read off the rendered clip's own HUD."),
]
