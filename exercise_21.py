num=int(input("enter a number"))
sum=0
while True:
    if(num>0):
        sum+=num
        num=int(input("enter a number"))
    else:
        break
print(sum)