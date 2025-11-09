from duckduckgo_search import DDGS
from config import SEARCH_MAX_RESULTS

def search_web(query: str, max_results=SEARCH_MAX_RESULTS) -> list:
    """Search the web using DuckDuckGo."""
    print(f"\n[ACTION] Searching the web for: '{query}' ...")
    results = []
    with DDGS() as ddgs:
        for r in ddgs.text(query, max_results=max_results):
            results.append(f"{r['title']}: {r['body']} ({r['href']})")
    print(f"[INFO] Retrieved {len(results)} results.\n")
    return results