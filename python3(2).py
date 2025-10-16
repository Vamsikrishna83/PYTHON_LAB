import numpy as np

arr = np.array([1, 3, 5, 7, 9, 3, 5, 3])

# a) Extract numbers less and greater than a specified number
num = 5
less_than = arr[arr < num]
greater_than = arr[arr > num]

print("Array:", arr)
print("Numbers less than", num, ":", less_than)
print("Numbers greater than", num, ":", greater_than)

# b) Find indices of maximum and minimum numbers
matrix = np.array([[10, 20, 5],
                   [7, 25, 30],
                   [40, 15, 2]])

print("\nMatrix:\n", matrix)
print("Max value:", np.max(matrix))
print("Min value:", np.min(matrix))
print("Index of max value (flat):", np.argmax(matrix))
print("Index of min value (flat):", np.argmin(matrix))
print("Index of max value (axis=0):", np.argmax(matrix, axis=0))
print("Index of min value (axis=0):", np.argmin(matrix, axis=0))
print("Index of max value (axis=1):", np.argmax(matrix, axis=1))
print("Index of min value (axis=1):", np.argmin(matrix, axis=1))

# Extra: bincount, unique, repr, count
print("\nBincount (frequency of numbers):", np.bincount(arr))
print("Unique values:", np.unique(arr))
print("Repr of array:", repr(arr))
print("Count of 3 in array:", np.count_nonzero(arr == 3))
