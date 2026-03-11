"""
choice=input("enter the pizza you want 'S' for small pizza or 'M' for medium pizza or 'L' for large pizza ")
if choice=='S' or choice=='s':
    bill=100
elif choice=='M' or choice=='m':
    bill=200
elif choice=='L' or choice=='l':
    bill=300
else:
    print("enter the right input")
pepperion =input("enter 'S' and 'M' for pepperion for small and large pizza:")
if pepperion=='S' or pepperion=='s':
    bill+=30
elif pepperion=='M' or pepperion=='m':
    bill+=50
cheese=input("do u eant extra cheese 'yes' / 'no")
if cheese=='yes' or cheese == 'YES':
    bill+=50

print("your final bill is ",bill)

"""

size = input("enter the size of pizza (S/L/M)").lower()
bill=0
if size=='s':
    bill+=100
elif size=='m':
    bill+=200
elif size=='l':
    bill+=300
else:
    print("enter the right size")

pepperoni=input("do u eant pepperoni(Y/N)").lower()
if pepperoni=='y':
    if size=='s':
        bill+=30
    elif size=='m':
        bill+=50

cheese=input("do u want cheeese (Y/S)").lower()
if cheese=='y':
    bill+=50
print("total bill is ",bill)