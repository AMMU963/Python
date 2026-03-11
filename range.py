"""
range is a function that is used to generete a sequence of numbers
SYNTAX:
    range(starting num,ending num(excluded),step(default 1))
    range(start,stop,step)
"""

l = list(range(0,10))  #10 excluded
print(l)

for i in range(0,10,2):
    print(i)

#negative step(reverse the ordder)
for i in range(10,0,-1):  #10 to decrement by 1
    print(i)

for i in range(0,10,-1):   #no output 
    print(i)


#revrsing a lsit
for i  in range(len(l)-1,-1,-1):
    print(i)

for i in range(0,5):
    if(i in range(2,5)):  #member ship operator use to check whethet it is in te sequence or not
        print("yes")
   