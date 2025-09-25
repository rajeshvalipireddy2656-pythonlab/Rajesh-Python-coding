# TUPLE 
# we cannot  modify in tuple  as we did in list  
# TUPLE:  a collection of ordered elements that cannot be changed after creation.
# tuple is written in parathesis () 



#  printing dimensions
dimensions = (10, 20, 30)
print(dimensions)


# printing colors
colors = ('red', 'blue', 'green', 'yellow', 'black')
print(colors)



# check if an element exist or not
color = (input("enter your color"))
colors = ('red', 'blue', 'green', 'yellow', 'black')

if color in colors:
    print(" color is  available")

else:
    print("color is not available")




# check if an element exist or not

fruit = (input("enter your fruit"))
fruits = ('apple', 'banana', 'mango')

if fruit in fruits:
    print("fruit is in the tuple")

else:
    print("fruit is not in the tuple ")



# tuple indexing
fruits = ('apple', 'banana', 'mango', 'grapes', 'orange')
print(fruits[0])
print(fruits[2])
print(fruits[-1])


# slicing 
# slicing helps extract multiple elelments at once using start:stop:step.

fruits = ('apple', 'banana', 'mango', 'grapes', 'orange')

print(fruits[1:3])       # slice from index 1 to 3 (does not include index 3 )

print(fruits[:3])        # slice from begining to index 3

print(fruits[2:])        # slice from index 2 to end

print(fruits[::2])       # step slicing 

print(fruits[::-1])      # reverse tuple 


# count method:
# .count() = count occurrences of an element
numbers = (1,2,2,4,4,6,7,6,6,6,7,7,7,7,7,9,9,8)
count_7 = numbers.count(7)
print(count_7)   


# index method 
# .index() =  find the index of the first occurrence of an element.
# ex:

fruits = ('apple', 'banana', 'mango', 'orange')
index_apple = fruits.index('apple')
print(index_apple)

