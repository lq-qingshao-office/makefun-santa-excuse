import os

LINE = "Sorry, the elves put your gift on airplane mode, so it landed at the wrong house with excellent confidence."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
