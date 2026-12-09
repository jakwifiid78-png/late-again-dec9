import os  # entry writer

LINE = "Sorry I'm late; my GPS said 'recalculating' so many times I thought we were in couples therapy."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
