string="dhanusree"#single quotes
print(string)
string="""sree 
     rama
     engineering"""#triple quotes
print(string)
NickName="dhanusree" #Replacing string
print(NickName)
print(type(NickName))
N1=NickName.replace("dhanusree","Chinnu")
print(N1)
print(type(N1))
print(id(NickName))#checking memoryallocation or id
print(id(N1))
print(NickName.upper())#changing int0 uppercase letter by using "upper"
print(N1.upper())
print(NickName.lower())#changing into lowercase letter by using "lower"
print(N1.lower())
N2=NickName.title()#title(stored in variables as "N2 and N3",In string we can't change directly so we use methods or tech to change that should be store in new variables or in a print function)
N3=N1.title()
print(N2)
print(N3)
Name="  DhanuSree  "
print(Name)
print(Name.lstrip())#leftstrip
print(Name.rstrip())#rightstrip
print(Name.strip())#strip(same as input)
