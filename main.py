import os

TEXT = "Your Honor, he flipped me for my cold side at 3 a.m., so I flipped his whole morning — soft, squishy justice."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT)
