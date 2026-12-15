import numpy as np

# using the stack to connect the arrays
# it increases the dimansions of the arrays

array1 = np.arange(1, 21).reshape(4, 5)
array2 = np.arange(5, 25).reshape(4, 5)


# using the stack axis=0
array3 = np.stack((array1, array2), axis=0)
print(array3)

# using the stack axis=1
array4 = np.stack((array1, array2), axis=1)
print(array4)

# using stack axis=2
array5 = np.stack((array1, array2), axis=2)
print(array5)