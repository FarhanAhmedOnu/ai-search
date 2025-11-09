import time
from ollama_client import ollama_chat
from search_engine import search_web

def needs_web_search(user_query: str) -> bool:
    """Determine if the user query requires web search."""
    check_prompt = f"""
    You are an AI assistant. The user asked: "{user_query}"
    Decide if the question requires a web search for up-to-date or factual info.
    Reply only with "yes" or "no" and nothing else.
    """
    need_search = ollama_chat(check_prompt).lower().strip()
    return "yes" in need_search

def generate_answer_with_search(user_query: str) -> str:
    """Generate answer using web search results."""
    search_results = search_web(user_query)
    joined_results = "\n".join(search_results)
    time.sleep(1)
    
    answer_prompt = f"""
    The user asked: "{user_query}"
    Here are the latest web search results:
    {joined_results}
    Please write a clear, factual, and well-structured answer using both your knowledge and the search info. Always use English.
    """
    return ollama_chat(answer_prompt)

def generate_answer_directly(user_query: str) -> str:
    """Generate answer directly without web search."""
    return ollama_chat(user_query)