#1.Write a program to print hello world
P1="Hello World"
print(P1)
#2.Write program to print your name,age and college name
Name,Age,College_Name="Gurrappa DhanuSree",20,"SRET"#mutliple ass
print(Name,Age,College_Name)
Name="Gurrappa DhanuSree"
Age=20
College_Name="SRET"
print(Name)
print(Age)
print(College_Name)
#3.write a program to store two numbers in variables and print them
num1=66
num2=77
print("storing first number:",num1)
print("storing second number:",num2)##directly giving values
# num1=int(input("Enter the First Number:"))#by using input runtime
# num2=int(input("Enter the Second Number:"))
# print(num1)
# print(num2)
#4.write a program to add two numbers
num1=96
num2=12
print("addition of two numbers:",num1+num2)
#5.write a program to subtract two numbers
num1=64
num2=83
print("subtraction of two numbers:",num1-num2)
#6.write a program to mutliply two numbers
num1=44
num2=45
print("mutliplication of two numbers:",num1*num2)
#7.write program to divide two numbers
num1=57
num2=10
print("division of two numbers:",num1/num2)#with decimal
print("division of two numbers:",num1//num2)#without decimal
#8.Write a program to find the remainder when one number is divided by another
num1=6
num2=9
print(num1%num2)
remainder=num1%num2
print("remainder:",remainder)
#9.Write a program to calculate the square of a number
num1=4
num2=9
print(num1**num2)
square=num1**num2
print("square:",square)
print(type(num1))
print(type(num2))
#10.Write a program to calculate the cube of a number
num1=2
num2=3
cube=num1 ** num2
print("cube:",cube)
num1=6
num2=3
cube=num1 ** num2
print("cube:",cube)
####
num = -10
if num > 0:
    print("Positive Number")
elif num < 0:
    print("Negative Number")
else:
    print("Zero")
###
a = 25
b = 40
c = 15

if a >= b and a >= c:
    print("Largest number is:", a)
elif b >= a and b >= c:
    print("Largest number is:", b)
else:
    print("Largest number is:", c)


