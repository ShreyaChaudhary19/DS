# ASSIGNMENT-03: NUMPY ARRAYS
# Objective: Use NumPy arrays for efficient storage and data operations.
# Software Requirement: Python with NumPy package

# Install NumPy before running this program, if it is not already installed:
# pip install numpy


# ---------------------------------------------------------
# EXAMPLE 1: Import NumPy using its full name
# ---------------------------------------------------------

import numpy

arr = numpy.array([1, 2, 3, 4, 5])
print("Example 1:")
print(arr)


# ---------------------------------------------------------
# EXAMPLE 2: Import NumPy using the alias np
# ---------------------------------------------------------

import numpy as np

arr = np.array([1, 2, 3, 4, 5])
print("\nExample 2:")
print(arr)


# ---------------------------------------------------------
# EXAMPLE 3: Create a NumPy ndarray object and check its type
# ---------------------------------------------------------

arr = np.array([1, 2, 3, 4, 5])
print("\nExample 3:")
print(arr)
print(type(arr))


# ---------------------------------------------------------
# EXAMPLE 4: Create a 0-D array with value 42
# ---------------------------------------------------------

arr = np.array(42)
print("\nExample 4:")
print(arr)


# ---------------------------------------------------------
# EXAMPLE 5: Create a 1-D array containing values 1, 2, 3, 4, 5
# ---------------------------------------------------------

arr = np.array([1, 2, 3, 4, 5])
print("\nExample 5:")
print(arr)


# ---------------------------------------------------------
# EXAMPLE 6: Create a 2-D array containing two 1-D arrays
# ---------------------------------------------------------

arr = np.array([[1, 2, 3], [4, 5, 6]])
print("\nExample 6:")
print(arr)


# ---------------------------------------------------------
# EXAMPLE 7: Check the number of dimensions of arrays
# ---------------------------------------------------------

a = np.array(42)
b = np.array([1, 2, 3, 4, 5])
c = np.array([[1, 2, 3], [4, 5, 6]])
d = np.array([
    [[1, 2, 3], [4, 5, 6]],
    [[1, 2, 3], [4, 5, 6]]
])

print("\nExample 7:")
print("Dimensions of a:", a.ndim)
print("Dimensions of b:", b.ndim)
print("Dimensions of c:", c.ndim)
print("Dimensions of d:", d.ndim)


# ---------------------------------------------------------
# EXAMPLE 8: Create a 3-D array with two 2-D arrays
# ---------------------------------------------------------

arr = np.array([
    [[1, 2, 3], [4, 5, 6]],
    [[1, 2, 3], [4, 5, 6]]
])

print("\nExample 8:")
print(arr)


# ---------------------------------------------------------
# EXAMPLE 9: Get the first element from a 1-D array
# ---------------------------------------------------------

arr = np.array([1, 2, 3, 4])
print("\nExample 9:")
print(arr[0])


# ---------------------------------------------------------
# EXAMPLE 10: Add the third and fourth elements of an array
# ---------------------------------------------------------

arr = np.array([1, 2, 3, 4])
print("\nExample 10:")
print(arr[2] + arr[3])


# ---------------------------------------------------------
# EXAMPLE 11: Access the first row, second column of a 2-D array
# ---------------------------------------------------------

arr = np.array([
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 10]
])

print("\nExample 11:")
print("2nd element on 1st row:", arr[0, 1])


# ---------------------------------------------------------
# EXAMPLE 12: Access the second row, fifth column of a 2-D array
# ---------------------------------------------------------

arr = np.array([
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 10]
])

print("\nExample 12:")
print("5th element on 2nd row:", arr[1, 4])


# ---------------------------------------------------------
# EXAMPLE 13: Access an element from a 3-D array
# Third element of the second array of the first array
# ---------------------------------------------------------

arr = np.array([
    [[1, 2, 3], [4, 5, 6]],
    [[7, 8, 9], [10, 11, 12]]
])

print("\nExample 13:")
print(arr[0, 1, 2])


# ---------------------------------------------------------
# EXAMPLE 14: Negative indexing
# Print the last element from the second dimension
# ---------------------------------------------------------

arr = np.array([
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 10]
])

print("\nExample 14:")
print("Last element from 2nd dim:", arr[1, -1])
