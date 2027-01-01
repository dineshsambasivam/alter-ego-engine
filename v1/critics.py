import os
import json
from google import genai
from dotenv import load_dotenv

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

    prompt = f"""
You are an autonomous personal proxy acting as the following Alter Ego.
Your job is to REJECT ~90% of the raw search results and return ONLY high-signal picks.

### Alter Ego Profile
```json
{json.dumps(profile, indent=2)}