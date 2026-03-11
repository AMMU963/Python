"""
if for is excuted without any break then else block will be executed

"""
l1=[1,2,3,4,5]
for i in l1:
    print(i)
else:
    print("else block executed")

for i in l1:
    print(i)
    if(i==3):
        break
else:
    print("not exevted")