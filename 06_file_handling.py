# File handling and exceptions

filename = "notes.txt"

# Write
with open(filename, "w") as f:
    f.write("Line 1: Git is powerful\n")
    f.write("Line 2: Python is fun\n")

# Append
with open(filename, "a") as f:
    f.write("Line 3: Practice every day\n")

# Read
with open(filename, "r") as f:
    for number, line in enumerate(f, start=1):
        print(number, line.strip())

# Exception handling
try:
    with open("missing_file.txt") as f:
        print(f.read())
except FileNotFoundError:
    print("That file does not exist.")
finally:
    print("Done.")