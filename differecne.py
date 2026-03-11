"""
difference:
set1-set2 uncommon elements in set1

"""

set1={1,2,3}
set2={5,6,7,1,2}
print(set1.difference(set2))

#operator for]  difference 
print(set1 - set2)
print(set1.difference((3,4,5)))
#print(set1-(1,2,3,4)) throws an error

print(set1.difference(set2,(5,7,3)))

#update the set first 
set1.difference_update(set2)
print(set1)

#foperator for difference update
set2 -= set1
print(set2)

