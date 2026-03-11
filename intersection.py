set1={'ram','jenny','shyam'}
set2={'jenny','jiya','akash'}
print(set1.intersection(set2))  #common items
set3={'jenny','jiya','happy'}
print(set1.intersection(set2,set3))

#operator for intersection  & 
print(set1 & set2)
print(set1 & set2 & set3)

#both have same behaviour but intersection can be used for multiple data types
l1=[1,2,3]
#print(set1 & set2 & l1) throw error &: 'set' and 'list'
print(set1.intersection(set2,l1))

#intersection and update the set
#set you want to update_.intersection(arguments)
set1.intersection_update(set2)
set4=set2.copy()
print(set1)  #set 1 will be modified
print(set2) 
set4.intersection_update(set1)
print(set4)

#operator for intersection update &=
s1={1,2,3}
s2={3,4,5}
s1 &= s2
print(s1)