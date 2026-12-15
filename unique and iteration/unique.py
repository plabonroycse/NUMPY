import numpy as np

array = np.array(
    [
        [10, 20, 30, 10, 20, 30],
        [40, 50, 60, 40, 50, 60],
        [10, 20, 30, 10, 20, 30],
        [40, 50, 60, 40, 50, 60],
    ]
)

# printing the unique values and the count of the same valus
#       return_counts=true
# THE unique values are printed in sorted form

unique, count = np.unique(array, return_counts=True)
print(f"the unique values are : {unique}")
print(f"the count of the same values :{count}")


# unique valus and the index of the unique values
#       return_index=true
# for the multidimantion arrays first flatten then index

unique1, index = np.unique(array, return_index=True)
print(f"the unique values : {unique1}")
print(f"the index of the unique values : {index}")

# using the return_counts=true and return_index=true
# numpy follows a sequence (  unique - index - count  )

unique2, index2, count2 = np.unique(array, return_counts=True, return_index=True)
print(f"the unique valus : {unique2}")
print(f"the count of the unique values : {count2}")
print(f"the index of the unoque values : {index2}")
