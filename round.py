"""
round is the in built function is used to roung off the decimal places
syntax:
round(num u want to round off ,no.of digits u wan to round off to=default is int)
"""
print(round(21.5))  #nearest to even integer
print(round(22.5))
print(round(21.33332))
print(round(21.33332,3))
print(round(7))   #returns int only
print(round(7,0))
print(round(7,2))  #will not effect the value 
print(round(7.61))  #decimal i above 5 and the nearest eve int is 8
print(round(7.6661,0))  #it return float value
print(round(11.5))
print(round(12.5))  #nearest even int
print(round(674,2)) #if we provide the no of digits in +ve and 0 wont effect the value
print(round(674,-1))   #670
print(round(674,-2))   #700
print(round(674,-3))   #1000
print(round(674,-4))   #0
print(round(674,-5))   #0
print(round(674,5))    #674
"""
round(value,no of digits in negative)
this will efect the value 
-->when the no of digits ii greater then  the no.of digits in value it return 0
-->if same all places 0 and before zero one 

"""
print(round(665,-1))
print(round(675,-1))
print(round(-1.5))
print(round(167.802,-1)) #return float value
print(round(1212,-2))