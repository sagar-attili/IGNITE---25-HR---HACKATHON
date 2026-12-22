import sqlite3

# Connect to database
connection = sqlite3.connect("questions.db")
cursor = connection.cursor()

print("===== QUESTION FILTER SYSTEM =====")

# Get filtering details
subject = input("Enter subject: ")
unit = input("Enter unit: ")
difficulty = input("Enter difficulty (Easy/Medium/Hard): ")

min_marks = int(input("Minimum marks: "))
max_marks = int(input("Maximum marks: "))

# Filter questions
cursor.execute("""
SELECT id, question, marks, difficulty, answer
FROM questions
WHERE subject = ?
AND unit = ?
AND difficulty = ?
AND marks BETWEEN ? AND ?
""", (subject, unit, difficulty, min_marks, max_marks))

results = cursor.fetchall()

# Display results
if results:
    print("\n===== FILTERED QUESTIONS =====")

    for q in results:
        print("\nQuestion ID:", q[0])
        print("Question:", q[1])
        print("Marks:", q[2])
        print("Difficulty:", q[3])
        print("Answer:", q[4])
        print("-----------------------------")

    print("\nTotal questions found:", len(results))

else:
    print("\nNo matching questions found.")

connection.close()