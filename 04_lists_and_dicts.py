# Lists, tuples, sets and dictionaries

fruits = ["apple", "banana", "mango"]
fruits.append("orange")
fruits.remove("banana")
print("Fruits:", fruits)
print("First:", fruits[0], "| Last:", fruits[-1])

# List comprehension
squares = [x ** 2 for x in range(1, 6)]
print("Squares:", squares)

# Tuple (cannot be changed)
point = (3, 4)
print("Point:", point)

# Set (unique values only)
numbers = {1, 2, 2, 3, 3, 3}
print("Set:", numbers)

# Dictionary
student = {"name": "Sara", "age": 21, "course": "C++"}
student["age"] = 22
student["city"] = "Addis Ababa"
for key, value in student.items():
    print(f"{key}: {value}")