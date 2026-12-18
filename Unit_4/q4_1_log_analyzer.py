"""
Name: Anjali Nandanwar
Roll Number: RU-25-10205
Unit: 4
Question Number: 4.1
"""

from collections import Counter
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).parent
LOG_FILE = BASE_DIR / "server.log"
REPORT_FILE = BASE_DIR / "report.txt"
AUDIT_FILE = BASE_DIR / "audit.txt"


def create_sample_log() -> None:
    levels = ["INFO", "WARNING", "ERROR"]
    lines = [
        f"2026-12-18 08:{i:02d}:00 [{levels[i % 3]}] Service event {i} user_login session_active\n"
        for i in range(1, 25)
    ]
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        f.writelines(lines)


def main() -> None:
    create_sample_log()

    with open(LOG_FILE, "r", encoding="utf-8") as f:
        content = f.read()

    lines = content.splitlines()
    words = content.split()
    severity_counts = Counter()
    word_counts = Counter()

    for line in lines:
        for lvl in ("INFO", "WARNING", "ERROR"):
            if f"[{lvl}]" in line:
                severity_counts[lvl] += 1
        for token in line.lower().split():
            cleaned = token.strip("[](),.:")
            if cleaned and not cleaned.startswith("2026-") and ":" not in cleaned:
                word_counts[cleaned] += 1

    top_5 = word_counts.most_common(5)

    report = (
        "SERVER LOG ANALYSIS REPORT\n"
        f"Lines: {len(lines)}\n"
        f"Words: {len(words)}\n"
        f"Characters: {len(content)}\n"
        f"Severity Counts: {dict(severity_counts)}\n"
        f"Top 5 Words: {top_5}\n"
    )

    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        f.write(report)

    with open(AUDIT_FILE, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now().isoformat()} | Analyzed {LOG_FILE.name} -> {REPORT_FILE.name}\n")

    print(report)


if __name__ == "__main__":
    main()