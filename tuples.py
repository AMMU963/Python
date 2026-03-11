"""
tuples:it is also similar to list but it is immutable(increase the exhibtion spped of code)
duplicates are allowed
-->() by using this we create tuple 
-->constructor tuple()
"""

t1=(1,2,3,True,'HAPPY')
print(type(t1))

t2=(10)
print(type(t2))  #it will return int

t3=(10,)           #comma makes it tuple
print(type(t3)) 

#accesing ,slicing same as list 
print(t1[0:4])
print(t1[1])  #indexing always [] brackets
print(t1[-2])

#t1[0]=8 TypeError(not support item assignment)

print(len(t1))

#nesting 
t2=(3,4,t1)
print(t2)
print(len(t3))
print(t2[2])
print(t2[2][:])


#concatenating
t3=t1+t2 #this will create new tuple unlike nesting
print(t3)
print(len(t3))

t4=(1,2,3,4)
t5=(6,7,8)
t6=t4+t5    #new tuple
print(t6)
t7=(t4,t5)  #nested
print(t7)

tuple1=(1,2,3,'vicky',True)
#print(min(tuple1))   #type errror not supported between instances of 'str' and 'int

print(min(t4))

#converting list to tuple
l1=[1,2,3,4]
tuple2=tuple(l1)
print(tuple2)

#repeating
tuple3=(10,)
print(tuple3*5)  #(10, 10, 10, 10, 10)

#index
print(tuple2.index(2))

#couting
print(t6.count(1))  #it counts how many times i is occuring

print(t6)
 