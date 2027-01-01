import numpy as np

# Creating arrays
a = np.array([5, 10, 15, 20])
b = np.array([2, 4, 6, 8])

# Arithmetic operations
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)

# Array properties
print("Dimensions:", a.ndim)
print("Shape:", a.shape)
print("Size:", a.size)
print("Data type:", a.dtype)

# Discount calculation
prices = np.array([500, 1000, 1500, 2000])
discountprice = prices * 0.2
finalprice = prices - discountprice

print("Final prices:", finalprice)

"""
Learning Notes:
Tried array operations using different approaches
for better understanding.

Need to track and compare different approaches.

Even though ! its an good start for the day 1....
"""
