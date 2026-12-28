import os

sentence = "In my defense, I survived a hundred drizzles, and one gust outside the station flipped me inside out just as your train arrived, so I retired as a witness, not a roof."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(sentence)

print(sentence)
