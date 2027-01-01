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
- **Secondary:** Any user—regardless of profession (e.g., PM, software engineer, civil engineer, designer)—who wants personalized alter egos generated automatically without having to write complex prompts or manually configure agents.

## 3. Success Metric (Impact)
- **Onboarding:** Complete initial taste calibration and auto-generate the first daily brief in **under 45 seconds** with zero heavy typing.
- **Daily Utility:** Cut daily browsing and cross-checking time from **~30 minutes across 6+ tabs** to **under 2 minutes in 1 brief**, targeting a **70%+ "glad I saw this" hit rate** after 7 days of use.

---

## 4. Onboarding & Auto-Segmentation Design

Most personalization tools fail during onboarding because they ask users to type essays or fill out 15+ fields. `alter-ego-engine` uses **Zero-Typing Progressive Profiling** to build and segment alter egos in **under 45 seconds**.

### 4.1 The 4-Step User Flow (Anti-Boredom Design)

| Step | Screen Goal | Interaction Type | Time | What It Captures |
| :--- | :--- | :--- | :--- | :--- |
| **1. Pick Worlds** | Choose which domains to filter | Visual tappable chips (pick 2–4) | ~10s | High-level alter ego buckets (e.g., *Entertainment*, *Career/Tech*, *Weather & Local*, *Finance*) |
| **2. Taste Calibration** | Learn preferences without essays | 3 rapid **"This or That"** cards per world | ~15s | Pacing, tone, depth, and implicit dealbreakers (e.g., *Slow-burn drama* vs. *High-tension thriller*) |
| **3. Skepticism Dial** | Control noise-to-signal ratio | Single slider (*Strict Critic ↔ Broad Explorer*) | ~5s | How aggressively `critic.py` rejects borderline items (1–2 picks vs. 5–7 options) |
| **4. Signal Linking** | Sharpen taste automatically *(Optional)* | 1-click connect or lightweight upload | ~15s | Real historical behavior (YouTube, Netflix CSV, X handles) — skippable so users never bounce |

### 4.2 Signal Ingestion & Real-World API Fallbacks
Rather than assuming every platform offers free, open OAuth, `alter-ego-engine` designs around real API constraints:

- **YouTube (Official OAuth):** Uses `youtube.readonly` scope (YouTube Data API v3) to pull subscriptions and liked videos to infer trusted creators and niche topics.
- **Netflix (No Public API):** Offers a 10-second `ViewingHistory.csv` upload (exported from Netflix Account Settings) or quick region + 3-title anchor picks.
- **X / Twitter (Restricted Tiers):** Lets users paste 3–5 handles they respect instead of requiring paid timeline/bookmark API access.

### 4.3 Auto-Segmentation Logic (How Alter Egos Are Built)
Once onboarding finishes, the **Segmenter** (`v1/onboarding.py`) clusters the user's raw answers and linked signals into independent Alter Egos:

1. **Domain Clustering:** Splits inputs into non-overlapping clusters (so movie taste never bleeds into career/news filtering).
2. **Rule Synthesis:** An LLM converts each cluster into explicit *Include*, *Exclude (Dealbreakers)*, and *Cross-Check* rules saved as structured Markdown inside `/profiles/`.
3. **Scout Assignment:** Maps each generated profile to the matching Scout module (e.g., `movie_scout.py`, `tech_scout.py`, `weather_scout.py`).
4. **Instant Day-1 Value:** Immediately runs one live pass and renders the user's first `daily_brief.md` before they close the onboarding tab.

#### Example Auto-Generated Persona Output (`profiles/auto_movies.json` → `.md`)
```json
{
  "alter_ego_id": "entertainment_critic",
  "region": "IN",
  "skepticism_level": "strict",
  "max_items": 2,
  "include_signals": ["high-tension thriller", "survival", "grounded sci-fi"],
  "dealbreakers": ["generic rom-coms", "forced slapstick", "IMDb < 6.5 unless Reddit defends"],
  "cross_check_sources": ["IMDb", "Letterboxd", "Reddit"],
  "assigned_scout": "movie_scout.py"
}
```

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
```
