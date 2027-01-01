from duckduckgo_search import DDGS


ALLOWED_DOMAINS = ("reddit.com", "imdb.com", "letterboxd.com", "rottentomatoes.com", "netflix.com")


def run_movie_scout(region: str = "IN", max_results: int = 8) -> list[dict]:
    """Gathers high-signal movie recommendations restricted to trusted review domains."""
    region_label = "India" if region.upper() == "IN" else region
    queries = [
        f"site:reddit.com/r/NetflixBestOf OR site:reddit.com/r/movies thriller mystery {region_label} 2026",
        f"site:imdb.com OR site:letterboxd.com best Netflix thriller survival {region_label}",
    ]

    raw_items = []
    seen_urls = set()

    with DDGS() as ddgs:
        for query in queries:
            try:
                results = ddgs.text(query, max_results=max_results)
                for r in results:
                    url = r.get("href", "")
                    if not url or url in seen_urls:
                        continue
                    # Reject spam/non-movie domains immediately before the Critic sees them
                    if not any(domain in url.lower() for domain in ALLOWED_DOMAINS):
                        continue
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