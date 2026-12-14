import numpy as np

array1 = np.arange(1, 21)
array2 = array1.reshape(4, 5)
array3 = array1.reshape(2, 2, 5)

# indexing for the 1D array
print(array1[5])

# indexing for the 2D array
print(array2[1, 2])
print(array2[1, 1])

# indexing for the 3D array
print(array3[0, 1, 2])
print(array3[1, 1, 1])

# slicing of the array1
print(array1[:])
print(array1[1:])
print(array1[5:17])
print(array1[:14])

# reversing the array
print(array1[::-1])

# slicing of array2
print(array2[1:3, 1:4])
print(array2[:3, 0:4])

# sliing of array3
print(array3[0:2, :, 0:4])
