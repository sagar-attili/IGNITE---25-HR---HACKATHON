import sqlite3
import random

connection = sqlite3.connect("questions.db")
cursor = connection.cursor()

subject = input("Enter subject: ")
unit = input("Enter unit: ")
total_marks = int(input("Enter total marks: "))

cursor.execute("""
SELECT id, question, marks, difficulty, answer
FROM questions
WHERE subject = ? AND unit = ?
""", (subject, unit))

questions = cursor.fetchall()

random.shuffle(questions)

selected_questions = []
current_marks = 0

for q in questions:
    question_id, question, marks, difficulty, answer = q

    if current_marks + marks <= total_marks:
        selected_questions.append(q)
        current_marks += marks

    if current_marks == total_marks:
        break

print("\n========== QUESTION PAPER ==========")

for i, q in enumerate(selected_questions, 1):
    print(f"\nQ{i}. {q[1]}")
    print(f"Marks: {q[2]}")

print("\nTotal Marks:", current_marks)

if current_marks != total_marks:
    print("Warning: Required marks could not be reached.")

connection.close()