# ASSIGNMENT-04: NUMPY ARRAY CREATION AND FUNCTIONS
# Objective: Use Python data structures, intrinsic NumPy objects,
# and random functions to create and work with NumPy arrays.
#
# Software Requirement: Python with NumPy package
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
# Parameters: start, stop, dtype
print("\n2. np.arange(2, 10, dtype=float)")
print(np.arange(2, 10, dtype=float))


# Creates numbers starting from 2, increasing by 0.1,
# and stopping before 3.
print("\n3. np.arange(2, 3, 0.1)")
print(np.arange(2, 3, 0.1))


# Creates 6 equally spaced numbers between 1 and 4,
# including both the starting and ending values.
print("\n4. np.linspace(1, 4, 6)")
print(np.linspace(1, 4, 6))


# Creates an array of indices for the given shape (rows, columns).
print("\n5. np.indices((3, 3))")
print(np.indices((3, 3)))


# ---------------------------------------------------------
# 2. NUMPY ARRAY CREATION FUNCTIONS
# ---------------------------------------------------------

# Creates a NumPy array from a Python list or tuple.
print("\n6. np.array()")
marks = np.array([75, 82, 90, 68, 88])
print(marks)


# Creates a one-dimensional array containing zeros.
print("\n7. np.zeros(5)")
a = np.zeros(5)
print(a)


# Creates a two-dimensional array containing zeros.
print("\n8. np.zeros((2, 3))")
a = np.zeros((2, 3))
print(a)


# Creates a two-dimensional array containing ones.
print("\n9. np.ones((2, 3))")
a = np.ones((2, 3))
print(a)


# Creates an array containing the same specified value.
print("\n10. np.full((2, 3), 7)")
a = np.full((2, 3), 7)
print(a)


# Similar to Python's range().
print("\n11. np.arange(1, 11)")
a = np.arange(1, 11)
print(a)


# Creates values with a specified step.
print("\n12. np.arange(0, 20, 5)")
a = np.arange(0, 20, 5)
print(a)


# Creates a specified number of equally spaced values.
print("\n13. np.linspace(0, 10, 5)")
a = np.linspace(0, 10, 5)
print(a)


# Creates an identity matrix.
print("\n14. np.eye(3)")
a = np.eye(3)
print(a)


# ---------------------------------------------------------
# 3. ARRAY INSPECTION FUNCTIONS
# ---------------------------------------------------------

arr = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print("\n15. ARRAY INSPECTION")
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

arr = np.array([5, 2, 8, 1, 9, 3])

# Sorts the array in ascending order.
print("\n16. SORTED ARRAY")
print(np.sort(arr))

# Returns the indices that would sort the array.
print("\n17. SORTING INDICES")
print(np.argsort(arr))

# Returns the index of the largest element.
print("\n18. INDEX OF LARGEST ELEMENT")
print(np.argmax(arr))

# Returns the index of the smallest element.
print("\n19. INDEX OF SMALLEST ELEMENT")
print(np.argmin(arr))

# Finds the indices where a condition is true.
print("\n20. INDEX WHERE VALUE IS 2")
print(np.where(arr == 2))

print("\n21. INDICES WHERE VALUES ARE GREATER THAN 5")
print(np.where(arr > 5))

# Returns the unique elements, removing duplicates.
print("\n22. UNIQUE ELEMENTS")
print(np.unique(arr))


# ---------------------------------------------------------
# 5. ARRAY MANIPULATION FUNCTIONS
# ---------------------------------------------------------

arr = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print("\n23. ORIGINAL ARRAY")
print(arr)


# Changes the shape of an array into 1 row and 9 columns.
print("\n24. RESHAPE TO (1, 9)")
print(np.reshape(arr, (1, 9)))


# Changes the shape of an array into 9 rows and 1 column.
print("\n25. RESHAPE TO (9, 1)")
print(np.reshape(arr, (9, 1)))


# Converts a multidimensional array into a 1-D array.
print("\n26. FLATTEN")
print(arr.flatten())


# Converts an array into 1-D.
print("\n27. RAVEL")
print(np.ravel(arr))


# Transposes the rows and columns of an array.
print("\n28. TRANSPOSE")
print(np.transpose(arr))


# ---------------------------------------------------------
# 6. JOINING AND SPLITTING ARRAYS
# ---------------------------------------------------------

a = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

b = np.array([
    [7, 8, 9],
    [10, 11, 12]
])

# Joins arrays along an existing axis.
print("\n29. CONCATENATE")
print(np.concatenate((a, b)))


# Vertical Stack.
print("\n30. VERTICAL STACK")
print(np.vstack((a, b)))


# Horizontal Stack.
print("\n31. HORIZONTAL STACK")
print(np.hstack((a, b)))


# Splits an array into equal parts.
print("\n32. SPLIT")
split_array = np.arange(12)
print(np.split(split_array, 3))


# ---------------------------------------------------------
# 7. RANDOM NUMBER FUNCTIONS
# ---------------------------------------------------------

# Set the seed to make the random results reproducible.
np.random.seed(10)

# Random values between 0 and 1.
print("\n33. RANDOM VALUES (rand)")
print(np.random.rand(3))


# Random values from a standard normal distribution.
print("\n34. STANDARD NORMAL RANDOM VALUES (randn)")
print(np.random.randn(3))


# Random integers in the range 1 to 9.
print("\n35. RANDOM INTEGERS (randint)")
print(np.random.randint(1, 10, size=5))


# Random selection from the given array.
print("\n36. RANDOM CHOICE")
print(np.random.choice([10, 20, 30, 40, 50], size=3))
