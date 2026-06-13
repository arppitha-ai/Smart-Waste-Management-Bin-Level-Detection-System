from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
import pandas as pd
import os

os.makedirs("reports", exist_ok=True)

pdf_file = "reports/Waste_Bin_Report.pdf"

doc = SimpleDocTemplate(pdf_file)

styles = getSampleStyleSheet()

content = []

title = Paragraph(
    "Smart Waste Management & Bin Level Detection System Report",
    styles["Title"]
)

content.append(title)
content.append(Spacer(1, 20))

content.append(
    Paragraph(
        "Generated from Smart Waste Monitoring Simulator",
        styles["Normal"]
    )
)

content.append(Spacer(1, 20))

df = pd.read_csv(
    "data/bin_log.csv",
    header=None,
    names=[
        "Timestamp",
        "Distance",
        "FillPercentage",
        "Status",
        "Alert"
    ]
)

for index, row in df.tail(10).iterrows():

    line = (
        f"Time: {row['Timestamp']}<br/>"
        f"Distance: {row['Distance']} cm<br/>"
        f"Fill Percentage: {row['FillPercentage']} %<br/>"
        f"Status: {row['Status']}<br/>"
        f"Alert: {row['Alert']}<br/><br/>"
    )

    content.append(
        Paragraph(line, styles["BodyText"])
    )

doc.build(content)

print("\nPDF Report Generated Successfully")
print("Location: reports/Waste_Bin_Report.pdf")