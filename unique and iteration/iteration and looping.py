import numpy as np

array = np.arange(1, 21).reshape(2, 2, 5)

# printing all the elements of any array
#    np.nditer(   )

for i in np.nditer(array):
    print(i)
