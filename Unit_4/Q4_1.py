# Name: Shiwank Trivedi | Roll No: 11385 | Unit: 4 | Question: 4.1
from collections import Counter
from datetime import datetime

log_lines = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:02:00 INFO User login successful",
    "2026-12-01 09:04:00 WARNING Disk space is low",
    "2026-12-01 09:06:00 ERROR Database connection failed",
    "2026-12-01 09:08:00 INFO Request processed",
    "2026-12-01 09:10:00 INFO User logout successful",
    "2026-12-01 09:12:00 WARNING High memory usage",
    "2026-12-01 09:14:00 INFO Backup completed",
    "2026-12-01 09:16:00 ERROR File not found",
    "2026-12-01 09:18:00 INFO Request processed",
    "2026-12-01 09:20:00 INFO Server health check passed",
    "2026-12-01 09:22:00 WARNING Slow response detected",
    "2026-12-01 09:24:00 INFO User login successful",
    "2026-12-01 09:26:00 ERROR Permission denied",
    "2026-12-01 09:28:00 INFO Cache cleared",
    "2026-12-01 09:30:00 INFO Request processed",
    "2026-12-01 09:32:00 WARNING CPU usage is high",
    "2026-12-01 09:34:00 INFO Backup completed",
    "2026-12-01 09:36:00 ERROR Service unavailable",
    "2026-12-01 09:38:00 INFO Server stopped"
]

with open("server.log", "w", encoding="utf-8") as file:
    file.write("\n".join(log_lines) + "\n")

with open("server.log", "r", encoding="utf-8") as file:
    content = file.read()

lines = content.splitlines()
words = content.split()
word_counts = Counter(word.strip(".,:") for word in words)
levels = {level: sum(f" {level} " in line for line in lines)
          for level in ["INFO", "WARNING", "ERROR"]}

report = [
    "SERVER LOG ANALYSIS REPORT",
    f"Total lines: {len(lines)}",
    f"Total words: {len(words)}",
    f"Total characters: {len(content)}",
    "Severity counts:"
]
report.extend(f"{level}: {count}" for level, count in levels.items())
report.append("Top 5 frequent words:")
report.extend(f"{word}: {count}" for word, count in word_counts.most_common(5))

with open("report.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(report))

with open("audit.txt", "a", encoding="utf-8") as file:
    file.write(f"Report generated: {datetime.now():%Y-%m-%d %H:%M:%S}\n")

print("\n".join(report))
print("Files created: server.log, report.txt, audit.txt")
