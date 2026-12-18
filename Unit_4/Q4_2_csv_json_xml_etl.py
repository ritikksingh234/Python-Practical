# Name: Ritik Kumar Singh
# Roll Number: RU-25-11184
# Unit: 4
# Question Number: 4.2

import csv
import json
import html
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import defaultdict
from statistics import mean

folder = Path(__file__).resolve().parent
csv_path = folder / "students.csv"
json_path = folder / "cleaned_students.json"
xml_path = folder / "cleaned_students.xml"
html_path = folder / "student_report.html"

sample_records = [
    ["ID", "Name", "Branch", "Score", "Status"],
    ["101", "Aarav", "CSE", "88", "Active"],
    ["102", "Diya", "IT", "76", "Active"],
    ["103", "Kabir", "CSE", "92", "Active"],
    ["104", "Meera", "ECE", "65", "Active"],
    ["105", "Ishaan", "IT", "81", "Active"],
    ["106", "Anaya", "CSE", "59", "Inactive"],
    ["107", "Rohan", "ECE", "73", "Active"],
    ["108", "Sara", "IT", "95", "Active"],
    ["109", "Vivaan", "CSE", "84", "Active"],
    ["110", "Aditi", "ECE", "90", "Active"]
]

if not csv_path.exists():
    with open(csv_path, "w", newline="", encoding="utf-8") as file:
        csv.writer(file).writerows(sample_records)

records = []
with open(csv_path, "r", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        row["Score"] = float(row["Score"])
        records.append(row)

groups = defaultdict(list)
for row in records:
    groups[row["Branch"]].append(row["Score"])

print("--- SUMMARY BY BRANCH ---")
for branch, scores in sorted(groups.items()):
    print(f"{branch}: count={len(scores)}, mean={mean(scores):.2f}, "
          f"min={min(scores):.2f}, max={max(scores):.2f}")

threshold = float(input("\nEnter minimum score threshold (default 70): ") or 70)
cleaned = [row for row in records if row["Score"] >= threshold]

with open(json_path, "w", encoding="utf-8") as file:
    json.dump(cleaned, file, indent=4)

root = ET.Element("Students")
for row in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="  ")
ET.ElementTree(root).write(xml_path, encoding="utf-8", xml_declaration=True)

table_rows = "\n".join(
    "<tr>" + "".join(f"<td>{html.escape(str(value))}</td>" for value in row.values()) + "</tr>"
    for row in cleaned
)
html_content = f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>Student Report</title>
<style>
body {{font-family: Arial; margin: 30px; background: #f4f7fb;}}
h1 {{color: #17365d;}}
table {{border-collapse: collapse; width: 100%; background: white;}}
th, td {{border: 1px solid #ccd4df; padding: 10px; text-align: left;}}
th {{background: #17365d; color: white;}}
tr:nth-child(even) {{background: #edf2f8;}}
</style></head><body>
<h1>Student Performance Report</h1>
<p>Minimum score threshold: {threshold}</p>
<table><thead><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr></thead>
<tbody>{table_rows}</tbody></table>
<p>Records exported: {len(cleaned)}</p>
</body></html>"""
html_path.write_text(html_content, encoding="utf-8")

print(f"\nFiltered records: {len(cleaned)}")
print("Created: cleaned_students.json, cleaned_students.xml, student_report.html")
