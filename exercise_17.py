a=input("enter a two digoit number whic contain only(0/1/2):")
matrix=[[1,1,1],
[1,1,1],
[1,1,1]]
print("before hiding")
print(matrix[0])
print(matrix[1])
print(matrix[2])
row=int(a[0])
column=int(a[1])
matrix[row][column]='x'
print("after hiding")
print(matrix[0])
print(matrix[1])
print(matrix[2])