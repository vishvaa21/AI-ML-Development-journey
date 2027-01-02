# Day 2 - DSA: Array Traversal
# Topic: Basic Array Operations using Loops

numbers = [12, 45, 23, 67, 34, 89, 10]


# 1. Count numbers greater than 30

count = 0

for num in numbers:
    if num > 30:
        count += 1

print("Numbers greater than 30:", count)


# 2. Calculate the sum of even numbers

even_sum = 0

for num in numbers:
    if num % 2 == 0:
        even_sum += num

print("Sum of even numbers:", even_sum)


# 3. Find the largest element

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest number:", largest)


# Time Complexity: O(n)
# Space Complexity: O(1) for each operation
