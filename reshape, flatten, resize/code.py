import numpy as np

array = np.arange(1, 21).reshape(4, 5)
print(array)

# important
# resizing the array
array1 = np.resize(array, (2, 3, 4))
print(array1)

# making any array into 1D array
array2 = array1.flatten()
print(array2)

# transposing the array
# columns into rorw and rows into columns
array3 = array1.T
print(array3)
