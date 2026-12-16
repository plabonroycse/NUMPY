import numpy as np

                #  generating random integer elements
np.random.seed(42)

# creating 1D array
array1 = np.random.randint(1, 21, 5)
print(array1)

# creating 2D array
array2 = np.random.randint(5, 25, (4, 5))
print(array2)

# generating 3D arrray
array3 = np.random.randint(10, 30, (2, 2, 5))
print(array3)

            # generating float elements

# it will create the elements between (0 - 1)
# we have to decler the soze only
array4 = np.random.rand(5)
print(array4)

array5 = np.random.rand(4, 5)
print(array5)


# selecting the elements from the array
# it can only select the elements from a 1D array
# so we have to flatten the multidimentional array

result = np.random.choice(array1)
print(result)

result2 = np.random.choice(array5.flatten())
print(result2)


# suffle the elements of any dimantional array
# it returns nothing so we have to print it directly
# it changes the main array
np.random.shuffle(array5)
print(array5)
