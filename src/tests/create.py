from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

doc = SimpleDocTemplate("data/docs/sample.pdf")

styles = getSampleStyleSheet()

content = [
    Paragraph("Company Benefits Guide", styles["Title"]),
    Paragraph(
        "Health Insurance: All full-time employees are covered under the company health insurance plan.",
        styles["BodyText"]
    ),
    Paragraph(
        "Work From Home: Employees may work remotely up to 3 days per week.",
        styles["BodyText"]
    ),
    Paragraph(
        "Performance Bonus: Employees are eligible for annual performance bonuses based on review ratings.",
        styles["BodyText"]
    )
]

doc.build(content)

print("PDF Created")