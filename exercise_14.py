"""
LOVE CLACULATOR


name_1=input("enter name:").lower()
name_2=input("enter the name:").lower()
key_1='true'
a=0
key_2='love'
b=0
for i,j in zip(name_1,name_2):  zip() ignores the extra letters in longer names, missing data.
    if i=='t' or j=='t':
        a+=1
    if i=='r' or j=='r':
        a+=1
    if i=="u" or j=='u':
        a+=1
    if i=='e' or j=='e':
        a+=1
    if j=="l" or i=='l':
        b+=1
    if j=='o' or i=='o':
        b+=1
    if j=='v' or i=='v': 
        b+=1
    if j=='e' or i=='e':
        b+=1
print(str(a)+str(b))

without using zp if i concate two names and using for loop 


#another way
name_1=input("enter your name:")
name_2=input("enter he/her name:")
combined_name=(name_1+name_2).lower()
t=combined_name.count('t')
r=combined_name.count('r')
u=combined_name.count('u')
e=combined_name.count('e')

true=t+r+u+e 

l=combined_name.count('l')
o=combined_name.count('o')
v=combined_name.count('v')
e=combined_name.count('e')

love=l+o+v+e

print(f"{true}{love}")

"""

#Most efficient way
name_1=input("enter your name: ")
name_2=input("enter his/her name: ")
combined_name=(name_1 + name_2).lower()

key_1 = 'true'
key_2 = 'love'

a = sum(combined_name.count(letter) for letter in key_1)
b = sum(combined_name.count(letter) for letter in key_2)

print(f"Your score is: {str(a)}{str(b)}")
