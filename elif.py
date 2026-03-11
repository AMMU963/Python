"""
elif is used when we need to check multiple conditions

"""

height=int(input("enter youe height:"))
if height>=3:
    print("you can ride")
    age=int(input("enter your age:"))
    if age<12:
        print("pay 12rs")
    elif age<18:
        print("pay 18rs")
    elif age<20:
        print("pay 20rs")
    else:
        print("pay 50 rs")
else:
    print("you cannot ride")
print("bye")