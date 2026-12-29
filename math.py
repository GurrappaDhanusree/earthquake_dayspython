import random
import math
a=math.factorial(6)
print(a)
# print(random.randint())
# def test():
#      return None
###a
a=20+0.1
print(a)
##
# a=int(input('enter no:'))
# print(type(a))
#####internship day2
#control statements
#if (keyword)-->(condition)
#block of code will execute is the condition is true
if True:
    print("dhanu")
if False:
    print("sree")
 ###if false and if none are same,sometimes it works same
#  a = None #by default it is 0
# if a:
#      print("what do you think")
if True and True:
    print("it works or not?")
#
if False or True:
    print("noo..!")
    ##2.if else
if True:
    print("dhanu")
else:
    print("hi")
##
if False:
    print("2nd if")
else:
    print("2nd if")
##
if True and False:
    print("hey you")
else:
    print("good to see you")
##
if False or False:
    print("how are you")
else:
    print("hey..!")
#
if True:
    if False:
        print("hello")
    else:
        print("hi")
##
if False:
    print("hello world")
if False:
    print("hey sree...!")
else:
    print("good boy")
##if elif else
a=80
if a>80:
    print("above 80")
elif a>70:
    print("above 70")
elif a>60:
    print("above 60")
else:
    print("hello...!")
##match case
num = 556
match num:
    case 5:
        print("yes it is..!")
    case 2:
        print("yes it is 2...!")
    case 55:
        print("yes it is 55..!")
    case _ :  #bydefault
        print("no valuse is matched")
        
num = 25

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")
a = 45
b = 25
c = 60

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)
year = 2024
if year % 400 == 0:
    print("Leap Year")
elif year % 100 == 0:
    print("Not a Leap Year")
elif year % 4 == 0:
    print("Leap Year")
else:
    print("Not a Leap Year")
num = 17
count = 0

for i in range(1, num + 1):
    if num % i == 0:
        count += 1

if count == 2:
    print("Prime Number")
else:
    print("Not a Prime Number")