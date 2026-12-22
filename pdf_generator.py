from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib import colors

filename = "question_paper.pdf"

doc = SimpleDocTemplate(
    filename,
    pagesize=A4,
    rightMargin=50,
    leftMargin=50,
    topMargin=50,
    bottomMargin=50
)

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    "CustomTitle",
    parent=styles["Title"],
    alignment=TA_CENTER,
    fontSize=18,
    textColor=colors.darkblue
)

story = []

story.append(Paragraph("QUESTION PAPER", title_style))
story.append(Spacer(1, 20))

story.append(Paragraph("Subject: Mathematics", styles["Normal"]))
story.append(Paragraph("Unit: Unit 1 - Matrices", styles["Normal"]))
story.append(Paragraph("Total Marks: 10", styles["Normal"]))
story.append(Spacer(1, 20))

questions = [
    ("Define a matrix.", 2, "Easy"),
    ("What is a square matrix?", 2, "Easy"),
    ("Explain scalar multiplication of matrices.", 4, "Medium"),
    ("Define an identity matrix.", 2, "Hard")
]

for i, (question, marks, difficulty) in enumerate(questions, 1):

    story.append(
        Paragraph(f"Q{i}. {question}", styles["Normal"])
    )

    story.append(
        Paragraph(f"Marks: {marks}", styles["Normal"])
    )

    story.append(Spacer(1, 12))

doc.build(story)

print("PDF generated successfully!")