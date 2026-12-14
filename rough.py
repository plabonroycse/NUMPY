import numpy as np
array=np.array([
    [
        [14, 27, 35, 48, 52],
        [61, 73, 86, 92, 19]
    ],
    [
        [23, 41, 58, 67, 75],
        [84, 96, 11, 32, 49]
    ]
])
print(array)

print(np.argsort(array, axis=2))