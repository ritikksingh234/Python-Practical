# Name: Ritik Kumar Singh
# Roll Number: RU-25-11184
# Unit: 4
# Question Number: 4.1

from collections import Counter
from datetime import datetime
from pathlib import Path
import re

folder = Path(__file__).resolve().parent
log_file = folder / "server.log"
report_file = folder / "report.txt"
audit_file = folder / "audit.txt"

sample_lines = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:02:10 INFO User login completed",
    "2026-12-01 09:05:22 WARNING High memory usage detected",
    "2026-12-01 09:07:31 INFO Request processed successfully",
    "2026-12-01 09:10:04 ERROR Database connection failed",
    "2026-12-01 09:12:19 INFO Retry connection started",
    "2026-12-01 09:15:42 INFO Database connection restored",
    "2026-12-01 09:18:11 WARNING Slow response from service",
    "2026-12-01 09:20:05 INFO User logout completed",
    "2026-12-01 09:22:40 ERROR Invalid request received",
    "2026-12-01 09:25:15 INFO Cache cleared successfully",
    "2026-12-01 09:28:33 INFO Backup process started",
    "2026-12-01 09:30:00 WARNING Disk space running low",
    "2026-12-01 09:33:27 INFO Backup process completed",
    "2026-12-01 09:36:50 ERROR Payment service unavailable",
    "2026-12-01 09:40:12 INFO Payment retry successful",
    "2026-12-01 09:43:01 INFO Health check passed",
    "2026-12-01 09:45:44 WARNING CPU usage elevated",
    "2026-12-01 09:48:20 INFO Server status normal",
    "2026-12-01 09:50:59 ERROR Timeout while processing request"
]

# Create a sample log using write mode only when it does not already exist.
if not log_file.exists():
    with open(log_file, "w", encoding="utf-8") as file:
        file.write("\n".join(sample_lines) + "\n")

with open(log_file, "r", encoding="utf-8") as file:
    lines = file.readlines()

severity = Counter()
word_counts = Counter()
total_words = 0
total_characters = 0

for line in lines:
    total_characters += len(line)
    tokens = re.findall(r"\b[\w'-]+\b", line.lower())
    total_words += len(tokens)
    word_counts.update(tokens)
    for level in ("INFO", "WARNING", "ERROR"):
        if re.search(rf"\b{level}\b", line):
            severity[level] += 1

report = [
    "SERVER LOG ANALYSIS REPORT",
    "=" * 30,
    f"Total lines: {len(lines)}",
    f"Total words: {total_words}",
    f"Total characters: {total_characters}",
    "",
    "Severity counts:"
]
for level in ("INFO", "WARNING", "ERROR"):
    report.append(f"{level}: {severity[level]}")

report += ["", "Top 5 frequent words:"]
for word, count in word_counts.most_common(5):
    report.append(f"{word}: {count}")

with open(report_file, "w", encoding="utf-8") as file:
    file.write("\n".join(report) + "\n")

with open(audit_file, "a", encoding="utf-8") as file:
    file.write(f"Analyzer executed at {datetime.now().isoformat(timespec='seconds')}\n")

print("\n".join(report))
print("\nFiles created/updated: server.log, report.txt, audit.txt")
