#add digits of a number


a=input("enter a number:")
digits=len(a)
sum=0
for i in a:
    sum+=int(i)  #type casting
print(sum)