a=[1,2,3,4]
b=[5,6,7,a]
print(b)
print(b[3]) #a
print(b[3][0])  #1 in a
print(b[3][:])
print(b[3][0:1])

l = [1,2,3,4]
l.append((5,6,7))
print(l)
print(l[4])
print(l[4][1]) #either it may be tuple or whatever we can accessess

