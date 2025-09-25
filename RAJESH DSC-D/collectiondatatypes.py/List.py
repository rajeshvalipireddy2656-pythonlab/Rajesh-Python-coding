# LIST 
# list is written in square brackets []

fruits = ['apple', 'banana', 'mango', ]
fruits.remove('banana')  # removing of element(fruit)
fruits.append('grapes')  # adding of element(fruit)
fruits[1] = 'orange'     # changing of element(fruit)
print(fruits[0])         # access of element that is to print first element(fruit)
print(fruits[1])         # access of element that is to print second element(fruit)
print(fruits[-1])         # access of element that is to print last element(fruit)
print(fruits)



numbers = [8,6,5,4,4,5,7,4,3]    # Sorting(arranging in ascending order) of list
numbers.sort()
print(numbers)  



fruits = ['apple', 'banana', 'mango', ]
print(fruits)



fruits = ['apple', 'banana', 'mango', ]
fruits.append('grapes')  # removing of element(fruit)
print(fruits)


fruits = ['apple', 'banana', 'mango', ]
fruits.remove('banana')  # removing of element(fruit)
print(fruits)



fruits = ['apple', 'banana', 'mango', ]
fruits[1] = 'orange'     # changing of element(fruit)
print(fruits)



fruits = ['apple', 'banana', 'mango', ]
print(fruits[0])         # access of element that is to print first element(fruit)
print(fruits[1])         # access of element that is to print second element(fruit)
print(fruits[-1])         # access of element that is to print last element(fruit)
print(fruits)

# check if an element exist or not
color = (input("enter your color"))
colors = ['red', 'blue', 'green', 'yellow', 'black']

if color in colors:
    print(" color is  available")

else:
    print("color is not available")