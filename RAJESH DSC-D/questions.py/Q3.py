# Program to create a new text file and write a name into it

# Open the file in write mode ("w")
# If the file doesn't exist, it will be created
# If it already exists, its contents will be overwritten
with open("student.txt", "w") as file:
    file.write("Rajesh\n")   # Write your name into the file

print("Your name has been written to student.txt")
