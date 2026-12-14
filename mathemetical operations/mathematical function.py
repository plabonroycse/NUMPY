import numpy as np

array = np.arange(1, 21).reshape(2, 2, 5)
array1 = np.array([1, 2, 3.1, 4, 5])
array2 = np.array([2, 3.9, 4, 5.5, 6.4])

# Statistical Functions
maximum = np.max(array2)
minimum = np.min(array2)
mean = np.mean(array2)
median = np.median(array2)
standerd_daiation = np.std(array1)
variance = np.var(array2)
summation = np.sum(array1)
product = np.prod(array2)

print(maximum)
print(minimum)
print(mean)
print(median)
print(standerd_daiation)
print(variance)
print(summation)
print(product)

# Absolute &
# Sign Functions
absolute = np.abs(array1)

# Rounding Function
# #snp.round(x, decimals) = নির্দিষ্ট দশমিক ঘর পর্যন্ত রাউন্ড করা
# np.floor(x) = নিচের দিকে পূর্ণসংখ্যায় নামানো
# np.ceil(x) = উপরের দিকে পূর্ণসংখ্যায় তোলা
# np.trunc(x) = দশমিক অংশ বাদ দেওয়া
rounding = np.round(array1, 3)
flooring = np.floor(array2)
ceiling = np.ceil(array1)

print(rounding)
print(flooring)
print(ceiling)
trunc = np.trunc(array1)
print(trunc)

# Power & Root Functions
power = np.power(array1, array2)
print(power)

# using the axis
print(np.sum(array, axis=0))
print()
print(np.sum(array, axis=1))
print()
print(np.sum(array, axis=2))

# argmax() and argmax() to identify the position of the max and the min element
max_number = np.argmax(array)
min_number = np.argmin(array)

# argsort()

print(np.argsort(array, axis=2))
