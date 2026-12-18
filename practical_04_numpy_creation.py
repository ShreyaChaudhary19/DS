import numpy as np
#Creates an array from 0 up to (but not including) 10

np.arange(10)

#Creates numbers from 2 up to 10,(start, stop, dtype)

np.arange(2,10,dtype=float)

#Creates numbers starting from 2(start, stop, dtype)increasing by 0.1, and stopping before 3

np.arange(2,3,0.1)

#Creates 6 equally spaced numbers(start, stop, num) ,between 1 and 4, including both 1 and 4

np.linspace(1,4,6)

#Creates an array containing(rows, columns)

np.indices((3,3))

#Creates a NumPy array from a Python list or tuple.
import numpy as np
marks = np.array([75, 82, 90, 68, 88])
print(marks)


# Creates an array containing zeros.
a = np.zeros(5)
print(a)

# For a 2D array:
a = np.zeros((2, 3))
print(a)

# Creates an array containing ones.
a = np.ones((2, 3))
print(a)

#Creates an array containing the same specified value.
a = np.full((2, 3), 7)
print(a)

#Similar to Python's range().
a = np.arange(1, 11)
print(a)

#With a step:
a = np.arange(0, 20, 5)
print(a)

#Creates a specified number of equally spaced values.
a = np.linspace(0, 10, 5)
print(a)

#Creates an identity matrix.
a = np.eye(3)
print(a)

#Searching and sorting function

arr = np.array([5, 2, 8, 1, 9, 3])

# Sorts the array in ascending order

print(np.sort(arr))

#Returns the indices that would sort the array.

print(np.argsort(arr))

#Returns the index of the largest element.

print(np.argmax(arr))

#Returns the index of the smallest element.

print(np.argmin(arr))

#Finds the indices where a condition is true

print(np.where(arr == 2))

print(np.where(arr > 5))

#Returns the unique elements, removing duplicates.

print(np.unique(arr))

arr = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print(arr)

#changes the shape of an array

print(np.reshape(arr, (1, 9)))

print(np.reshape(arr, (9, 1)))

#converts a multidimensional array into a 1-D array

print(arr.flatten())

#converts an array into 1-D

print(np.ravel(arr))

#transpose an array

print(np.transpose(arr))

#joins array

a =np.array([
    [1,2,3],
    [4,5,6]
])

b = np.array([
    [7,8,9],
    [10,11,12]
])

print(np.concatenate((a,b)))

#Vertical Stack

print(np.vstack((a, b)))

#Horizontal Stack

print(np.hstack((a, b)))
