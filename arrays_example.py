#Create Integer Array
import array
numbers = array.array('i',[1,2,3,4,5])
print(numbers)

#Create Float Array
import array
floats = array.array('f',[1,1,2,2,3,3])
print(floats)

#operations on arrays 
#Access Elements (indexing)
import array
nums = array.array('i',[10,20,30,40])
print(nums[0])
print(nums[-1])
print(nums[2])
print(nums[-3])

#Slicing arrays 
import array
nums = array.array('i',[10,20,30,40,50])
print(nums[1:4])

#Adding Elements
import array
nums = array.array('i',[1,2,3])
print(nums)

#insert at specific index    .insert(index,value)
import array
nums = array.array('i',[1,2,3])
nums.insert(1,10)
print(nums)

#Removing Elements 
import array
nums = array.array('i',[1,10,2,3])
nums.remove(10)
print(nums)

#Remove elements by inddex:
import array
nums = array.array('i',[1,2,3])
del nums[0]
print(nums)

#Basic nym operations on arrays 
import array
numbers = array.array('i',[1,2,3,4,5])
print(len(numbers))
print(sum(numbers))
print(max(numbers))
print(min(numbers))












