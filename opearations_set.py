"""
union -->all elements without duplicates
intersection-->commom items in both sets
difference-->
symmetric diiference-->othere tha common elements

"""
set1={'ram','jenny','shyam'}
set2={'jenny','jiya','akash'}
print(set1.union(set2))
#set2.union(set2)
print(set1)

#operator for union |
print(set1|set2)  #can be done for multiple also
set3={1,2,3}
print(set1|set2|set3)
print(set1.union(set2,set3))

#both behaviour is same but in union arguments can be of any data type
print(set1.union((10,20,30),set2))
#print(set1|(10,20),set2)  throws error |: 'set' and 'tuple'


#if we want to update the set
set1.update(['jeny','komali'])
print(set1)
print(set2)
set1.update(set2)
print(set1)

#operator for union update |=
s1={'ram','jenny','shyam'}
s2={'jenny','jiya','akash'}
s1 |= s2
print(s1)