from duckduckgo_search import DDGS


def run_movie_scout(region: str = "IN", max_results: int = 8) -> list[dict]:
    """Gathers raw signals on recent Netflix releases and cross-check sentiment."""
    region_label = "India" if region.upper() == "IN" else region
    queries = [
        f"new Netflix movies {region_label} 2026 2027 worth watching reddit",
        f"best new thriller movies Netflix {region_label} IMDb Letterboxd",
    ]

    raw_items = []
    seen_urls = set()

    with DDGS() as ddgs:
        for query in queries:
            try:
                results = ddgs.text(query, max_results=max_results)
                for r in results:
                    url = r.get("href", "")
                    if url and url not in seen_urls:
                        seen_urls.add(url)
                        raw_items.append({
                            "title": r.get("title", ""),
                            "url": url,
                            "snippet": r.get("body", ""),
                            "query": query,
                        })
            except Exception as e:
                print(f"[movie_scout] Search warning for '{query}': {e}")

    return raw_items