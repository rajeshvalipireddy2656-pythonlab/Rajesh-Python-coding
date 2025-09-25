function
#example
def greet ():
    print("welcome to python functions!")
greet()

#passing parameters and arguments

def greet_user(name):
    print("hello",name)
#caling function with argument
greet_user("hero")
greet()



#function arguments type

def add (a,b):
    print("sum is :",a+b)
add (5,10)

#keyword arguments
def introduce(name,age):
    print(f"my name is {name} and i am {age} years old")
introduce(age = 29, name = "hero")

#default arguments

def greet(name = "Guest"):
    print("Hello",name)
greet()
greet("ram")

#example of local vs global variable
#global variable
x = 100
def func():
    #local variable
    y = 50
    print("inside function ,x=", x)#access global
    print("inside function ,y = ", y) #access local
    print("outside function,x = ", x)  #accessible#