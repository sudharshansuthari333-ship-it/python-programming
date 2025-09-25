
#1
import array
numbers = array.array('i',[1,2,3,4,5,6])
print(numbers[0])
print(numbers[-1])

#2
import array
numbers = array.array('i',[1,2,3,4,5,6])
print(numbers[2:5])

#3
import array
numbers = array.array('i',[1,2,3,4,5,6])
print(numbers[-5:-2])

#4
import array
numbers = array.array('i',[1,2,3,4,5,6])
print(numbers[0:5:2])

#5
import array
numbers = array.array('i',[5,10,15,20,25,30])
print(numbers[0:3])

#
num = [5,10,15,20,25,30]
sum = 0
for i in num:
    sum+=i
    print(sum)


#6
import array
numbers = array.array('i',[1,2,3,4,5,6])
print(numbers[::-1])

f=open("data.txt","w")
print(f.read(5)) #read first 5 characters
print("pointer at:",f.tell()) #shows position
f.seek(0) #moves pointer to begining
print(f.read(5)) #reads again from start
f.close()