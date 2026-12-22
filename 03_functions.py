# Functions

def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"


def add(a, b):
    return a + b


def is_even(number):
    return number % 2 == 0


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


square = lambda x: x * x

print(greet("Abebe"))
print(greet("Sara", greeting="Selam"))
print("3 + 4 =", add(3, 4))
print("Is 10 even?", is_even(10))
print("5! =", factorial(5))
print("Square of 9:", square(9))

def subtract(a, b):
    return a - b


print("10 - 4 =", subtract(10, 4))
