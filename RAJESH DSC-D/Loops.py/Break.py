# # breaking the loop


# # breaking the at number 5

for number in range(1, 10):
    if number == 5:
        print("breaking the loop at  5")
        break
    print(number)


# # break at first even number

for i in range(1, 10):
    if i %2==0:
        print(i)
        break



# # using list break at first even number

numbers = [1,3,4,5,6,7,8,9,10,11]
for number in numbers:
    if number % 2 == 0:
        print(number)
        break





while True :
    name = input(("enter 'rajesh' to stop:"))
    if name == 'rajesh':
        print("logined")
        break
    else:
        print("Try again")
