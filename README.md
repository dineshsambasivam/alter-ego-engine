# alter-ego-engine

> **A Multi-Me framework for autonomous scouting and taste filtering.**  
> This repository is a working prototype of a multi-persona proxy engine that replaces manual multi-tab searching with specialized, opinionated daily briefs—built to be deconstructed and rebuilt.

---

## 1. The Problem Statement
Every day, we run the same manual **"pull" loop** across too many tabs:
- Checking what just dropped on Netflix, then cross-referencing IMDb, Letterboxd, and Reddit to figure out if a movie is *actually* worth watching.
- Sifting through breaking AI/tech news (or any field) to separate real architectural breakthroughs from PR hype.
- Checking local weather or domain-specific signals that matter today.

Existing aggregators and AI chatbots either give generic rankings or lack personal context, skepticism, and dealbreakers. The bottleneck isn't access to information—it's **filtering for your exact judgment**.

## 2. Target Users
- **Primary:** Myself—using this as a real-world testbed to shift from manual browsing to a high-signal "push" brief.
- **Secondary:** Any user—regardless of profession (e.g., PM, software engineer, civil engineer, designer)—who wants personalized alter egos generated automatically without having to write complex prompts or manually configure agents.

## 3. Success Metric (Impact)
- **Onboarding:** Complete initial taste calibration and auto-generate the first daily brief in **under 45 seconds** with zero heavy typing.
- **Daily Utility:** Cut daily browsing and cross-checking time from **~30 minutes across 6+ tabs** to **under 2 minutes in 1 brief**, targeting a **70%+ "glad I saw this" hit rate** after 7 days of use.

---

## 4. Product Flow: Zero-Friction Onboarding → Auto-Segmentation
Instead of asking users to manually write persona files, `alter-ego-engine` uses **Progressive Profiling** to build and segment alter egos automatically:

1. **Pick Your Worlds (Visual Chips):** Select 2–4 domains to filter (e.g., *Movies & Shows*, *My Profession / Tech*, *Local News & Weather*).
2. **Rapid "This or That" Calibration:** Quick binary cards and a single *Strict Filter ↔ Broad Explorer* slider to capture tone, pacing, and dealbreakers.
3. **Optional Signal Linking (with API-Realistic Fallbacks):**
   - **YouTube:** Official OAuth (`youtube.readonly`) to read subscriptions and liked videos.
   - **Netflix:** No public watch-history API → frictionless `ViewingHistory.csv` upload or quick region/title picks.
   - **X (Twitter):** Paid/restricted API tiers → lightweight paste of 3–5 trusted handles.
4. **Auto-Segmentation:** Clusters the user's answers and linked signals to automatically generate separate **Persona Profiles** and assign matching **Scouts**.

---

## 5. Core Architecture (Multi-Persona Design)
Instead of building one bloated assistant, `alter-ego-engine` separates the **onboarding/segmentation layer**, the **brain (persona rules)**, the **hands (scouts)**, and the **filter (critic)**:

1. **Onboarding & Segmenter** — Converts quick user choices and optional account exports into structured persona profiles automatically.
2. **Persona Profiles (`/profiles`)** — Generated Markdown configs defining each alter ego's role, location, taste rules, skepticism bar, and hard dealbreakers.
3. **Scouts (`/v1/scouts`)** — Modular tools that fetch raw signals from the web (e.g., Netflix + IMDb/Letterboxd/Reddit, industry news, Weather).
4. **The Critic (`/v1/critic.py`)** — The "judgment layer" that evaluates raw scout results against a specific profile, **rejects ~90% of the noise**, and explains *why* the remaining picks made the cut (including flaws/trade-offs).

```text
alter-ego-engine/
├── README.md                     # Problem, Users, Onboarding, Impact, Architecture
├── DECONSTRUCTION.md             # v1 post-mortem: what broke & what I cut for v2
├── profiles/                     # Auto-generated (or sample) persona configs
│   ├── dinesh_movies.md          # Netflix + IMDb/Letterboxd/Reddit taste rules
│   ├── dinesh_ai_pm.md           # High-signal AI/Product breakthroughs filter
│   └── example_civil_eng.md      # Placeholder showing cross-profession adaptability
├── v1/
│   ├── onboarding.py             # Minimal 4-step wizard -> auto-generates profiles
│   ├── scouts/
│   │   ├── movie_scout.py        # Gathers new releases & cross-checks sentiment
│   │   ├── tech_scout.py         # Gathers breaking tech/AI news
│   │   └── weather_scout.py      # Checks actionable local weather anomalies
│   ├── critic.py                 # Applies persona rules to reject noise
│   └── run_brief.py              # Orchestrates scouts -> critic -> daily_brief.md
└── v2/                           # Rebuild phase (after 1 week of deconstruction)
