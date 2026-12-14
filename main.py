import os

LINE = "You don't have to be perfect today. You just have to be present. And wear shoes in the car."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
