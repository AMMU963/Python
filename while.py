"""
while
inorder to execute the block of staements unitl a guven confiton is false
syntax:
while condition:
    statements
else:
    statements
else statement is execued when while loop is unterminated if the while is succcesfully 
executed without any break(to show while loop executed without any)
-->
"""

l=int(input("enter how may times you want ot repaeat the looop:"))
count=0
while count<l:
    print("you are selected")
    count+=1
    if count==2:
        break
else:
    print("exit from while loop")