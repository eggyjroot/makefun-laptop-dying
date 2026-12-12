import os

TEXT = "At 1%: your 47 tabs will restore. The incognito ones die with me."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "wb") as f:
    f.write(TEXT.encode("utf-8"))
