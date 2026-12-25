from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

OUT = "output/Protex_FYP1_Task_Distribution_and_Timeline.docx"

def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)

def set_cell_margins(cell, top=100, start=100, bottom=100, end=100):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcMar = tcPr.first_child_found_in("w:tcMar")
    if tcMar is None:
        tcMar = OxmlElement("w:tcMar")
        tcPr.append(tcMar)
    for m, v in [("top", top), ("start", start), ("bottom", bottom), ("end", end)]:
        node = tcMar.find(qn("w:" + m))
        if node is None:
            node = OxmlElement("w:" + m)
            tcMar.append(node)
        node.set(qn("w:w"), str(v))
        node.set(qn("w:type"), "dxa")

def set_repeat_table_header(row):
    trPr = row._tr.get_or_add_trPr()
    tblHeader = OxmlElement("w:tblHeader")
    tblHeader.set(qn("w:val"), "true")
    trPr.append(tblHeader)

def set_cell_text(cell, text, bold=False, color=None, size=9):
    cell.text = ""
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(text)
    r.bold = bold
    r.font.size = Pt(size)
    r.font.name = "Aptos"
    if color:
        r.font.color.rgb = RGBColor(*color)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    set_cell_margins(cell)

def add_table(doc, headers, rows, widths=None):
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    hdr = table.rows[0]
    set_repeat_table_header(hdr)
    for i, h in enumerate(headers):
        set_cell_text(hdr.cells[i], h, bold=True, color=(255,255,255), size=8.5)
        shade(hdr.cells[i], "1F4E78")
    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            set_cell_text(cells[i], str(value), size=8.2)
            if len(table.rows) % 2 == 0:
                shade(cells[i], "EEF4F8")
    if widths:
        for row in table.rows:
            for i, width in enumerate(widths):
                row.cells[i].width = Inches(width)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return table

doc = Document()
sec = doc.sections[0]
sec.top_margin = Inches(0.65)
sec.bottom_margin = Inches(0.65)
sec.left_margin = Inches(0.7)
sec.right_margin = Inches(0.7)

styles = doc.styles
styles["Normal"].font.name = "Aptos"
styles["Normal"].font.size = Pt(10.5)
styles["Normal"].paragraph_format.space_after = Pt(5)
for name, size, color in [("Title", 25, "17365D"), ("Heading 1", 16, "17365D"), ("Heading 2", 12, "1F4E78")]:
    st = styles[name]
    st.font.name = "Aptos Display" if name == "Title" else "Aptos"
    st.font.size = Pt(size)
    st.font.bold = True
    st.font.color.rgb = RGBColor.from_string(color)

p = doc.add_paragraph(style="Title")
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run("Protex")
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("FYP 1 Task Distribution and Eight Week Timeline")
r.bold = True
r.font.size = Pt(14)
r.font.color.rgb = RGBColor(89, 89, 89)

doc.add_paragraph("Project members: Muhammad Bilal and Muhammad Abdullah", style="Subtitle").alignment = WD_ALIGN_PARAGRAPH.CENTER
doc.add_paragraph("This document presents the agreed work distribution and first-semester schedule for Protex, an AI-enabled smart safety jacket for industrial workers.")

doc.add_heading("1 Project Overview", level=1)
doc.add_paragraph("Protex is a smart safety jacket designed to monitor an industrial worker’s health and surrounding conditions. The prototype will collect selected sensor readings through an ESP32 controller, provide local warnings, and send important information to a backend and mobile application for supervisor monitoring. During FYP-1, the team will focus on a reliable basic prototype, initial application screens, backend connectivity, and the first five documentation chapters.")

doc.add_heading("2 Work Distribution", level=1)
doc.add_heading("2.1 Muhammad Bilal Hardware and Embedded Systems", level=2)
for item in [
    "Finalize the sensor list, ESP32 architecture, circuit connections, and power plan.",
    "Integrate and test MAX30102 for heart rate and SpO2, the temperature sensor, MPU6050, BME280, and MQ-2.",
    "Develop ESP32 firmware for reading, timestamping, filtering, and validating sensor data.",
    "Implement basic movement and fall-detection logic using acceleration, orientation, impact, and inactivity.",
    "Integrate the buzzer, LEDs, vibration motor, SOS button, GPS, and battery monitoring.",
    "Prepare the hardware block diagram, circuit diagram, firmware notes, and hardware test results.",
    "Support the backend connection by defining the sensor data format sent by the jacket."
]:
    doc.add_paragraph(item, style="List Bullet")

doc.add_heading("2.2 Muhammad Abdullah Backend Mobile Application and Documentation", level=2)
for item in [
    "Design the backend structure and database entities for users, workers, jackets, readings, alerts, and incidents.",
    "Develop secure supervisor login and basic worker and jacket registration.",
    "Build the initial Protex mobile application with dashboard, worker details, emergency alert, and map screens.",
    "Connect sample ESP32 data to the backend and display the latest readings in the app.",
    "Store emergency alerts and provide an acknowledgement button for the supervisor.",
    "Display battery, online/offline, GPS, and communication status.",
    "Prepare the first five documentation chapters, diagrams, screenshots, meeting records, and user instructions."
]:
    doc.add_paragraph(item, style="List Bullet")

doc.add_heading("2.3 Shared Responsibilities", level=2)
for item in [
    "Agree on requirements, architecture, weekly targets, and changes before implementation.",
    "Review each other’s work during the weekly progress meeting.",
    "Perform hardware-to-backend-to-app integration and end-to-end testing together.",
    "Maintain a signed attendance record and a short weekly progress update.",
    "Prepare the mid-evaluation demonstration, final presentation, testing evidence, and conclusion together."
]:
    doc.add_paragraph(item, style="List Bullet")

doc.add_heading("3 Basic System Flow", level=1)
doc.add_paragraph("Sensors → ESP32 processing → local safety rules → GSM/Wi-Fi/LoRa communication → backend and database → Protex mobile application → supervisor acknowledgement.")
doc.add_paragraph("For FYP-1, the team will first use basic safety rules. A normal reading will show a safe status, an abnormal reading will show a warning, and a confirmed fall, SOS event, or high gas reading will create an emergency alert.")

doc.add_heading("4 Eight Week Timeline", level=1)
timeline = [
    ["Week 1", "Finalize sensors and ESP32 architecture", "Finalize app features and database entities", "Requirements and work distribution"],
    ["Week 2", "ESP32 setup; MAX30102 and temperature sensor test", "Create Firebase/backend project and login structure", "Chapter 1 and system overview"],
    ["Week 3", "MPU6050 and BME280 integration", "Create Worker and Jacket collections", "Chapter 2 and architecture diagrams"],
    ["Week 4", "MQ-2 integration and basic safety thresholds", "Send sample ESP32 data to backend", "Chapter 3 and initial backend proof"],
    ["Week 5", "Local buzzer, LED, vibration and SOS integration", "Build dashboard and worker-details screens", "Chapter 4 and first app screenshots"],
    ["Week 6", "GPS and battery monitoring integration", "Build emergency-alert and map screens", "Chapter 5 draft and API/database testing"],
    ["Week 7", "Combine sensor readings and test basic fall logic", "Connect live backend data with app", "Integrated prototype and test cases"],
    ["Week 8", "Demonstrate complete basic jacket prototype", "Demonstrate app, alert and stored data", "Mid-evaluation report and presentation"],
]
add_table(doc, ["Week", "Hardware and firmware", "Backend and mobile app", "Documentation and output"], timeline, [0.7, 2.25, 2.25, 2.25])

doc.add_heading("5 FYP 1 Completion Targets", level=1)
for item in [
    "Complete and submit the first five project documentation chapters.",
    "Finalize the hardware and software system architecture.",
    "Integrate and demonstrate the initial sensors through the ESP32.",
    "Complete basic ESP32 firmware for sensor data collection.",
    "Complete the basic backend and database design.",
    "Reach at least 20 percent of the planned coding and implementation.",
    "Develop the initial mobile application screens.",
    "Establish basic communication between the jacket, backend, and app.",
    "Demonstrate a working prototype with at least one live sensor-to-app data flow.",
    "Maintain weekly progress records and signed attendance."
]:
    doc.add_paragraph(item, style="List Bullet")

doc.add_heading("6 Mid Evaluation Demonstration", level=1)
doc.add_paragraph("At the mid evaluation, the team will demonstrate a sensor reading collected by the ESP32, stored in the backend, and displayed in the Protex mobile application. The team will also demonstrate an SOS or simulated fall alert, the local buzzer or vibration response, the emergency alert screen, and the acknowledgement record.")

doc.add_heading("7 Signatures", level=1)
sig = add_table(doc, ["Name", "Signature", "Date"], [
    ["Muhammad Bilal", "", ""],
    ["Muhammad Abdullah", "", ""],
    ["Supervisor", "", ""],
], [2.6, 2.4, 2.4])

doc.save(OUT)
print(OUT)
