# Program to find the sum and average of array elements

# Define an array (list in Python)
arr = [10, 20, 30, 40, 50]

# Calculate sum
total = 0
for num in arr:
    total += num

# Calculate average
average = total / len(arr)   # len(arr) gives the number of elements

# Display results
print("Array elements:", arr)
print("Sum of elements:", total)
print("Average of elements:", average)



# shortcut
arr = [10, 20, 30, 40, 50]
total = sum(arr)
average = total / len(arr)

print("Sum:", total)
print("Average:", average)

