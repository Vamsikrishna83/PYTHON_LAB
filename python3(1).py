import numpy as np

# a) Get help on the add function
print("Help on np.add function:")
help(np.add)

# b) Test whether none of the elements of a given array is zero
arr = np.array([1, 2, 3, 4, 5])
print("\nArray:", arr)
print("None of the elements is zero:", np.all(arr != 0))

# c) Element-wise comparisons of two arrays
a = np.array([1, 2, 3, 4, 5])
b = np.array([2, 2, 3, 1, 5])

print("\nArray A:", a)
print("Array B:", b)
print("Greater:", np.greater(a, b))
print("Greater_equal:", np.greater_equal(a, b))
print("Less:", np.less(a, b))
print("Less_equal:", np.less_equal(a, b))
print("Equal:", np.equal(a, b))
print("Allclose (tolerance check):", np.allclose(a, b, atol=1))

# Using zeros, ones, linspace, tolist
zeros_arr = np.zeros((2, 3))
ones_arr = np.ones((2, 3))
lin_arr = np.linspace(0, 10, 5)  # 5 equally spaced numbers between 0 and 10

print("\nZeros array:\n", zeros_arr)
print("Ones array:\n", ones_arr)
print("Linspace array:", lin_arr)
print("List from array:", lin_arr.tolist())
