#exaple 
def greet():
    print("Welcome to Python Functions!")
greet()

# Passing Parameters and Arguments
def greet_user(name):
    print("Hello,",name)
greet_user("hero")

#Functuons Arguments Types:
#positional arguments
def add(a,b):
    print("sum is:", a+b)
add(5,10)


#key word Arguments:
def introduce(name,age):
    print(f"My name is {name} and I am {age} years old.")
introduce(age = 29,name = "hero")

#b) Deafult arguments 
def greet(name = "guest"):
    print("Hello,",name)
greet()
greet("ram") 


#sope of variables
#Global variable
x = 100
def func():
    #local variable
    y = 50
    print("Inside function, x =", x) #Access global
    print("Inside function, y =", y) #Access local
func()


#1)
a = int(input("Enter a number : "))
b = int(input("Enter a number : "))
def mul_number(a,b):
    print(a*b)
mul_number(a,b)

#2)
num = int(input("Enter a num :"))
def num_even_or_odd(num):
    if num%2==0:
       print("even")
    else:
       print("odd") 
num_even_or_odd(num)

#5)
name = input("Enter a string : ")
def revers_string(name):
    print(name[::-1])
revers_string(name)

#4)
n1 = int(input("enter first number"))
n2 = int(input("enter second number"))
n3 = int(input("enter third number"))
def large_num_of_three(a,b,c):
    if a>=b and a>=c:
        return a
    elif b>=c and b>=a:
        return b
    else: 
        return c 
print(large_num_of_three(n1,n2,n3))   

#5)
word = input("Enter your name")
def count_vowels(word):
    vowels = "aeiouAEIOU"
    count = 0
    for char in word:
         if char in vowels:
             count+=1
             return count
print(count_vowels(word))


#The function should return factorial of n
n1 = int(input("Enter a number:"))
def factorial(n):
    result = 1
    for i in range(1,n+1):
        result*=i
    return result
print(factorial(n1))





















