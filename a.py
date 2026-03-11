a = 2
b = 2
print(id(a))
print(id(b))
print(a is b)
a = 2
b = a
print(a is b)
print(a == b)

c=0
for i in range(0,10,2):
    if(i%2==0 and i!=0):
        print(i)
        c+=1
else : print(f"we have {c} even numbers")