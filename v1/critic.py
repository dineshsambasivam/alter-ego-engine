import json
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()


def evaluate_signals(profile: dict, raw_items: list[dict]) -> str:
    """Filters raw scout results through a specific Alter Ego profile using Gemini."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return (
            "⚠️ **GEMINI_API_KEY not found.** Add it to your `.env` file to run the Critic. "
            f"(Raw scout gathered {len(raw_items)} items.)"
        )

    client = genai.Client(api_key=api_key)

    max_items = profile.get("max_items", 2)
    profile_json = json.dumps(profile, indent=2)
    signals_json = json.dumps(raw_items[:15], indent=2)

    prompt = (
        "You are an autonomous personal proxy acting as the following Alter Ego.\n"
        "Your job is to REJECT ~90% of the raw search results and return ONLY high-signal picks.\n\n"
        f"### Alter Ego Profile\n```json\n{profile_json}\n```\n\n"
        f"### Raw Scout Signals ({len(raw_items)} items)\n```json\n{signals_json}\n```\n\n"
        "### Strict Rules\n"
        f"1. Return AT MOST {max_items} recommendations.\n"
        "2. Strictly enforce every item in `dealbreakers`.\n"
        "3. For each pick that passes the filter, format it cleanly in Markdown with:\n"
        "   - **Title / Pick** (with source link if available)\n"
        "   - **Why it passed your filter** (1 sentence mapped directly to `include_signals`)\n"
        "   - **The Main Flaw / Who hates it** (1 honest sentence—no hype)\n"
        "   - **Watch/Read Verdict:** `Watch/Read now` or `Skip unless...`\n"
        "4. End with a 1-line summary of **how many items you rejected** and why.\n"
    )

    interaction = client.interactions.create(
        model="gemini-helium",
        input=prompt,
    )
    return interaction.output_text