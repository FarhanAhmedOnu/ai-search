import requests
import json
import time
from duckduckgo_search import DDGS

# --- CONFIG ---
OLLAMA_MODEL = "qwen3:0.6b" 
OLLAMA_API_URL = "http://localhost:11434/api/generate"


def ollama_chat(prompt: str) -> str:
    """Send a prompt to the local Ollama model and return the output text."""
    response = requests.post(OLLAMA_API_URL, json={"model": OLLAMA_MODEL, "prompt": prompt}, stream=True)
    full_response = ""
    for line in response.iter_lines():
        if line:
            data = json.loads(line)
            if "response" in data:
                print(data["response"], end="", flush=True)
                full_response += data["response"]
    print()  # newline
    return full_response.strip()


def search_web(query: str, max_results=3) -> list:
    """Search the web using DuckDuckGo."""
    print(f"\n[ACTION] Searching the web for: '{query}' ...")
    results = []
    with DDGS() as ddgs:
        for r in ddgs.text(query, max_results=max_results):
            results.append(f"{r['title']}: {r['body']} ({r['href']})")
    print(f"[INFO] Retrieved {len(results)} results.\n")
    return results


def main():
    print("=== Ollama Smart Assistant ===\n")
    user_query = input("Enter your question: ").strip()

    print("\n[STEP 1] Checking if web search is needed...\n")
    check_prompt = f"""
    You are an AI assistant. The user asked: "{user_query}"
    Decide if the question requires a web search for up-to-date or factual info.
    Reply only with "yes" or "no" and nothing else.
    """
    need_search = ollama_chat(check_prompt).lower().strip()

    if "yes" in need_search:
        print("\n[STEP 2] Web search required ")
        search_results = search_web(user_query)
        joined_results = "\n".join(search_results)
        time.sleep(1)
        print("[STEP 3] Generating final answer using model + web info...\n")
        answer_prompt = f"""
        The user asked: "{user_query}"
        Here are the latest web search results:
        {joined_results}
        Please write a clear, factual, and well-structured answer using both your knowledge and the search info. Always use English.
        """
        final_answer = ollama_chat(answer_prompt)
    else:
        print("\n[STEP 2] No web search needed ")
        print("[STEP 3] Generating answer directly from the model...\n")
        final_answer = ollama_chat(user_query)

    print("\n=== FINAL ANSWER ===\n")
    print(final_answer)


if __name__ == "__main__":
    main()
