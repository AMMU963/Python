"""
this include if inside if
if cond_1:
    if cond_2:
        st
    else:
        st
else:
    st
 #indentation is must 

 or

 if cond_1:
        st
else:
    if cond_2:
        st
    else:
        st

"""

height=int(input("enter your height:"))
if height>=3:
    print("you can ride")
    age=int(input("enter your age:"))
    if age<=18:
        print("you should pay 250")
    else:
        print("you should pay 500")
else:
    print("you cannot ride")
print("thanks")

 

