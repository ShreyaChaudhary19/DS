import numpy as np

rows = int(input("Enter number of rows: "))
columns = int(input("Enter number of columns: "))

arr = np.random.random((rows, columns))

print("Random array:")
print(arr)

print(arr[0][1])

arr = np.random.random((4, 3))

print(arr)

arr=np.arange(50)
#Slicing the array
arr_slice=slice(12,42,2)
print(arr[arr_slice])

print(arr[3:13])

print(arr[32:])#(start:end)

print(arr[:15])#(start:n-1)

s = "Hello, Python!"

print(s[0:5])#([start : end-1])

arr=np.array([[20,25,30,35],[40,50,60,70],[45,48,51,54]])
print(arr[0:2,0:2])#((take rows 0 and 1),(take columns 0 and 1),(number 2 is not included))

#Reshaping arrays
import numpy as np
arr = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
newarr=arr.reshape(4,3)#(Rows(4),columns(3))
print(newarr)

#1D to 3D
arr=np.array([1,2,3,4,5,6,7,8,9,10,11,12])
newarr=arr.reshape(2,3,2) #(Number of blocks(2), Rows(3), Columns(2))
print(newarr)

arr=np.array([1,2,3,4,5,6,7,8,9,10,11,12])
newarr=arr.reshape(2,2,-1)#(Number of blocks(2), Rows(2),NumPy calculates this(2 × 2 × ? = 12 so ?=3))
print(newarr)

arr=np.array([1,2,3,4,5,6,7,8])
newarr=arr.reshape(-1,2)#(rows (calculated by NumPy(which will be 4)),2 columns)
print(newarr)

arr=np.array([1,2,3,4,5,6,7,8,9,10,11,12])
newarr=arr.reshape(-1,2,2)#((no. of elements divided(which will be 3)),(rows),(column))
print(newarr)

#joins the array end to end
arr1=np.array([1,2,3])
arr2=np.array([4,5,6])
arr=np.concatenate((arr1,arr2))
print(arr)

a = np.array([1, 2])
b = np.array([3, 4])

# Stack vertically to create a 2D array
print(np.vstack((a, b)))

#Stack horizontally
print(np.hstack((a,b)))

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7])

# Split the array into 3 sub-arrays , it is used to get output in unequal parts
result = np.array_split(arr, 3)
print(result)

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6])

# Split the array into 3 equal sub-arrays
result = np.split(arr, 3)
print(result)