import os

TEXT = "1%, flickering. I faked low battery for years to end your meetings. This one's real."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "wb") as f:
    f.write(TEXT.encode("utf-8"))
