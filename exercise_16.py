"""
import random
names=input("enter everybodys name seperated by comma:")
names_list=names.split(",")
choice=random.choice(names_list)
if choice in names_list:
    print(f"{choice} will pay the bill")
"""

import random
import re   #regrex
names=input("enter everybodys name seperated by comma:")
names_list=names.split(",")  #for multiple ones we hvE TO USE re module 
names_l1 =re.split(r"[\s,|]+",names)
choice=random.randint(0,len(names_list)-1)

print(f"{names_list[choice]} will pay the bill")
#split function will itself return the list after splitting