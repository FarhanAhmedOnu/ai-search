import time
from ollama_client import ollama_chat
from search_engine import search_web

def needs_web_search(user_query: str) -> bool:
    """Determine if the user query requires a web search."""
    check_prompt = f"""
    You are an AI assistant. The user asked: "{user_query}"
    Decide if the question requires a web search for up-to-date or factual info. 
    If it is common knowledge then answer 'no'.
    Reply only with "yes" or "no" and nothing else.
    Answer "yes" if a web search is needed, otherwise answer "no".
    -If the user user is asking for current events, recent news, or specific data, answer "yes".
    -if the user is asking for genral knowledge that you know, answer "no".
    """
    
    try:
        response = ollama_chat(check_prompt).strip().lower()
    except Exception as e:
        print(f"[ERROR] ollama_chat failed: {e}")
        return False  # Fallback to safe default

    if response == "yes":
        return True
    elif response == "no":
        return False
    else:
        # Handle unexpected output gracefully
        print(f"[WARN] Unexpected model response: {response!r}. Defaulting to no web search.")
        return False


def generate_search_keywords(user_query: str) -> str:
    """Generate optimal search keywords based on the user query."""
    keyword_prompt = f"""
    The user asked: "{user_query}"
    
    Analyze this query and generate the most effective search keywords to find relevant, up-to-date information.
    Consider:
    - Main topics and entities
    - Specific terms that would yield precise results
    - Current events or trending aspects if relevant
    
    Provide only 1-3 concise search queries that would work well in a search engine.
    Format your response as a simple list, one query per line, without any numbering or bullet points.
    """
    
    print("\n[STEP 2a] Generating optimal search keywords...\n")
    keywords_response = ollama_chat(keyword_prompt).strip()
    
    # Extract the first line or use the entire response as fallback
    lines = [line.strip() for line in keywords_response.split('\n') if line.strip()]
    if lines:
        primary_keywords = lines[0]
        print(f"[INFO] Using search keywords: '{primary_keywords}'")
        return primary_keywords
    else:
        print(f"[INFO] Using original query as search keywords: '{user_query}'")
        return user_query

def generate_answer_with_search(user_query: str) -> str:
    """Generate answer using web search results with optimized keywords."""
    # Generate better search keywords
    search_keywords = generate_search_keywords(user_query)
    
    # Perform search with optimized keywords
    search_results = search_web(search_keywords)
    joined_results = "\n".join(search_results)
    time.sleep(1)
    
    answer_prompt = f"""
    The user asked: "{user_query}"
    
    Here are the web search results for relevant information:
    {joined_results}
    
    Please provide a comprehensive, accurate, and well-structured answer using both your knowledge and the search results.
    Focus on being factual and up-to-date. Always respond in English.
    """
    
    print("\n[STEP 3] Generating final answer using model + web info...\n")
    return ollama_chat(answer_prompt)

def generate_answer_directly(user_query: str) -> str:
    """Generate answer directly without web search."""
    return ollama_chat(user_query)