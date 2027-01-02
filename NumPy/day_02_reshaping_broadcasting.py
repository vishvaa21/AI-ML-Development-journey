import numpy as np

# Day 2 - NumPy Practice
# Topics: Reshaping, Flattening, Array Operations and Broadcasting


# 1. Reshaping arrays

arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])

reshaped = arr.reshape(3, 4)
print("3 x 4 Array:")
print(reshaped)

# Automatic dimension calculation
auto_reshaped = arr.reshape(2, -1)
print("\n2 Rows using -1:")
print(auto_reshaped)


# 2. Flatten and Ravel

flat = reshaped.flatten()
print("\nFlatten:")
print(flat)

ravelled = reshaped.ravel()
print("\nRavel:")
print(ravelled)

# Flatten creates an independent copy.
# Ravel usually returns a view when possible.


# 3. Array Arithmetic

a = np.array([10, 20, 30])
b = np.array([2, 4, 5])

print("\nAddition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Square:", a ** 2)


# 4. Broadcasting

prices = np.array([500, 1000, 1500])

increased_prices = prices + 200
discounted_prices = prices * 0.90

print("\nIncreased Prices:", increased_prices)
print("Discounted Prices:", discounted_prices)

# Broadcasting between different array shapes

x = np.array([[1],
              [2],
              [3]])

y = np.array([10, 20])

result = x + y

print("\nBroadcasting Result:")
print(result)
print("Result Shape:", result.shape)


# 5. Aggregation

total = np.sum(prices)

print("\nTotal Price:", total)
