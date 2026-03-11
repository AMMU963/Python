"""
to calculate avg height from alist of heights
-->wihtout using in built functions
-->input from the user
-->output should be whole number

"""
h=input("enter the heights with comma seperator: ")
l=h.split(",")
print(type(l))
length=sum=0
l1=[]
for i in l:
    l1.append(int(i))

"""
for i in l:
    l[i]=int(l[i])
#this will give error becaise i is a str 

"""

for i in l1:
    sum+=i
    length=length+1
avg=sum/length
print("avg height is: ",round(avg))


