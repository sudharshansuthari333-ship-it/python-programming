#Example handling zero division error
try:
    x=10/0
except zero division error:
print("x cannot divide by zero")
finally:
print("program ended")

#Example2
try:
    num = int("abc")
    result = 10/0
except value error:
print("x invalid number")
except zero DivisionError :
print("x cannot divide by zero")
finally:
print("done")


#Example 3
try:
    f = open("data.txt")
except Exception as e:
    print("Error",e)
finally:
    print("File handling attempted")