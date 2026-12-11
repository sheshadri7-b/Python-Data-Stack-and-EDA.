import numpy as np

# 33. Create an array of 20 random integers
np.random.seed(42)
arr = np.random.randint(1, 101, 20)

print("Original Array:", arr)

# 34. Maximum and minimum
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))

# 35. Mean and median
print("Mean:", np.mean(arr))
print("Median:", np.median(arr))

# 36. Sort in ascending order
print("Sorted Array:", np.sort(arr))

# 37. Extract even numbers
print("Even Numbers:", arr[arr % 2 == 0])

# 38. Reshape into 4 x 5 matrix
matrix = arr.reshape(4, 5)
print("4 x 5 Matrix:\n", matrix)

# 39. Sum of each row and column
print("Row Sums:", np.sum(matrix, axis=1))
print("Column Sums:", np.sum(matrix, axis=0))