# 1. Check even or odd
number = 7
if number % 2 == 0:
    print("Even")
else:
    print("Odd")

# 2. Find the larger number
a, b = 15, 10
if a > b:
    print("Larger:", a)
elif b > a:
    print("Larger:", b)
else:
    print("Equal")

# 3. Print numbers 1 to 5
for i in range(1, 6):
    print(i)

# 4. Sum numbers 1 to 10
total = 0
for i in range(1, 11):
    total += i
print("Sum:", total)

# 5. Countdown using while
count = 5
while count > 0:
    print(count)
    count -= 1
