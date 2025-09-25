# Program to check whether a student has passed or failed

# Take marks as input from the user
marks = int(input("Enter the student's marks (out of 100): "))

# Check conditions using if-elif-else
if marks >= 40:
    print("Result: Pass")
elif marks < 40:
    print("Result: Fail")
else:
    print("Invalid input")
