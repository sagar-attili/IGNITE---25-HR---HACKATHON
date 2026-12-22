from flask import Flask, request, jsonify
from flask_cors import CORS
from ai_generator import generate_questions

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return jsonify({
        "message": "IGNITE AI Question Generator API is running!"
    })


@app.route("/generate-ai-questions", methods=["POST"])
def generate_ai_questions():
    try:
        data = request.get_json()

        if not data:
            return jsonify({"error": "JSON data required"}), 400

        subject = data.get("subject")
        topic = data.get("topic")
        difficulty = data.get("difficulty", "Medium")
        count = data.get("count", 5)

        if not subject or not topic:
            return jsonify({
                "error": "Subject and topic are required"
            }), 400

        count = int(count)

        if not 1 <= count <= 20:
            return jsonify({
                "error": "Count must be between 1 and 20"
            }), 400

        questions = generate_questions(
            subject=subject,
            topic=topic,
            difficulty=difficulty,
            count=count
        )

        if not questions:
            return jsonify({
                "error": "AI question generation failed"
            }), 500

        return jsonify({
            "success": True,
            "questions": questions
        }), 200

    except ValueError as e:
        return jsonify({"error": str(e)}), 400

    except Exception as e:
        app.logger.exception("Question generation failed")
        return jsonify({
            "error": "Internal server error"
        }), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)