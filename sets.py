"""
sets:used to store multiple values under 1 name and mixed data type are allowed
-->enclosed in {}
-->no duplicates are allowed
-->unordered so unindexed so not subsciptable
-->unchagable but can extend or add
-->heterogeneous
"""

s1={1,2,3,4,True,'vicky'}  
print(type(s1))
print(s1)

s2={1,2,2,3,4,4,4,5}
print(s2)  #2,4 are included only 1 time

#for creating empty set we should use constructor
s3={}
s4=set()
print(type(s3))  #dict
print(type(s4))


#add 
set1={1,2,3,'True',1,10,10,10}
set1.add(90)  #90 is added
print(set1)
print(len(set1))  #without duplicates it will return 

#remove
set1.remove(10)
print(set1)  #if 10 not found it throws an errror

#discard
set1.discard(10)
print(set1)

#clear
set1.clear()
print(set1)


#completely delete set
del set1

set1={1,2,3}
set1.pop()  #after 3 times poping it showa error for 4rth time
print(set1)

#we can add tuple but we cannot add list
set1.add((5,6,7))
print(set1)

#set1.add([10,90]) unhashable type: 'list'(they are mutable)


