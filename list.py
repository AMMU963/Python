"""
list is used to store many values of different types under one name 
-it is a sequence data type
->[] use subscripts for list
-->constructor list()
-->range
-->list comprehension
by using above four ways we can create a lst
-->it is mutable
-->ordered
-->allow duplicates
-->hetergenous
-->dynamical size

"""
l1=[1,2,3,'HAPPY',True,30.5,3+9j]
print(type(l1))

#accesing
print(l1[0])  #index start from zero

#slicing (start,stop(exclude),step (default 1))
print(l1[0:3])
print(l1[-1])

#appending
l1.append(3)
print(l1)    #adding the element at end
l1.append((1,2,3))  #multiple values will add at the end as tuple
print(l1)

#extend
l1.extend((1,2,3))  #multiple values at end
print(l1)

#insert(index,element)
l1.insert(0,5)
l1.insert(0,(1,2,3,4))  #same as tuple
print(l1)  

#changing
l1[0]=1
print(l1)  #delete the element at that index
l1[1:4]=[10,20,30]

#remove(element)
l1.remove(1)
print(l1)

#pop(index(default last indexed item)) it will return the popped element
popped=l1.pop(8)
print(popped)
print(l1)

#count(item)  it will return a value
print(l1.count(1)) #True also considered as 1

#clear
#l1.clear()
print(l1)

#delete()
print(l1)
del l1[0:2]  # range items 1 qand 2 deleted 
del l1[0]  #indexed item
print(l1)

#len of list
print(len(l1))

#sort
 # l1.sort() l1 is mixed list so it throw type error
print(l1)

#reverse  #modify the list
l1.reverse()
print(l1)

#index(item)
print(l1.index(3))

#copy()
l2=l1.copy()
print(l2)