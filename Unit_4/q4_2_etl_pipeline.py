"""
Name: Anjali Nandanwar
Roll Number: RU-25-10205
Unit: 4
Question Number: 4.2
"""

from collections import defaultdict
import csv
import json
from pathlib import Path
import xml.etree.ElementTree as ET

BASE_DIR = Path(__file__).parent
CSV_FILE = BASE_DIR / "records.csv"
JSON_FILE = BASE_DIR / "cleaned_records.json"
XML_FILE = BASE_DIR / "cleaned_records.xml"
HTML_FILE = BASE_DIR / "report.html"


def seed_csv() -> None:
    rows = [
        ["ID", "Name", "Category", "Score", "Status"],
        ["1", "Aarav", "CSE", "88", "Active"],
        ["2", "Diya", "ECE", "92", "Active"],
        ["3", "Kabir", "CSE", "64", "Active"],
        ["4", "Ananya", "IT", "79", "Active"],
        ["5", "Vikram", "ECE", "55", "Inactive"],
        ["6", "Sneha", "CSE", "95", "Active"],
        ["7", "Riya", "IT", "84", "Active"],
        ["8", "Dev", "ME", "71", "Active"],
        ["9", "Tara", "ME", "61", "Inactive"],
        ["10", "Nikhil", "IT", "90", "Active"],
    ]
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(rows)


def main() -> None:
    seed_csv()

    records = []
    with open(CSV_FILE, "r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            row["Score"] = float(row["Score"])
            records.append(row)

    grouped_scores = defaultdict(list)
    for r in records:
        grouped_scores[r["Category"]].append(r["Score"])

    summary = {
        cat: {
            "count": len(vals),
            "min": min(vals),
            "max": max(vals),
            "mean": round(sum(vals) / len(vals), 2),
        }
        for cat, vals in grouped_scores.items()
    }

    threshold = 75.0
    filtered = [r for r in records if r["Score"] >= threshold]

    with open(JSON_FILE, "w", encoding="utf-8") as f:
        json.dump({"summary": summary, "filtered_records": filtered}, f, indent=2)

    root = ET.Element("Records")
    for r in filtered:
        item = ET.SubElement(root, "Record")
        for k, v in r.items():
            ET.SubElement(item, k).text = str(v)
    ET.ElementTree(root).write(XML_FILE, encoding="utf-8", xml_declaration=True)

    rows_html = "".join(
        f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Category']}</td><td>{r['Score']}</td><td>{r['Status']}</td></tr>"
        for r in filtered
    )
    html = (
        "<html><head><style>table{border-collapse:collapse;font-family:Arial}"
        "th,td{border:1px solid #888;padding:6px 10px}</style></head><body>"
        f"<h2>Filtered Records (Score >= {threshold})</h2>"
        f"<table><tr><th>ID</th><th>Name</th><th>Category</th><th>Score</th><th>Status</th></tr>{rows_html}</table>"
        "</body></html>"
    )
    HTML_FILE.write_text(html, encoding="utf-8")
    print("ETL complete. Summary:", summary)


if __name__ == "__main__":
    main()