a=int(input("enter a number? "))
b=int(input("enter a number? "))
print(a,b)
c=a 
a=b 
b=c 
print(a,b)

a=int(input("enter a number? "))
b=int(input("enter a number? "))
print(a,b)
a,b=b,a  #one line code to swap to numbers
print(a,b)
