#slicing
String="chinnu"
print(String[ : ])
print(String[0:4])
print(String[1:5])
print(String[ :-1])
print(String[ :-3]) 
#list
W=[ ]
print(W)
print(type(W))
D=[20,30,40]
print(D)
print(type(D))
D=20,30,40  #TUPLE
print(D)
print(type(D))
data=[20,8.0,"dhanu","True","None"]
print(data)
print(type(data))
data[1]=7.5#to change the data("it will remove that element and add new elememt")
print(data)
#indexing should change
data=[20,8.0,"sree","True","None"]
print(data)
data.insert(2,30)#without removing data adding an element by using "insert",it will change positions
print(data)
data.insert(0,"dhanusree")
print(data)
data2=[30,40,40]
data2.append(40)
print(data2)
print(type(data2))
data3=[30,40]
data3.extend([40,50,70,80,"marks"])
print(data3)
print(type(data3))
#####checking append with multiple elements
data4=["data1","data2",30]
print(data4)
data4.append(["dhanu","marks",70,80])
print(data4)
###TUPLE
t=( )
print(t)
print(type(t))
##
t=(10)
print(t)
print(type(t))
##
# t1=(10,)
# print(t1)
# print(type(t1))
# t1.append(20)
# print(t1)
######SET
# set={ }
# print(set)
# print(type(set))
set1=set()
print(set1)
print(type(set1))
set2={2,2,3,4,5,5,6,6,7,7,7}
print(set2)
print(type(set2))
#####
s1={1,2,3,4}
s2={1,2,5,6,7}
print(s1|s2)
print(s1&s2)
print(s2-s1)
s3={"dhanu",23,8.0,"AI&DS","Ture"}
s4={"chinnu",23,8.0,"AI&DS","False"}
print(s3|s4)
print(s3&s4)
print(s3-s4)
####dictionary
student_details={
    "name":"dhanusree",
    "roll no":23,
    "age":20,
    "college":"svc"
}
print(student_details)
student_details["name"]="Gurrappa DhanuSree"
student_details["college"]="SRET"
print(student_details)
