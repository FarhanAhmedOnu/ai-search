from decision_engine import needs_web_search, generate_answer_with_search, generate_answer_directly

def main():
    print("=== Ollama Smart Assistant ===\n")
    user_query = input("Enter your question: ").strip()

    print("\n[STEP 1] Checking if web search is needed...\n")
    
    if needs_web_search(user_query):
        print("\n[STEP 2] Web search required ")
        final_answer = generate_answer_with_search(user_query)
    else:
        print("\n[STEP 2] No web search needed ")
        print("[STEP 3] Generating answer directly from the model...\n")
        final_answer = generate_answer_directly(user_query)

    print("\n=== FINAL ANSWER ===\n")
    print(final_answer)

if __name__ == "__main__":
    main()