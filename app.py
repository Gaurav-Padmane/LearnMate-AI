from flask import Flask, request, jsonify
from flask_cors import CORS

from src.llm.nvidia_llm import llm

app = Flask(__name__)
CORS(app, origins=["http://localhost:5173"])

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json()
    message = data.get("message", "")

    response = llm.invoke(message)

    return jsonify({
        "reply": response.content
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)