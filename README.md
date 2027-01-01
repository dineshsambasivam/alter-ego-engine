# alter-ego-engine

> **A Multi-Me framework for autonomous scouting and taste filtering.**  
> *In the AI era, building is cheap and choosing is expensive.* This repository is a working prototype of a multi-persona proxy engine that replaces manual multi-tab searching with specialized, opinionated daily briefs—built to be deconstructed and rebuilt.

---

## 1. The Problem Statement
Every day, we run the same manual **"pull" loop** across too many tabs:
- Checking what just dropped on Netflix, then cross-referencing IMDb, Letterboxd, and Reddit to figure out if a movie is *actually* worth watching.
- Sifting through breaking AI/tech news (or any field) to separate real architectural breakthroughs from PR hype.
- Checking local weather or domain-specific signals that matter today.

Existing aggregators and AI chatbots either give generic rankings or lack personal context, skepticism, and dealbreakers. The bottleneck isn't access to information—it's **filtering for your exact judgment**.

## 2. Target Users
- **Primary:** Myself—using this as a real-world testbed to shift from manual browsing to a high-signal "push" brief.
- **Secondary:** Any builder, PM, engineer, or lifelong learner who wants to fork a lightweight, reusable engine and spawn their own squad of alter egos (e.g., *Movie Critic*, *AI Strategy PM*, *Civil Engineering Scout*) simply by swapping Markdown profile files.

## 3. Success Metric (Impact)
- Cut daily browsing and cross-checking time from **~30 minutes across 6+ tabs** to **under 2 minutes in 1 brief**.
- Achieve a **70%+ "glad I saw this" hit rate** across surfaced items after 7 days of daily use.

---

## 4. Core Architecture (Multi-Persona Design)
Instead of building one bloated assistant, `alter-ego-engine` separates the **brain (persona rules)** from the **hands (scouts)** and the **filter (critic)**:

1. **Persona Profiles (`/profiles`)** — Plain Markdown files defining each alter ego's role, location, taste rules, skepticism bar, and hard dealbreakers.
2. **Scouts (`/v1/scouts`)** — Modular tools that fetch raw signals from the web (e.g., Netflix + IMDb/Letterboxd/Reddit, AI/Tech news, Weather).
3. **The Critic (`/v1/critic.py`)** — The "judgment layer" that evaluates raw scout results against a specific profile, **rejects ~90% of the noise**, and explains *why* the remaining picks made the cut (including flaws/trade-offs).

```text
alter-ego-engine/
├── README.md                     # Problem, Users, Impact, Architecture
├── DECONSTRUCTION.md             # v1 post-mortem: what broke & what I cut for v2
├── profiles/
│   ├── dinesh_movies.md          # Netflix + IMDb/Letterboxd/Reddit taste rules
│   ├── dinesh_ai_pm.md           # High-signal AI/Product breakthroughs filter
│   └── example_civil_eng.md      # Sample persona showing how anyone can fork & swap
├── v1/
│   ├── scouts/
│   │   ├── movie_scout.py        # Gathers new releases & cross-checks sentiment
│   │   ├── tech_scout.py         # Gathers breaking tech/AI news
│   │   └── weather_scout.py      # Checks actionable local weather anomalies
│   ├── critic.py                 # Applies persona rules to reject noise
│   └── run_brief.py              # Orchestrates scouts -> critic -> daily_brief.md
└── v2/                           # Rebuild phase (after 1 week of deconstruction)
