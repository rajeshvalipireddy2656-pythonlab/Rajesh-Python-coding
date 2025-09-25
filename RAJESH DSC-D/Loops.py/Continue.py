# CONTINUE 
# used to skip the current iteration and continue with the next one

for number in range(1, 6):
    if number == 3:
        print("skipping number 3 ")
        continue
    print(number)



# continue

for number in range(1, 30):
    if number %3 == 0:
        print("skipping number 3 ")
        continue
    print(number)


# numbers = [1,2,7,6,8,-3,-2,-4,-2,-8]
#     if number >= 0:
#         print("skip")
#         continue
#     print(numbers)