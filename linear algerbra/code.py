import numpy as np

np.random.seed(14)
array1 = np.random.randint(1, 21, (2, 2, 5))
print(array1)
array2 = np.arange(30, 50).reshape(2, 2, 5)
print(array2)


# distance between two points
v = np.array([2, 3])
norm = np.linalg.norm(v)
print(norm)

# inverse of an array
# it has to be an square array
square = np.random.randint(0, 16, (4, 4))
inverse = np.linalg.inv(square)
print(inverse)

# Determinant of an array
# square matrix
deteminant = np.linalg.det(square)
print(deteminant)

# matrix rank
#square matrix
rank=np.linalg.matrix_rank(square)
print(rank)

#eigenvalues and eigenvactors
#square matrix
eigenvalus, eigenvactors=np.linalg.eig(square)
print(f'the Eigenvalus {eigenvalus}')
print(f'the Eigen vacrotes : {eigenvactors}')