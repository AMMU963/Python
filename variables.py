"""
variables-->are the containers used to store the value
no need to declare type of the variable cause python is dynamically typed
rules
-name should start with letters underscore
-it should contain nums,alpha and underscore
-no special chracters are use
-no white spaces are allowed
can follow
camelCase
PascalCase
snake_case

"""

a=10  #a is variable
print(a)
#1name #invalid 
#_name #valid
#name_1 #valid
#name 1 #invalid

name=input("enter a name?")
print(len(name))

a=5
b='vicky'
#print(a+b)  #type error


#mutliple assignment
a=b=c=1  #not a,b,c=1
print(a,b,c)
a,b,c=1,2,3
print(a,b,c)