"""
if condition:   #indentation is ust when u what the statements that should print the if condition
    statements
else:
    statements

"""

height=int(input("enter your height:"))
"""
if height>3:
    print("token required")
    print("you can board metro")
else:
    print("no token required")
    """

result = "token required " if height>3 else "no token required"
print(result)

#result2 = (height>3)? "token requird" : "not required"
#this is a ternary in c c++ java but not in python 
if height>7:            #false
    print("height is greater than 7")  
print("out of if bolck")   #this will print