import numpy as np



#spliting the array into small arrays

#spliting 1D array
array= np.arange(1,21).reshape(4,5)
print(array)

#spliting the array axis=0
#similer to vsplit()
splited_array1=np.array_split(array, 4, axis=0)
print(splited_array1)

#spliting the array axis=1
#similer to hsplit()
splited_array2= np.array_split(array,5, axis=1)
print(splited_array2)

