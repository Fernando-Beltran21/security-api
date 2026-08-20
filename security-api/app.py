from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

API_KEY = "sk-course-demo-12345"


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


def is_authorized(req):
    key = req.headers.get("x-api-key")
    return key == API_KEY


@app.route("/api/data", methods=["GET"])
def get_data():
    if not is_authorized(request):
        return jsonify({"error": "Unauthorized"}), 401

    return jsonify({
        "message": "Protected data",
        "course": "Security Exercise",
        "status": "success"
    }), 200


@app.route("/api/data", methods=["POST"])
def post_data():
    if not is_authorized(request):
        return jsonify({"error": "Unauthorized"}), 401

    return jsonify({"message": "POST received"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
