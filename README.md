# Ollama Smart Assistant

## Project Overview
Ollama Smart Assistant is an intelligent question-answering system that dynamically decides whether a query requires real-time web search or can be answered directly from a local LLM. It combines Ollama models with web search capabilities to provide accurate and up-to-date responses.

## Key Features
- Intelligent decision engine that determines if web search is needed
- Web integration using DuckDuckGo for current information
- Local LLM power through Ollama models
- Modern, responsive web interface
- Step-by-step transparency showing the reasoning process
- Keyword optimization for better search results

## Architecture

### Core Components:
1. **Frontend**: User interface for query input and result display
2. **Backend (Flask)**: Handles requests and coordinates between components
3. **Decision Engine**: Determines if web search is needed
4. **Search Engine**: Performs web searches using DuckDuckGo
5. **Ollama Client**: Communicates with local Ollama instance
6. **Configuration**: Centralized settings management


## Quick Start

### Prerequisites
- Python 3.8+
- Ollama installed locally
- Ollama model downloaded (default: qwen3:0.6b)

### Installation
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Ensure Ollama is running:
   ```bash
   ollama serve
   # In another terminal
   ollama pull qwen3:0.6b
   ```

3. Run the Flask application:
   ```bash
   python app.py
   ```

4. Access the application at `http://localhost:5000`

## Configuration
Edit `config.py` to customize:
- `OLLAMA_MODEL`: Change the Ollama model
- `OLLAMA_API_URL`: Ollama API endpoint
- `SEARCH_MAX_RESULTS`: Number of search results to fetch

## How It Works

### Decision Process:
1. **Query Analysis**: Analyzes the user's question
2. **Search Need Assessment**: Uses the LLM to determine if web search is required
   - **Yes**: For current events, recent data, or specific facts
   - **No**: For general knowledge questions
3. **Answer Generation**:
   - **With Search**: Fetches web results, optimizes keywords, generates comprehensive answer
   - **Direct Answer**: Uses only the model's knowledge

### Example Queries:
- **Requires Web Search**: "What's the latest news about AI developments?"
- **Direct Answer**: "Explain the theory of relativity"

## Usage Examples

### Web Interface:
1. Visit `http://localhost:5000`
2. Enter your question in the text area
3. Click "Ask"
4. View the step-by-step process and final answer

### Command Line:
```bash
python llmWithSearch.py
# Enter your question when prompted
```

## Advanced Features

### Keyword Optimization
The system doesn't just search with the original query. It analyzes the question and generates optimal search keywords for more relevant results.

### Error Handling
- Graceful fallbacks when Ollama is unavailable
- Input validation and sanitization
- Clear error messages for users

## Technical Details

### Dependencies:
- Flask: Web framework
- Requests: HTTP client
- DuckDuckGo-Search: Web search functionality
- LangChain (optional): Advanced LLM integrations

### Models Supported:
- Any Ollama-compatible model
- Default: qwen3:0.6b (lightweight and efficient)
- Can be configured for larger models like Llama 2, Mistral, etc.

## Limitations & Notes
- Requires active internet connection for web searches
- Search quality depends on DuckDuckGo results
- Response time varies based on model size and query complexity
- Ensure Ollama is properly installed and configured

## Future Enhancements
- Support for multiple search engines
- Caching mechanism for frequent queries
- User authentication and query history
- Mobile app version
- Additional LLM providers (OpenAI, Anthropic, etc.)
