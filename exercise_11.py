"""
calculating bmi and saying whether over weight or underweight etc

bmi= weight/height ** 2

"""
weight=int(input("enter your weight in kgs : "))
height=float(input("enter your height in meters : "))
bmi=weight/(height**2)
BMI=round(bmi,1)
if bmi<18.5:
    print("your bmi is ",BMI," you are under weight.")
elif bmi<25:
    print("your bmi is ",BMI," you are normal weight.")
elif bmi<30:
    print("your bmi is ",BMI," you are overweight.")
elif bmi<35:
    print("your bmi is ",BMI," you are obese.")
else:
    print("your bmi is ",BMI," you are clinically obese.")
