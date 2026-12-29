print("WEEK 1 - DAY 4")
print("FIVE CONDITIONAL AND LOOP EXERCISES")

# Exercise 1: Even or Odd

print("\n1. EVEN OR ODD")

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")


# Exercise 2: Positive, Negative or Zero

print("\n2. NUMBER CHECK")

num = int(input("Enter a number: "))

if num > 0:
    print("Positive number")
elif num < 0:
    print("Negative number")
else:
    print("Zero")


# Exercise 3: Find the largest of three numbers

print("\n3. LARGEST NUMBER")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)


# Exercise 4: Multiplication table

print("\n4. MULTIPLICATION TABLE")

num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)


# Exercise 5: Sum of first N natural numbers

print("\n5. SUM OF NATURAL NUMBERS")

n = int(input("Enter a positive number: "))

if n > 0:
    total = 0

    for i in range(1, n + 1):
        total = total + i

    print("Sum:", total)
else:
    print("Please enter a positive number.")
