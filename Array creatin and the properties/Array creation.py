# Array creation
import numpy as np

arr1 = np.array([1, 2, 3, 4])
arr2 = np.zeros((2, 3))
arr3 = np.ones((2, 3))
arr4 = np.full((2, 3), 7)

arr5 = np.eye(4)

# goint to use this
arr6 = np.arange(1, 10)
print(f"array 1: {arr1}")
print()
print(f"array 2: {arr2}")
print()
print(f"array 3: {arr3}")
print()
print(f"array 4: {arr4}")
print()
print(f"array 5: {arr5}")
print()
print(f"the dimantion of the array is : {arr2.ndim}")
print(f"the shape of the array is :{arr2.shape}")
print(f"the size of the array is : {arr2.size}")
print(f"the data type of the array is : {arr3.dtype}")
print(f"the numbers of the elements is : {arr4.itemsize}")
