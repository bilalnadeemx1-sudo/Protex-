from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer

out = "output/fyp1_eight_week_timeline.pdf"
doc = SimpleDocTemplate(
    out, pagesize=landscape(A4),
    rightMargin=12*mm, leftMargin=12*mm, topMargin=12*mm, bottomMargin=12*mm
)
styles = getSampleStyleSheet()
title = ParagraphStyle("Title", parent=styles["Title"], fontName="Helvetica-Bold",
                       fontSize=17, leading=21, alignment=TA_CENTER,
                       textColor=colors.HexColor("#17365D"), spaceAfter=8)
cell = ParagraphStyle("Cell", parent=styles["BodyText"], fontName="Helvetica",
                      fontSize=8.3, leading=10.2, spaceAfter=0)
head = ParagraphStyle("Head", parent=cell, fontName="Helvetica-Bold",
                      textColor=colors.white, alignment=TA_CENTER)

rows = [
    ["Week", "Hardware and firmware", "Backend and mobile app", "Documentation/output"],
    ["Week 1", "Finalize sensors and ESP32 architecture", "Finalize app features and database entities", "Requirements and work distribution"],
    ["Week 2", "ESP32 setup; MAX30102 and temperature sensor test", "Create Firebase/backend project and login structure", "Chapter 1 and system overview"],
    ["Week 3", "MPU6050 and BME280 integration", "Create Worker and Jacket collections", "Chapter 2 and architecture diagrams"],
    ["Week 4", "MQ-2 integration and basic safety thresholds", "Send sample ESP32 data to backend", "Chapter 3 and initial backend proof"],
    ["Week 5", "Local buzzer, LED, vibration and SOS integration", "Build dashboard and worker-details screens", "Chapter 4 and first app screenshots"],
    ["Week 6", "GPS and battery monitoring integration", "Build emergency-alert and map screens", "Chapter 5 draft and API/database testing"],
    ["Week 7", "Combine sensor readings and test basic fall logic", "Connect live backend data with app", "Integrated prototype and test cases"],
    ["Week 8", "Demonstrate complete basic jacket prototype", "Demonstrate app, alert and stored data", "Mid-evaluation report and presentation"],
]
data = [[Paragraph(str(v), head if i == 0 else cell) for v in row] for i, row in enumerate(rows)]
table = Table(data, colWidths=[24*mm, 78*mm, 78*mm, 78*mm], repeatRows=1)
table.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#17365D")),
    ("TEXTCOLOR", (0,0), (-1,0), colors.white),
    ("GRID", (0,0), (-1,-1), 0.5, colors.HexColor("#B7C9D6")),
    ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
    ("LEFTPADDING", (0,0), (-1,-1), 6),
    ("RIGHTPADDING", (0,0), (-1,-1), 6),
    ("TOPPADDING", (0,0), (-1,-1), 7),
    ("BOTTOMPADDING", (0,0), (-1,-1), 7),
    ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#EEF4F8")]),
]))
doc.build([Paragraph("FYP 1 Eight Week Project Timeline", title), table])
