"""
input--> is the in built function used to take input from the user
it always return the string
syntax:
input("prompt")
#prompt is optional
prompt-->it is used to give msg for the user before entering the input
eg:
name=input("enter a name:")
it will return the string
"""
name = input("enter what is ur name:")
print(name)
print(type(name))
print("hello "+"world "+input("enter the name"))  #first we need to enter input

name = input("enter your name ")
print("hey "+name+", how are you?")

print("hey "+input("enter your name ")+", how are you")
a= 10
print(a)

name = input("enter your name")
print(len(name))  #len(variable_name ) this is the function used to find length

#variables are the containers use to hold the values thy are mutable
a=1
b="vikhitha"
print(a+b)  #will thro type error at run time
print(len(b))