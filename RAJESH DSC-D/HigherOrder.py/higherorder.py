#square 
def square (x):
    return x * x 
numbers = [19,23,45,676,89]
squared = list(map(square,numbers))
print(squared)

#filter
def is_even(x):
    return x%2 ==0
numbers = [1,2,3,4,5,6]
even_numbers = list(filter(is_even,numbers))
print(even_numbers)

#filter
def is_odd(x):
    return x%2 !=0
numbers = [1,2,3,4,5,6]
odd_numbers = list(filter(is_odd,numbers))
print(odd_numbers)

#functions import reduce
from functools import reduce
def add(x,y):
    return x+y
numbers = [1,2,3,4,5]
sum_numbers = reduce(add,numbers)
print(sum_numbers)