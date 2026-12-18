# ASSIGNMENT-04: NUMPY ARRAY CREATION AND FUNCTIONS
# Objective: Use Python data structures, intrinsic NumPy objects,
# and random functions to create NumPy arrays.
#
# Software Requirement: Python 3.x with NumPy
# Install NumPy if required:
# pip install numpy

import numpy as np


# ---------------------------------------------------------
# 1. INTRINSIC NUMPY ARRAY CREATION
# ---------------------------------------------------------

# Creates an array from 0 up to (but not including) 10.
print("1. np.arange(10)")
print(np.arange(10))


# Creates numbers from 2 up to 10.
# Arguments: start, stop, dtype
print("\n2. np.arange(2, 10, dtype=float)")
print(np.arange(2, 10, dtype=float))


# Creates numbers starting from 2, increasing by 0.1,
# and stopping before 3.
# Arguments: start, stop, step
print("\n3. np.arange(2, 3, 0.1)")
print(np.arange(2, 3, 0.1))


# Creates 6 equally spaced numbers between 1 and 4,
# including both 1 and 4.
# Arguments: start, stop, number of values
print("\n4. np.linspace(1, 4, 6)")
print(np.linspace(1, 4, 6))


# Creates an array of indices with the given shape (rows, columns).
print("\n5. np.indices((3, 3))")
print(np.indices((3, 3)))


# ---------------------------------------------------------
# 2. ARRAY CREATION FUNCTIONS
# ---------------------------------------------------------

# Creates a NumPy array from a Python list or tuple.
print("\n6. np.array()")
marks = np.array([75, 82, 90, 68, 88])
print(marks)


# Creates an array containing zeros.
print("\n7. np.zeros()")
a = np.zeros(5)
print(a)

# Creates a 2-D array containing zeros.
a = np.zeros((2, 3))
print(a)


# Creates an array containing ones.
print("\n8. np.ones()")
a = np.ones((2, 3))
print(a)


# Creates an array containing the same specified value.
print("\n9. np.full()")
a = np.full((2, 3), 7)
print(a)


# Creates an uninitialized array of the given shape.
# The values may be arbitrary because memory is not initialized.
print("\n10. np.empty()")
a = np.empty((2, 3))
print(a)


# Similar to Python's range().
print("\n11. np.arange()")
a = np.arange(1, 11)
print(a)

# Creates values with a step.
a = np.arange(0, 20, 5)
print(a)


# Creates a specified number of equally spaced values.
print("\n12. np.linspace()")
a = np.linspace(0, 10, 5)
print(a)


# Creates an identity matrix.
print("\n13. np.eye()")
a = np.eye(3)
print(a)


# ---------------------------------------------------------
# 3. ARRAY INSPECTION FUNCTIONS
# ---------------------------------------------------------

print("\n14. ARRAY INSPECTION")

arr = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print("Array:")
print(arr)
print("Number of dimensions:", arr.ndim)
print("Shape:", arr.shape)
print("Number of elements:", arr.size)
print("Data type:", arr.dtype)
print("Size of each element in bytes:", arr.itemsize)


# ---------------------------------------------------------
# 4. SEARCHING AND SORTING FUNCTIONS
# ---------------------------------------------------------

print("\n15. SEARCHING AND SORTING")

arr = np.array([5, 2, 8, 1, 9, 3])

# Sorts the array in ascending order.
print("Sorted array:")
print(np.sort(arr))

# Returns the indices that would sort the array.
print("Sorting indices:")
print(np.argsort(arr))

# Returns the index of the largest element.
print("Index of maximum element:")
print(np.argmax(arr))

# Returns the index of the smallest element.
print("Index of minimum element:")
print(np.argmin(arr))

# Finds the indices where a condition is true.
print("Index where value equals 2:")
print(np.where(arr == 2))

print("Indices where values are greater than 5:")
print(np.where(arr > 5))

# Returns unique elements, removing duplicates.
print("Unique elements:")
print(np.unique(arr))


# ---------------------------------------------------------
# 5. ARRAY MANIPULATION FUNCTIONS
# ---------------------------------------------------------

print("\n16. ARRAY MANIPULATION")

arr = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print("Original array:")
print(arr)

# Changes the shape of an array.
print("Reshape to (1, 9):")
print(np.reshape(arr, (1, 9)))

print("Reshape to (9, 1):")
print(np.reshape(arr, (9, 1)))

# Converts a multidimensional array into a 1-D array.
print("Flatten:")
print(arr.flatten())

# Converts an array into 1-D.
print("Ravel:")
print(np.ravel(arr))

# Transposes an array (rows become columns and columns become rows).
print("Transpose:")
print(np.transpose(arr))


# ---------------------------------------------------------
# 6. JOINING ARRAYS
# ---------------------------------------------------------

print("\n17. JOINING ARRAYS")

a = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

b = np.array([
    [7, 8, 9],
    [10, 11, 12]
])

# Joins arrays along an existing axis.
print("Concatenate:")
print(np.concatenate((a, b)))

# Vertical Stack.
print("Vertical Stack:")
print(np.vstack((a, b)))

# Horizontal Stack.
print("Horizontal Stack:")
print(np.hstack((a, b)))


# ---------------------------------------------------------
# 7. RANDOM NUMBER FUNCTIONS
# ---------------------------------------------------------

print("\n18. RANDOM NUMBER FUNCTIONS")

# Sets the seed so the random sequence can be reproduced.
np.random.seed(42)

# Random values between 0 and 1.
print("Random values using rand():")
print(np.random.rand(3))

# Random values from a standard normal distribution.
print("Random values using randn():")
print(np.random.randn(3))

# Random integers.
# The upper limit (10) is excluded.
print("Random integers using randint():")
print(np.random.randint(1, 10, size=5))

# Random selection from a given array.
print("Random selection using choice():")
print(np.random.choice([10, 20, 30, 40, 50], size=3))
