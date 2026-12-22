import sqlite3

connection = sqlite3.connect("questions.db")
cursor = connection.cursor()

questions = [
    # Unit 1
    ("Mathematics", "Unit 1", "Matrices",
     "What is a diagonal matrix?", 2, "Easy",
     "A square matrix whose non-diagonal elements are zero."),

    ("Mathematics", "Unit 1", "Matrices",
     "Define the transpose of a matrix.", 2, "Easy",
     "The transpose is obtained by interchanging rows and columns."),

    ("Mathematics", "Unit 1", "Matrices",
     "Explain the properties of matrix addition.", 5, "Medium",
     "Matrix addition is commutative and associative."),

    ("Mathematics", "Unit 1", "Matrices",
     "Explain the inverse of a matrix with an example.", 10, "Hard",
     "The inverse of a square matrix A is a matrix A inverse such that AA inverse equals the identity matrix, when the inverse exists."),

    # Unit 2
    ("Mathematics", "Unit 2", "Determinants",
     "Define a determinant.", 2, "Easy",
     "A determinant is a scalar value associated with a square matrix."),

    ("Mathematics", "Unit 2", "Determinants",
     "What is a minor of an element?", 2, "Easy",
     "A minor is the determinant obtained by deleting the row and column containing that element."),

    ("Mathematics", "Unit 2", "Determinants",
     "Explain the properties of determinants.", 5, "Medium",
     "Properties include row interchange changing the sign and equal rows giving a zero determinant."),

    ("Mathematics", "Unit 2", "Determinants",
     "Explain how to evaluate a determinant of order three.", 10, "Hard",
     "A determinant of order three can be evaluated by expansion along any row or column.")
]

for q in questions:
    cursor.execute("""
        INSERT INTO questions
        (subject, unit, topic, question, marks, difficulty, answer)
        SELECT ?, ?, ?, ?, ?, ?, ?
        WHERE NOT EXISTS (
            SELECT 1 FROM questions
            WHERE subject = ? AND unit = ? AND question = ?
        )
    """, (*q, q[0], q[1], q[3]))

connection.commit()
connection.close()

print("Additional questions added successfully!")