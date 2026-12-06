from flask import Flask, request, jsonify
from flask_cors import CORS
from pydantic import ValidationError

from src.parsers.api_schema import StudyRequest
from src.parsers.response_schema import StudyResponse
from src.chains.study_workflow import generate_study_material

app = Flask(__name__)

CORS(app, origins=["http://localhost:5173"])


# GET: Check API status
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to LearnMate AI API",
        "status": "running"
    }), 200


# POST: Generate study material
@app.route("/api/study-material", methods=["POST"])
def study_material():

    try:
        # Step 1: Get JSON request
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "success": False,
                "error": "Request must contain valid JSON"
            }), 400

        # Step 2: Validate using Pydantic
        try:
            study_request = StudyRequest.model_validate(data)

        except ValidationError as e:
            return jsonify({
                "success": False,
                "errors": e.errors()
            }), 400

        # Step 3: Clean topic
        topic = study_request.topic.strip()

        if not topic:
            return jsonify({
                "success": False,
                "error": "Topic cannot contain only whitespace"
            }), 400

        # Step 4: Execute LangChain workflow
        result = generate_study_material(topic)

        # Step 5: Validate AI-generated response
        try:
            validated_response = StudyResponse.model_validate(result)

        except ValidationError:
            app.logger.exception("Invalid study workflow response")

            return jsonify({
                "success": False,
                "error": "AI generated an invalid response"
            }), 500

        # Step 6: Return validated response
        return jsonify({
            "success": True,
            "data": validated_response.model_dump()
        }), 200

    except Exception:
        app.logger.exception("Study workflow failed")

        return jsonify({
            "success": False,
            "error": "Unable to generate study material"
        }), 500


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
