"""
set1 is super set of set2 if every element in set1 is in set2
"""
set1={1,2,3}
set2={1,2,3,4,5}
print(set2.issuperset(set1))
print(set2.issuperset((4,5)))

print(set2>=set1)  #operator
#print(set2>=(1,2,3))  erro