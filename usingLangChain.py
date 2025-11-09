from langchain_ollama import OllamaLLM
import requests

def simple_weather_search():
    """Simple example that combines search and LLM"""
    # Search for weather info
    search_query = "current weather Dhaka Bangladesh"
    try:
        response = requests.get(
            "https://api.duckduckgo.com/",
            params={"q": search_query, "format": "json", "no_html": "1"}
        )
        data = response.json()
        search_result = data.get("AbstractText", "No specific weather data found.")
    except:
        search_result = "Search unavailable."

    # Use LLM to format the response - using the new OllamaLLM class
    llm = OllamaLLM(model="qwen3:0.6b")
    
    prompt = f"""Based on this weather information: '{search_result}'

Please provide a clear answer about the current weather in Dhaka, Bangladesh. 
If the information is limited, you can mention typical weather patterns in Dhaka."""

    response = llm.invoke(prompt)
    return response

# Run the example
result = simple_weather_search()
print(result)