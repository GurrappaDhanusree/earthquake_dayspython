#Strings
s="""python
    is
    programming language"""
print(s)
#1.replacing
s="python programming"
print(s)
print(type(s))
s1=s.replace("python","Java")
print(s1)
print(id(s))
print(id(s1))
#2.Upper
s="python programming"
st=s.upper()
print(st)
print(type(s))
s1=s.replace("python","Java")
s2=s1.upper()
print(s2)
print(id(st))
print(id(s2))
#3.Lower
#4.Title
A="dhanusree"
print(A)
A1=A.title()
print(A1)
#LEFT STRIP and RIGHT STRIP,STRIP
A="  dhanusree    "
print(A)
print(A.title())
print(A.lstrip())
print(A.rstrip())
print(A.strip())
#STRING INDEXING
string="Gurrappa DhanuSree"
print(string)
print("Forward indexing: ",string[4])
print("Forward indexing: ",string[10])
print("Backward indexing: ",string[-7])
print(string[0:12])#slicing