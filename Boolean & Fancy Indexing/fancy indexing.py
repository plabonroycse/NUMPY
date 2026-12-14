import numpy as np

array1 = np.arange(1, 21)
array2 = array1.reshape(4, 5)
array3 = array1.reshape(2, 2, 5)


# in fancy indexing we have to use the  [[]] brackets that indecates the fancy indexing
# fancy indexing for  1D array

result1 = array1[[0, 15, 12, 18, 19]]
print(result1)


# fancy indexing for 2D array
# it generally creates the index of (0,1) and (3,4)
# remember the concept always

result2 = array2[[0, 3], [1, 4]]
print(result2)

# fancy indexing for 3D array

result3 = array3[[0, 1], [0, 1], :]
print(result3)
