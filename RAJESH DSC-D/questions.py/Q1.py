# Program to accept 5 student names and write them into students.txt

# Open the file in write mode
with open("students.txt", "w") as file:
    # Loop to accept 5 names
    for i in range(1, 6):
        name = input(f"Enter the name of student {i}: ")
        file.write(name + "\n")  # Write each name on a new line

print("All 5 student names have been written to students.txt")
