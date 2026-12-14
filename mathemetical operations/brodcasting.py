import numpy as np

# 1. Scalar broadcasting
arr = np.array([1, 2, 3])
print("Scalar broadcasting:", arr + 10)

# 2. 1D to 2D broadcasting (row)
matrix = np.array([[1, 2, 3],
                   [4, 5, 6]])
row = np.array([10, 20, 30])
print("Row broadcasting:\n", matrix + row)

# 3. Column broadcasting (shape 2, 1)
col = np.array([[100], [200]])
print("Column broadcasting:\n", matrix + col)

# 4. (1, 2) and (2, 1) both stretch to (2, 2)
a = np.array([[1, 2]])
b = np.array([[10], [20]])
print("(1,2) + (2,1):\n", a + b)