# Variables and data types

name = "Python Learner"
age = 20
height = 1.75
is_student = True

print("Name:", name, "| type:", type(name))
print("Age:", age, "| type:", type(age))
print("Height:", height, "| type:", type(height))
print("Student?", is_student, "| type:", type(is_student))

# Type conversion
number_text = "42"
number = int(number_text) + 8
print("42 + 8 =", number)

# f-strings
print(f"{name} is {age} years old.")