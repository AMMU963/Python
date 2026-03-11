"""
break:
-->is used to terminate the loop
continue
-->is used to skip the iteration of that particular condition
pass
-->not wanted to use we use pass

"""
print("break usage")
for i in range(5):
    print(i)
    if(i==3):
        break

print()
print("contnue usage")
for i in range(5):
    print(i)
    if(i==3):
        continue
    print("remaining loop")

print()
print("pass usage")
for i in range(5):
    print(i)
    if(i==3):
        pass