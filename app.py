from flask import Flask, request, jsonify
from flask_cors import CORS

from src.chains.tutor_chain import tutor_chain

app = Flask(__name__)
CORS(app, origins=["http://localhost:5173"])

@app.route("/api/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()

        response = tutor_chain.invoke({
            "topic": data.get("message", ""),
            "level": "Beginner"
        })

        return jsonify({"reply": response})

    except Exception:
        app.logger.exception("Chat request failed")
        return jsonify({"error": "Something went wrong"}), 500
    
    from src.chains.study_workflow import generate_study_material

@app.route("/api/study-material", methods=["POST"])
def study_material():
    try:
        data = request.get_json()
        topic = data.get("topic", "").strip()

        if not topic:
            return jsonify({"error": "Topic is required"}), 400

        result = generate_study_material(topic)

        return jsonify(result)

    except Exception:
        app.logger.exception("Study workflow failed")
        return jsonify({"error": "Unable to generate study material"}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)