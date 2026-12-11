
from flask import Flask, render_template, request, jsonify
from chatbot import FAQChatbot

app = Flask(__name__)
bot = FAQChatbot("data/faqs.json")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    payload = request.get_json(silent=True) or {}
    message = (payload.get("message") or "").strip()
    if not message:
        return jsonify({"answer": "Please type a question so I can help."}), 400
    result = bot.get_answer(message)
    return jsonify(result)

@app.route("/api/health")
def health():
    return jsonify({"status": "ok", "message": "FAQ chatbot is running."})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
