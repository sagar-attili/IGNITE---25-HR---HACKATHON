import os
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

# Connect to Gemini
client = genai.Client(api_key=API_KEY)


def generate_questions(topic):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"Generate 5 multiple-choice questions about {topic}. "
                 "Give 4 options and the correct answer."
    )

    return response.text


if __name__ == "__main__":
    questions = generate_questions("Python")
    print(questions)