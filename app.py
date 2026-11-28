
from flask import Flask, render_template, request, jsonify
from ai_chatbot import get_chatbot_response

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    user_message = data.get("message", "").strip()
    conversation_history = data.get("history", [])

    if not user_message:
        return jsonify({"error": "Please enter a message."}), 400

    if not isinstance(conversation_history, list):
        return jsonify({"error": "Invalid conversation history."}), 400

    answer = get_chatbot_response(
        user_message,
        conversation_history
    )

    return jsonify({"reply": answer})


if __name__ == "__main__":
    app.run(debug=True)
