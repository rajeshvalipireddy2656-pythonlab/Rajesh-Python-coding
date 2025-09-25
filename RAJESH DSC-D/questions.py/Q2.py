import os

filename = "students.txt"

if os.path.exists(filename):
    with open(filename, "r") as file:
        print("File contents:")
        print(file.read())
else:
    print(f"Sorry, the file '{filename}' does not exist.")




from pathlib import Path

filename = Path("students.txt")

if filename.exists():
    with filename.open("r") as file:
        print("File contents:")
        print(file.read())
else:
    print(f"Sorry, the file '{filename}' does not exist.")
