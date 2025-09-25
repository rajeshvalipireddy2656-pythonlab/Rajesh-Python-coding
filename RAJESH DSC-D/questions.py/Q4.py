# Function to calculate the sum of elements in a list
def sum_of_list(numbers):
    total = 0  # start with 0
    for num in numbers:  # loop through each element
        total += num     # add each element to total
    return total  # return the final sum

# Example usage
my_list = [10, 20, 30, 40, 50]
result = sum_of_list(my_list)
print("The sum of the list is:", result)




# shortcut

def sum_of_list(numbers):
    return sum(numbers)
