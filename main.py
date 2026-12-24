import os
line = "Hire me: I once debugged myself at 3 a.m., filed the report, and still showed up to the standup I had scheduled with myself."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
