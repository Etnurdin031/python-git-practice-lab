# Conditions and loops

score = 78

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"
print(f"Score {score} -> Grade {grade}")

# for loop
for i in range(1, 6):
    print("Square of", i, "is", i ** 2)

# while loop
count = 3
while count > 0:
    print("Countdown:", count)
    count -= 1
print("Liftoff!")

# FizzBuzz
for n in range(1, 16):
    if n % 15 == 0:
        print("FizzBuzz")
    elif n % 3 == 0:
        print("Fizz")
    elif n % 5 == 0:
        print("Buzz")
    else:
        print(n)