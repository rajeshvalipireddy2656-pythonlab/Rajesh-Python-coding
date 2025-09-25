#integers

import array 
nums = array.array('i',[10,20,30,40,50])
print(nums[0::4])

# 
import array
nums = array.array('i',[10,20,30,40,50,60,70])
print(nums[2:5])

#second element
import array
arr = array.array('i',[10,20,30,40,50,60,70])
slice_arr = arr[1::2]
print("every second element :', slice_arr")

# negative indices
import array
arr = array.array ('i',[10,20,30,40,50,60,70])
slice_arr = arr[-5:-2]
print("sliced with negative indices:",slice_arr)

# print every second element
import array
arr = array.array('i',[10,20,30,40,50,60,70])
slice_arr = arr[1::2]
print("every second element :",slice_arr)

#sum
arr = array.array[5,10,15,20,25,30]
slice_array = arr[:4]
total = 0
for num in slice_arr:
    total += num
print("sliced array :", slice_arr)
print("sum: ", total)

#reverse
import array
array = [5,10,15,20,25,30]
print(array[::-1])