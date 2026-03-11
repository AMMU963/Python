"""
checking whether the year is leap year or not

"""
#using nested if else
year=int(input("enter the year: "))
if year%4==0:
    if year%100==0:
        if year%400==0:
            print(f"{year} is a leap year")
        else:
            print(f"{year} not a leap year")
    else:
        print(f"{year} is a leap year")    #....
else:
    print(f"{year} not a leap year")



#using logical operators and if else 
year=int(input("enter the year:"))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 ==0):
    print(f"{year} leap year")
else:
    print(f"{year} not a leap year")