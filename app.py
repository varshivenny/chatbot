from flask import Flask, render_template, request, jsonify
import wikipedia
from bs4 import BeautifulSoup
import requests

app = Flask(__name__)

# Rule-based responses
responses = {
    "hi": "Hello! How can I assist you today?",
    "hello": "Hi there!",
    "how are you": "I'm doing great!",
    "bye": "Goodbye! Have a nice day!"
}

# Smart Wikipedia answer function
def smart_answer(query):
    try:
        url = f"https://en.wikipedia.org/wiki/{query.replace(' ', '_')}"
        html = requests.get(url).text
        soup = BeautifulSoup(html, "html.parser")
        paragraphs = soup.find_all("p")
        for p in paragraphs:
            text = p.get_text().strip()
            if len(text) > 50:
                return text
        return None
    except Exception:
        return None

@app.route("/")
def home():
    return render_template("chat.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    user_msg = request.json["message"].lower()

    # Rule-based direct replies
    if user_msg in responses:
        return jsonify({"reply": responses[user_msg]})

    # Wikipedia smart answers
    answer = smart_answer(user_msg)
    if answer:
        return jsonify({"reply": answer})

    # Default fallback
    return jsonify({"reply": "Sorry, I didn't understand that."})

app.run(debug=True)
