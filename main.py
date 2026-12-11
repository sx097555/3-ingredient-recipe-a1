import os

LINE = "Brown 60g butter 3 minutes till amber and nutty, toss with 200g hot spaghetti, 40g parmesan and pasta water: glossy, toasty, like a $28 trattoria plate."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
