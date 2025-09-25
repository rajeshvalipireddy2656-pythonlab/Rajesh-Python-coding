#array
import array
numbers = array.array('i',[1,2,3,4,5])
print(numbers)



float
import array 
float = array.array('f',[1.1,1.2,3.3])
print(float)


#accessing elements
import array
nums = array.array('i',[10,20,30,40])
print(nums[0])
print(nums[1])
print(nums[-1])

#slicing array
import array 
nums = array.array('i',[10,20,30,40,50])
print(nums[1:4])
print(nums[::-1])

#adding elements
import array
nums = array.array('i',[1,2,3])
nums.append(4)
print(nums)

#insert 
nums.insert(1,10)
print (nums)


#removing elements

nums = array.array('i',[10,20,30])
del nums[0]
print(nums)