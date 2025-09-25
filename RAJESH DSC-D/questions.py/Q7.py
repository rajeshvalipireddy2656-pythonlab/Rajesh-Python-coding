# Program to check whether a given element is present in a list

# Define a list
students = ["Rajesh", "Anita", "Vikram", "Sita", "Arjun"]

# Take input from the user
name = input("Enter a name to search: ")

# Check using membership operators
if name in students:
    print(f"{name} is present in the list ✅")
elif name not in students:
    print(f"{name} is NOT present in the list ❌")
