import numpy as np

array2 = np.arange(0, 20).reshape(4, 5)
array3 = np.arange(0, 20).reshape(2, 2, 5)


# ix indexing for 2D array
# in np.ix_ indexing al kinds of indexing is possible here
result2 = array2[np.ix_([0, 2, 3], [0, 2, 3])]
print(result2)


# ix indexing for 3D array
result3 = array3[np.ix_([0, 1], [1], [0, 1, 2])]
print(result3)
