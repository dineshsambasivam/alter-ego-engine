import json
from pathlib import Path
import streamlit as st

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from scouts.movie_scout import run_movie_scout
from critic import evaluate_signals

st.set_page_config(page_title="alter-ego-engine", page_icon="🧠", layout="centered")

PROFILES_DIR = Path(__file__).resolve().parent.parent / "profiles"
PROFILES_DIR.mkdir(exist_ok=True)

st.title("🧠 alter-ego-engine")
st.caption("Zero-typing setup • Build your Multi-Me squad in under 45 seconds")

# --- Step 1: Pick Worlds ---
st.subheader("1. Pick Your Worlds")
worlds = st.multiselect(
    "Which parts of your day do you want filtered?",
    options=["Movies & Shows", "AI & Product News", "Weather & Local", "Finance"],
    default=["Movies & Shows"],
)

# --- Step 2: Rapid 'This or That' Calibration ---
st.subheader("2. Quick Taste Calibration")
col1, col2 = st.columns(2)
with col1:
    movie_vibe = st.radio(
        "Movie pacing preference",
        ["High-tension thrillers & survival", "Slow-burn drama & character studies"],
        horizontal=False,
    )
with col2:
    movie_style = st.radio(
        "Tone preference",
        ["Grounded sci-fi & dark mysteries", "Light comedies & rom-coms"],
        horizontal=False,
    )

region = st.selectbox("Primary Region", ["IN", "US", "UK", "SG"], index=0)

# --- Step 3: Skepticism Dial ---
st.subheader("3. Skepticism Dial")
skepticism = st.select_slider(
    "How aggressively should your Critic reject borderline items?",
    options=["Broad Explorer (5 picks)", "Balanced (3 picks)", "Strict Critic (Top 2 only)"],
    value="Strict Critic (Top 2 only)",
)

# --- Step 4: Optional Signal Linking ---
with st.expander("4. Connect Signals (Optional — Skippable)"):
    st.caption("No public APIs? No problem. Use lightweight fallbacks:")
    st.file_uploader("Netflix ViewingHistory.csv (Optional)", type=["csv"])
    st.text_input("Paste 3–5 trusted X/Twitter handles (Optional)", placeholder="@handle1, @handle2")

st.divider()

if st.button("✨ Generate Alter Ego & Run Day-1 Brief", type="primary", use_container_width=True):
    if "Movies & Shows" not in worlds:
        st.warning("v1 prototype currently runs the live Scout for **Movies & Shows**. Select it above to test!")
        st.stop()

    max_items = 2 if "Strict" in skepticism else (3 if "Balanced" in skepticism else 5)
    dealbreakers = (
        ["generic rom-coms", "forced slapstick", "IMDb < 6.5 unless Reddit defends"]
        if "thrillers" in movie_vibe.lower()
        else ["mindless action", "predictable jump scares"]
    )

    profile = {
        "alter_ego_id": "entertainment_critic",
        "worlds_selected": worlds,
        "region": region,
        "skepticism_level": skepticism,
        "max_items": max_items,
        "include_signals": [movie_vibe, movie_style],
        "dealbreakers": dealbreakers,
        "cross_check_sources": ["IMDb", "Letterboxd", "Reddit"],
        "assigned_scout": "movie_scout.py",
    }

    profile_path = PROFILES_DIR / "auto_movies.json"
    profile_path.write_text(json.dumps(profile, indent=2), encoding="utf-8")

    st.success(f"Auto-generated profile saved to `{profile_path.relative_to(PROFILES_DIR.parent)}`")
    with st.expander("Inspect Auto-Generated Persona JSON"):
        st.json(profile)

    with st.spinner("Running movie_scout.py (checking Netflix + IMDb + Letterboxd + Reddit)..."):
        raw_items = run_movie_scout(region=region)

    with st.spinner("Critic is rejecting ~90% of noise via Gemini API..."):
        brief = evaluate_signals(profile, raw_items)

    st.subheader("📋 Your Day-1 Brief")
    st.markdown(brief)