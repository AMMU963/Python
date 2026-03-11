print("First program")

print("""first ppogram 
  iam here to be very happy
  and learn python
""")


print("======Formating the output======")

name = "kukatpally"
print(f"hie i am from {name}")
print("hie i am from {}".format(name))
print("hie i am from {0} {1}".format("kukatpally",10))
print("hie i am from "+name)
print("Vikhitha","Ammu","Karthik",sep="-")  #between it will add pace
print("Vikhitha",end=" ")  #wont go to nextLine
print("Karthik")
print("karthik","Vikhitha",sep="\n")

l = list((1,2,3,4))
print(l)

for i in l:
    print(i,end=" ")

for i in l:
    print(i)

print()
print("======Escape Sequences=====")
print("My name is 'Vikhitha'")  #single double quote equals no prbs
print("My name is \"Vikhitha\"")   #\' \" \n \\   \ this is the escape character


# string concate
print("python "+"programing")