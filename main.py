import os
line = "I held your crooked star, 47 ornaments and a thirsty cat all December, and at 6 a.m. you thank me by letting the kids use my branches as a coat rack."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line.strip())
