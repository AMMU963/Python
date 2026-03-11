"""
summteric_difference-->
uncommon elemnts on both sets
(we cannot apply for multiple sets)

"""

set1={1,2,3,4}
set2={4,5,6,7}
set3={1,3,4,5}
print(set1.symmetric_difference(set2))
#print(set1.symmetric_difference(set2,set3)) gives error not for multiple sets

#operator for symmetric_difference
print(set1 ^ set2 ^ set3)
#after completion diffeence b/w first two result will become the left openradb  for ^
#print(set1 ^ (1,2,3))

#symmetric_difference_update
set2.symmetric_difference_update(set1)
print(set2)
set2.symmetric_difference_update((1,2,3))
print(set2)

set1 ^= set2
print(set1)

