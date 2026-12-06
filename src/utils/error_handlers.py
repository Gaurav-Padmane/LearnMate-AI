
from flask import jsonify
from werkzeug.exceptions import HTTPException


def register_error_handlers(app):

    # Handle HTTP errors: 404, 405, etc.
    @app.errorhandler(HTTPException)
    def handle_http_error(error):

        return jsonify({
            "success": False,
            "error": error.description,
            "status_code": error.code
        }), error.code

    # Handle unexpected server errors
    @app.errorhandler(Exception)
    def handle_unexpected_error(error):

        app.logger.exception("Unexpected server error")

        return jsonify({
            "success": False,
            "error": "Internal server error",
            "status_code": 500
        }), 500
