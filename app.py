from flask import Flask, render_template, request, jsonify
from decision_engine import needs_web_search, generate_answer_with_search, generate_answer_directly

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    user_query = data.get("query", "").strip()
    if not user_query:
        return jsonify({"error": "Please enter a question."}), 400

    response_steps = []
    response_steps.append("[STEP 1] Checking if web search is needed...")

    if needs_web_search(user_query):
        response_steps.append("[STEP 2] Web search required")
        final_answer = generate_answer_with_search(user_query)
    else:
        response_steps.append("[STEP 2] No web search needed")
        response_steps.append("[STEP 3] Generating answer directly from the model...")
        final_answer = generate_answer_directly(user_query)

    return jsonify({
        "steps": response_steps,
        "answer": final_answer
    })

if __name__ == "__main__":
    app.run(debug=True)
