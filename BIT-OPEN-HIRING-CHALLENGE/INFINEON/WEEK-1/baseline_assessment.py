questions = [
    ("Which component executes instructions?",
     ["RAM", "CPU", "SSD"], 2),

    ("Which memory loses data when power is off?",
     ["RAM", "SSD", "USB drive"], 1),

    ("Which is an operating system?",
     ["Python", "Linux", "CPU"], 2),

    ("Which command shows the current directory?",
     ["ls", "pwd", "mkdir"], 2),

    ("Which command lists files?",
     ["ls", "cd", "pwd"], 1),

    ("What is a safe password practice?",
     ["Share passwords", "Reuse passwords", "Use unique passwords"], 3),

    ("What should you do with a suspicious email link?",
     ["Open it", "Verify the sender", "Share it"], 2),

    ("What does an operating system manage?",
     ["Hardware and applications", "Only passwords", "Only files"], 1),

    ("What does a file extension indicate?",
     ["File format", "Screen size", "Password"], 1),

    ("Where should you obtain software?",
     ["Unknown links", "Trusted approved sources", "Random messages"], 2)
]

score = 0
results = []

for number, (question, options, correct) in enumerate(questions, 1):
    print(f"\n{number}. {question}")

    for index, option in enumerate(options, 1):
        print(f"{index}. {option}")

    while True:
        answer = input("Enter 1, 2 or 3: ").strip()
        if answer in ("1", "2", "3"):
            break
        print("Please enter 1, 2 or 3.")

    if int(answer) == correct:
        score += 1
        results.append(f"Question {number}: Correct")
    else:
        results.append(f"Question {number}: Incorrect")

print(f"\nFinal Score: {score}/{len(questions)}")

from pathlib import Path
from datetime import datetime

folder = Path("evidence")
folder.mkdir(exist_ok=True)
filename = folder / f"baseline_{datetime.now():%Y%m%d_%H%M%S}.txt"

with filename.open("w") as file:
    file.write(f"Baseline Score: {score}/{len(questions)}\n")
    file.write("\n".join(results))

print(f"Result saved to {filename}")
