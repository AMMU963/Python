import random
"""
in oarticular range if we want to pick pseudo random number 

randint(a,b) #a b both included
randrange(a,b) #a included b not included
random() return floating pt no 0.0<=x> 1.0
uniform() return a float no. between the range u given
choice()
shuffle()

"""
a=random.randint(2,6)
print(a)    #including 6

b=random.randrange(2,6)
print(b) #excluding 6

c=random.random()  #0.0 equal to 1.0
print(c)


d=random.uniform(1,3)
print(d)

l=[1,2,3,4,5]
e=random.choice(l)
print(e)

#random.shuffle(l)
print(l1)

print(l)