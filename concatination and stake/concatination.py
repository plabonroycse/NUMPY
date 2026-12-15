import numpy as np

# concatination for 3D arrays
array1 = np.arange(1, 21).reshape(2, 2, 5)
array2 = np.arange(5, 25).reshape(2, 2, 5)

# concatinating the arrays axis 0
# also calld the vstack
array3 = np.concatenate((array1, array2), axis=0)
print(array3)


# concatinating the arrays axis 1
# also called the hstack
array4 = np.concatenate((array1, array2), axis=1)
print(array4)


# concatenating the arrays axis 2
# also called the dstack
array5 = np.concatenate((array1, array2), axis=2)
print(array5)
