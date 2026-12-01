
# Q 1, Dynamic Typing  :

'''
Variables don't have fixed types — the type is determined at runtime, and you can reassign a variable to a different type anytime.
'''

# example
'''
x = 10          # x is an int
print(type(x))  # <class 'int'>

x = "hello"     # now x is a str — no error!
print(type(x))  # <class 'str'>

x = [1, 2, 3]   # now x is a list — still no error!
print(type(x))  # <class 'list'> 

'''
 #  Q 2, 

"""
name= input("enter your name:\n")
lenth=len(name)

upper=name.upper()

lower=name.lower()
print("lenth of name is:\n",lenth)
print("upper case name is:\n",upper)
print("lower case name is:\n",lower)
"""

"""
# Q 3,
a = int(input("enter first number:"))
b = int(input("enter second number:"))
print(" sum of the two numbers :", a + b)
print(" difference of the two numbers :", a - b)
print(" product of the two numbers :", a * b)
print(" quotient of the two numbers :", a / b)
print("data type of a:",type(a))
print("data type of b:",type(b))
print("result of a 'is' operator :",a is b)

"""

#Q 4,
'''
import math
num = float(input("enter a number:"))

square = num**2
cube = num**3
square_root = num**0.5

print("square :", square)
print("cube :", cube)
print("square root :", square_root)
'''
'''
num = int(input("Number enter karo: "))

result = 1
i = 1

while i <= num:
    result = result * i
    i = i + 1

print("Factorial hai:", result)

'''

list = [1, 2, 3, 4, 5]
list.append(6)
del list[0]
print("list", list)