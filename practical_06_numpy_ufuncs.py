# Python code to demonstrate trigonometric function

import numpy as np

# create an array of angles
angles = np.array([0, 30, 45, 60, 90, 180])

# conversion of degree into radians
# using deg2rad function
radians = np.deg2rad(angles)

# sine of angles
print('Sine of angles in the array:')
sine_value = np.sin(radians)
print(np.sin(radians))

# inverse sine of sine values
print('Inverse Sine of sine values:')
print(np.rad2deg(np.arcsin(sine_value)))

# hyperbolic sine of angles
print('Sine hyperbolic of angles in the array:')
sinh_value = np.sinh(radians)
print(np.sinh(radians))

# inverse sine hyperbolic
print('Inverse Sine hyperbolic:')
print(np.sinh(sinh_value))

# hypot function demonstration
base = 4
height = 3
print('hypotenuse of right triangle is:')
print(np.hypot(base, height))



import numpy as np
first_array = np.array([1, 3, 5, 7])
second_array = np.array([2, 4, 6, 8])
# using the add() function
result2 = np.add(first_array, second_array)
print("Using the add() function:",result2)




import numpy as np

# Creating two arrays
first_array = np.array([10, 20, 30, 40])
second_array = np.array([2, 4, 5, 8])

# Using the add() function
result = np.add(first_array, second_array)
print("Addition:", result)

# Using the subtract() function
result = np.subtract(first_array, second_array)
print("Subtraction:", result)

# Using the multiply() function
result = np.multiply(first_array, second_array)
print("Multiplication:", result)

# Using the divide() function
result = np.divide(first_array, second_array)
print("Division:", result)

# Using the logaddexp() function
result = np.logaddexp(first_array, second_array)
print("Logaddexp:", result)

# Using the logaddexp2() function
result = np.logaddexp2(first_array, second_array)
print("Logaddexp2:", result)

# Using the true_divide() function
result = np.true_divide(first_array, second_array)
print("True Division:", result)

# Using the floor_divide() function
result = np.floor_divide(first_array, second_array)
print("Floor Division:", result)

# Using the negative() function
result = np.negative(first_array)
print("Negative:", result)

# Using the power() function
result = np.power(first_array, second_array)
print("Power:", result)

# Using the remainder() function
result = np.remainder(first_array, second_array)
print("Remainder:", result)

# Using the mod() function
result = np.mod(first_array, second_array)
print("Mod:", result)

# Using the fmod() function
result = np.fmod(first_array, second_array)
print("Fmod:", result)

# Using the absolute() function
negative_array = np.array([-10, -20, 30, -40])
result = np.absolute(negative_array)
print("Absolute:", result)

# Using the rint() function
decimal_array = np.array([1.2, 2.7, 3.5, 4.9])
result = np.rint(decimal_array)
print("Rint:", result)

# Using the sign() function
sign_array = np.array([-10, 0, 20])
result = np.sign(sign_array)
print("Sign:", result)

# Using the conj() function
complex_array = np.array([1 + 2j, 3 + 4j])
result = np.conj(complex_array)
print("Conjugate:", result)

# Using the exp() function
small_array = np.array([1, 2, 3])
result = np.exp(small_array)
print("Exponential:", result)

# Using the exp2() function
result = np.exp2(small_array)
print("Exp2:", result)

# Using the log() function
result = np.log(first_array)
print("Natural Log:", result)

# Using the log2() function
result = np.log2(first_array)
print("Log Base 2:", result)

# Using the log10() function
result = np.log10(first_array)
print("Log Base 10:", result)

# Using the expm1() function
result = np.expm1(small_array)
print("Expm1:", result)

# Using the log1p() function
result = np.log1p(small_array)
print("Log1p:", result)

# Using the sqrt() function
result = np.sqrt(first_array)
print("Square Root:", result)

# Using the square() function
result = np.square(first_array)
print("Square:", result)

# Using the reciprocal() function
result = np.reciprocal(first_array)
print("Reciprocal:", result)

# Using the ones_like() function
result = np.ones_like(first_array)
print("Ones Like:", result)




# Python code demonstrate statistical function
import numpy as np

# construct a weight array
weight = np.array([50.7, 52.5, 50, 58, 55.63, 73.25, 49.5, 45])

# minimum and maximum
print('Minimum and maximum weight of the students: ')
print(np.amin(weight), np.amax(weight))

# range of weight i.e. max weight-min weight
print('Range of the weight of the students: ')
print(np.ptp(weight))

# percentile
print('Weight below which 70 % student fall: ')
print(np.percentile(weight, 70))

# mean
print('Mean weight of the students: ')
print(np.mean(weight))

# median
print('Median weight of the students: ')
print(np.median(weight))

# standard deviation
print('Standard deviation of weight of the students: ')
print(np.std(weight))

# variance
print('Variance of weight of the students: ')
print(np.var(weight))

# average
print('Average weight of the students: ')
print(np.average(weight))




# Python code to demonstrate bitwise-function
import numpy as np

# construct an array of even and odd numbers
even = np.array([0, 2, 4, 6, 8, 16, 32])
odd = np.array([1, 3, 5, 7, 9, 17, 33])

# bitwise_and
print('bitwise_and of two arrays: ')
print(np.bitwise_and(even, odd))

# bitwise_or
print('bitwise_or of two arrays: ')
print(np.bitwise_or(even, odd))

# bitwise_xor
print('bitwise_xor of two arrays: ')
print(np.bitwise_xor(even, odd))

# invert or not
print('inversion of even no. array: ')
print(np.invert(even))

# left_shift
print('left_shift of even no. array: ')
print(np.left_shift(even, 1))

# right_shift
print('right_shift of even no. array: ')
print(np.right_shift(even, 1))



# Import math library
import math

# Round a number upward to its nearest integer
print(math.ceil(1.4))
print(math.ceil(5.3))
print(math.ceil(-5.3))
print(math.ceil(22.6))
print(math.ceil(10.0))

# Import math library
import math

# Round numbers down to the nearest integer
print(math.floor(0.6))
print(math.floor(1.4))
print(math.floor(5.3))
print(math.floor(-5.3))
print(math.floor(22.6))
print(math.floor(10.0))

# Import math Library
import math

# Return the sine of different values
print (math.sin(0.00))
print (math.sin(-1.23))
print (math.sin(10))
print (math.sin(math.pi))
print (math.sin(math.pi/2))

# Import math Library
import math

# Return the square root of different numbers
print (math.sqrt(9))
print (math.sqrt(25))
print (math.sqrt(16))
