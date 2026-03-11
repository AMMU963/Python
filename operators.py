"""
arithematic operator(basic mathematical operation)
+-add
--sub
*-prod
**-exp
/-div
//-floor div

"""
print(2+3)
print(3-2)
print(3/2) 
print(3//2)
print(2*3)
print(2**3)

"""
logical operators
used to combine many conditions together
and -all conditions must be true
or -any one should be true
not -reverse the result
they also return the boolean expresion

"""
print(2==2 and 2<3)  #both are true so true
c=True
print(not(c))

"""
assingment operator
= -assign
+= sum and equal
-= sub and equal
*= prod and equal
**= exp and equal
/=  div and equal
//=

"""
a=2
a+=5
#they cannot return but it modify originl variable value
print(a)

"""
comparision operators
== 
!=
<=
>=
they will return boolean expresion

"""
print(2==2)
print(4<3)
a=5
print((a+1)==6)

age = 20
if age>=18 and age<65:
    print("eligible")

# we can write his as 
if 18<= age <65:
    print("eligiblr")
"""

Bitwise operators
works on binary numbers
& and
| or
^ xor
~ not(compliment)
<< left shift
>> right shift

"""

"""
identity operator
this will compare  the address not the value
is
not is 

"""
a=5
b=5
print(id(a))  #address are same for both variables
print(id(b))
print(a is b)

"""
in python if we store the same value in two diffferent variables then it will reuse 

"""
"""
membership operator
in 
not in

"""
a='vikhitha'
print('h' in a)









