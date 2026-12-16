import numpy as np

array = np.random.randint(1, 21, (4, 5))

# saving the array
np.savetxt("arrat.csv", array, delimiter=",", fmt="%.2f")
print("Saved successfully")

# loading the data
data = np.loadtxt("array.csv", delimiter=",")
print(data)
