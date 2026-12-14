import numpy as np

array = np.arange(1, 21).reshape(2, 2, 5)

# the boolean indexing
# any dimention array will convert into 1D array

result1 = array[(array > 10) & (array < 20)]
result2 = array[(array > 5) | (array < 10)]
print(result1)
print(result2)

# using the where
result3 = np.where(array > 10, array, 0)
print(result3)
