#find out how many years weeks moths we have left if we live until 90 yrs old

age=int(input("enter your age:"))
years_left=90-age
months_left=years_left*12
weeks_left=months_left*4
days_left=years_left*365
print(f"years : {years_left},months : {months_left},weeks : {weeks_left},days : {days_left}") 