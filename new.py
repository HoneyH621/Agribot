
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from model.agribot import generate_response

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():
    try:
        data = request.get_json(silent=True) or {}

        user_message = data.get("message", "").strip()
        preferred_language = data.get("language", "auto")

        if not user_message:
            return jsonify({"error": "Please enter a question."}), 400

        allowed_languages = [
            "auto", "English", "Kannada", "Hindi", "Sanskrit"
        ]

        if preferred_language not in allowed_languages:
            return jsonify({"error": "Invalid language."}), 400

        bot_response = generate_response(
            user_message,
            preferred_language
        )

        return jsonify({"response": bot_response})

    except Exception as error:
        print("Flask Error:", error)
        return jsonify({
            "error": "Unable to generate a response. Please try again."
        }), 500


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True, port=8080)
