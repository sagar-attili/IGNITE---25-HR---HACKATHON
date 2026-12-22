import os
import json
import sqlite3
from dotenv import load_dotenv
from google import genai

# Project folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load API key
load_dotenv(os.path.join(BASE_DIR, ".env"))

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found in .env file")

# Connect to Gemini
client = genai.Client(api_key=API_KEY)

MODEL = "gemini-3.5-flash-lite"


def generate_questions(subject, unit, topic, marks, difficulty):

    prompt = f"""
    Generate 5 multiple-choice questions.

    Subject: {subject}
    Unit: {unit}
    Topic: {topic}
    Marks: {marks}
    Difficulty: {difficulty}

    Return ONLY valid JSON in this format:

    [
      {{
        "question": "Question text",
        "options": [
          "Option A",
          "Option B",
          "Option C",
          "Option D"
        ],
        "correct_answer": "Option A"
      }}
    ]
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config={"response_mime_type": "application/json"}
    )

    questions = json.loads(response.text)

    return questions


def save_questions(questions, subject, unit, topic, marks, difficulty):

    db_path = os.path.join(BASE_DIR, "questions.db")

    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()

    saved = 0

    try:
        for q in questions:

            options = q["options"]

            if len(options) != 4:
                continue

            question_text = q["question"]

            for i, option in enumerate(options):
                question_text += f"\n{chr(65+i)}) {option}"

            answer = q["correct_answer"]

            if answer not in options:
                continue

            cursor.execute("""
                INSERT INTO questions
                (subject, unit, topic, question, marks, difficulty, answer)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                subject,
                unit,
                topic,
                question_text,
                marks,
                difficulty,
                answer
            ))

            saved += 1

        connection.commit()

    finally:
        connection.close()

    return saved


if __name__ == "__main__":

    print("=== AI QUESTION GENERATOR ===")

    subject = input("Enter subject: ")
    unit = input("Enter unit: ")
    topic = input("Enter topic: ")
    marks = int(input("Enter marks: "))
    difficulty = input("Enter difficulty (Easy/Medium/Hard): ")

    print("\nGenerating questions using Gemini...")

    questions = generate_questions(
        subject, unit, topic, marks, difficulty
    )

    saved = save_questions(
        questions, subject, unit, topic, marks, difficulty
    )

    print(f"\nSuccessfully saved {saved} questions!")