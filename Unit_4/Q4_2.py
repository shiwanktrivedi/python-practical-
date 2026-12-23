# Name: Shiwank Trivedi | Roll No: 11385 | Unit: 4 | Question: 4.2
import csv
import json
import xml.etree.ElementTree as ET
from statistics import mean

records = [
    {"ID": 1, "Name": "Asha", "Branch": "CSE", "Score": 88, "Status": "Pass"},
    {"ID": 2, "Name": "Ravi", "Branch": "ECE", "Score": 72, "Status": "Pass"},
    {"ID": 3, "Name": "Neha", "Branch": "CSE", "Score": 91, "Status": "Pass"},
    {"ID": 4, "Name": "Aman", "Branch": "ME", "Score": 38, "Status": "Fail"},
    {"ID": 5, "Name": "Isha", "Branch": "ECE", "Score": 81, "Status": "Pass"},
    {"ID": 6, "Name": "Karan", "Branch": "CSE", "Score": 67, "Status": "Pass"},
    {"ID": 7, "Name": "Pooja", "Branch": "ME", "Score": 55, "Status": "Pass"},
    {"ID": 8, "Name": "Dev", "Branch": "ECE", "Score": 43, "Status": "Pass"},
    {"ID": 9, "Name": "Maya", "Branch": "CSE", "Score": 79, "Status": "Pass"},
    {"ID": 10, "Name": "Arun", "Branch": "ME", "Score": 32, "Status": "Fail"}
]
fields = ["ID", "Name", "Branch", "Score", "Status"]

with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(records)

with open("students.csv", "r", newline="", encoding="utf-8") as file:
    data = list(csv.DictReader(file))

for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = int(row["Score"])

cleaned = [row for row in data if row["Score"] >= 40]
summary = {}
for branch in sorted({row["Branch"] for row in data}):
    scores = [row["Score"] for row in data if row["Branch"] == branch]
    summary[branch] = {"mean": round(mean(scores), 2),
                       "min": min(scores), "max": max(scores),
                       "count": len(scores)}

with open("students.json", "w", encoding="utf-8") as file:
    json.dump({"summary": summary, "qualified_students": cleaned}, file, indent=4)

root = ET.Element("Students")
for row in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="  ")
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

html_rows = "".join(
    "<tr>" + "".join(f"<td>{row[key]}</td>" for key in fields) + "</tr>"
    for row in cleaned
)
html = ("<!DOCTYPE html><html><head><title>Student Report</title>"
        "<style>body{font-family:Arial;margin:30px}table{border-collapse:collapse}"
        "th,td{border:1px solid #777;padding:8px}th{background:#dce8f5}</style>"
        "</head><body><h2>Qualified Student Report</h2><table><tr>"
        + "".join(f"<th>{key}</th>" for key in fields) + "</tr>"
        + html_rows + "</table></body></html>")
with open("students.html", "w", encoding="utf-8") as file:
    file.write(html)

print("Total records:", len(data))
print("Qualified records (score >= 40):", len(cleaned))
print("Branch summary:", summary)
print("Exported: students.json, students.xml, students.html")
