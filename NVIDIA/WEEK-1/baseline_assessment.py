print("===================================")
print(" WEEK 1 - BASELINE ASSESSMENT")
print("===================================")

name = input("Enter your name: ")

questions = [
    ("Which function displays output in Python?",
     ["1. input()", "2. print()", "3. int()"], "2"),

    ("Which data type stores True or False?",
     ["1. String", "2. Float", "3. Boolean"], "3"),

    ("What is the output of 5 + 3?",
     ["1. 8", "2. 53", "3. 2"], "1"),

    ("Which symbol is used for equality comparison?",
     ["1. =", "2. ==", "3. !="], "2"),

    ("Which loop iterates over a sequence?",
     ["1. for", "2. if", "3. break"], "1"),

    ("What does len() return?",
     ["1. Data type", "2. Number of elements", "3. Sum"], "2"),

    ("What is a CSV file mainly used for?",
     ["1. Tabular data", "2. Audio", "3. Video"], "1"),

    ("What does a missing dataset value mean?",
     ["1. Value unavailable", "2. Always zero", "3. Always negative"], "1"),

    ("What is a duplicate record?",
     ["1. Unique record", "2. Repeated record", "3. Empty record"], "2"),

    ("Which function accepts user input?",
     ["1. print()", "2. input()", "3. type()"], "2")
]

score = 0

for i, q in enumerate(questions, 1):
    print("\nQuestion", i)
    print(q[0])

    for option in q[1]:
        print(option)

    answer = input("Enter answer (1/2/3): ")

    if answer == q[2]:
        print("Correct!")
        score += 1
    else:
        print("Incorrect!")

percentage = score / len(questions) * 100

print("\n========== RESULT ==========")
print("Student:", name)
print("Score:", score, "/", len(questions))
print("Percentage:", percentage, "%")

with open("evidence/day1_baseline.txt", "w") as file:
    file.write(f"Student: {name}\n")
    file.write(f"Score: {score}/{len(questions)}\n")
    file.write(f"Percentage: {percentage}%\n")

print("Result saved successfully!")
