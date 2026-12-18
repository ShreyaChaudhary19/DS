# ASSIGNMENT-03: NUMPY ARRAYS
# Objective: Use NumPy arrays for efficient storage and data operations.
# Software Requirement: Python with NumPy package
#
# Install NumPy if required:
# pip install numpy


# ---------------------------------------------------------
# EXAMPLE 1: IMPORT NUMPY AND CREATE AN ARRAY
# ---------------------------------------------------------

import numpy

print("EXAMPLE 1: IMPORT NUMPY")
arr = numpy.array([1, 2, 3, 4, 5])
print(arr)


# ---------------------------------------------------------
# EXAMPLE 2: IMPORT NUMPY USING THE ALIAS np
# ---------------------------------------------------------

import numpy as np

print("\nEXAMPLE 2: NUMPY AS np")
arr = np.array([1, 2, 3, 4, 5])
print(arr)


# ---------------------------------------------------------
# EXAMPLE 3: CREATE A NUMPY ndarray OBJECT
# ---------------------------------------------------------

print("\nEXAMPLE 3: NUMPY ndarray OBJECT")
arr = np.array([1, 2, 3, 4, 5])
print(arr)
print(type(arr))


# ---------------------------------------------------------
# EXAMPLE 4: 0-D ARRAY
# A 0-D array is a scalar.
# ---------------------------------------------------------

print("\nEXAMPLE 4: 0-D ARRAY")
arr = np.array(42)
print(arr)


# ---------------------------------------------------------
# EXAMPLE 5: 1-D ARRAY
# ---------------------------------------------------------

print("\nEXAMPLE 5: 1-D ARRAY")
arr = np.array([1, 2, 3, 4, 5])
print(arr)


# ---------------------------------------------------------
# EXAMPLE 6: 2-D ARRAY
# A 2-D array contains two 1-D arrays.
# ---------------------------------------------------------

print("\nEXAMPLE 6: 2-D ARRAY")
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr)


# ---------------------------------------------------------
# EXAMPLE 7: CHECK NUMBER OF DIMENSIONS USING ndim
# ---------------------------------------------------------

print("\nEXAMPLE 7: CHECK NUMBER OF DIMENSIONS")

a = np.array(42)
b = np.array([1, 2, 3, 4, 5])
c = np.array([[1, 2, 3], [4, 5, 6]])
d = np.array([
    [[1, 2, 3], [4, 5, 6]],
    [[1, 2, 3], [4, 5, 6]]
])

print("Dimensions of a:", a.ndim)
print("Dimensions of b:", b.ndim)
print("Dimensions of c:", c.ndim)
print("Dimensions of d:", d.ndim)


# ---------------------------------------------------------
# EXAMPLE 8: CREATE A 3-D ARRAY
# ---------------------------------------------------------

print("\nEXAMPLE 8: 3-D ARRAY")

arr = np.array([
    [[1, 2, 3], [4, 5, 6]],
    [[1, 2, 3], [4, 5, 6]]
])

print(arr)


# ---------------------------------------------------------
# NUMPY ARRAY INDEXING
# 1. ACCESS 1-D ARRAY ELEMENTS
# Indexing starts from 0.
# ---------------------------------------------------------

# EXAMPLE 9: GET THE FIRST ELEMENT FROM A 1-D ARRAY

print("\nEXAMPLE 9: FIRST ELEMENT OF 1-D ARRAY")

arr = np.array([1, 2, 3, 4])
print(arr[0])


# EXAMPLE 10: ADD THE THIRD AND FOURTH ELEMENTS

print("\nEXAMPLE 10: ADD THIRD AND FOURTH ELEMENTS")

arr = np.array([1, 2, 3, 4])
print(arr[2] + arr[3])


# ---------------------------------------------------------
# 2. ACCESS 2-D ARRAYS
# Use row index and column index separated by a comma.
# ---------------------------------------------------------

# EXAMPLE 11: FIRST ROW, SECOND COLUMN

print("\nEXAMPLE 11: FIRST ROW, SECOND COLUMN")

arr = np.array([[1, 2, 3, 4, 5],
                [6, 7, 8, 9, 10]])

print("2nd element on 1st row: ", arr[0, 1])


# EXAMPLE 12: SECOND ROW, FIFTH COLUMN

print("\nEXAMPLE 12: SECOND ROW, FIFTH COLUMN")

arr = np.array([[1, 2, 3, 4, 5],
                [6, 7, 8, 9, 10]])

print("5th element on 2nd row: ", arr[1, 4])


# ---------------------------------------------------------
# 3. ACCESS 3-D ARRAYS
# ---------------------------------------------------------

# EXAMPLE 13: THIRD ELEMENT OF THE SECOND ARRAY
# OF THE FIRST ARRAY

print("\nEXAMPLE 13: ACCESS 3-D ARRAY")

arr = np.array([
    [[1, 2, 3], [4, 5, 6]],
    [[7, 8, 9], [10, 11, 12]]
])

print(arr[0, 1, 2])


# ---------------------------------------------------------
# 4. NEGATIVE INDEXING
# Negative indexing accesses elements from the end.
# ---------------------------------------------------------

# EXAMPLE 14: PRINT THE LAST ELEMENT FROM THE 2ND DIMENSION

print("\nEXAMPLE 14: NEGATIVE INDEXING")

arr = np.array([[1, 2, 3, 4, 5],
                [6, 7, 8, 9, 10]])

print("Last element from 2nd dim: ", arr[1, -1])
