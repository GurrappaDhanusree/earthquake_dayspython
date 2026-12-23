#arthmetic
# num1=3
# num2=10
# print("addition of num1 and num2:",num1+num2)
# # num1=5
# # num2=67
# print("sub of num1 and num2: ",num1-num2)
# print("mulitple of num1 and num2: ",num1*num2)
# print("division of num1 and num2: ",num1/num2)
# print("module of num1 and num2: ",num1%num2)
# print("floor div of num1 and num2: ",num1//num2)
##
# num1=5
# num2=9
# print("dividion of num1 and num2: ",num1/num2)
# print("module of num1 and num2: ",num1%num2)
# print("floor div of num1 and num2 :",num1//num2)
# ##comparison
# num1=45
# num2=75
# print("greater:",num1>num2)
# print("lesser: ",num1<num2)
# print("greater than or equal :",num1>=num2)
# print("lesser than or equal : ",num1<=num2)
# print("not equals to: ",num1!=num2)
# print("equals to : " ,num1==num2)
# ##Assignment
# num2=26
# num2+=5
# print("adding addition of 5: ",num2)
# num2-=6
# print("sub with 6: ",num2)
# num2/=4
# print("division of 4 : ",num2)
# num2%=4
# print("module of 4 : ",num2)
# num2//=3
# print("floordivision of 4 : " ,num2)
##Logical
#AND(BOTH CONDITION SHOULD BE TURE)
num3=10
num4=6
print(num3>num4 and num4<num3)
print(num3>=num4 and num3<=num4)
#OR
c=5
d=7
print(c>d or c<d)
print(c<d or c>d)
#not
print(not(c<d))
#membership(in,notin)
data=[10,40,20,"dhanu",10]
print(20 in data)
print("sree" not in data)
print(30 not in data)
print("dhanu" in data)
##single line
print(10,12 in [30,56,89,10])
#identity
data1="math"
data2="ML"
print(data1 is data2)
print(data1 is not data2)
##Bitwise with binary values
a=6
b=7
print(a&b)
print(a|b)
print(a^b)
print(~a)
print(6<<1)
print(6>>1)
#Write a Python program to perform addition, subtraction, multiplication, division, and modulus on two numbers
a = 20
b = 10
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)
#Write a Python program to compare two numbers using comparison operators.
a = 15
b = 10
print(a > b)
print(a < b)
print(a == b)
print(a != b)
print(a >= b)
print(a <= b)
#Write a Python program to check whether a number is between 10 and 50 using logical operators.
num = 25
print(num > 10 and num < 50)
print(num < 10 or num > 50)
print(not(num > 10))
#Write a Python program to check whether an element exists in a list using membership operators.
fruits = ["apple", "banana", "mango", "orange"]
print("apple" in fruits)
print("grapes" not in fruits)
print("mango" in fruits)