'''
# Store all scores in ONE list
scores = [85, 92, 78, 88, 95]

# Now we can access individual scores by index
print(f"First score: {scores[0]}")
print(f"Third score: {scores[2]}")
print(f"Last score: {scores[4]}")

# Creating different types of lists
fruits = ["apple", "banana", "cherry"]
numbers = [10, 20, 30, 40, 50]
prices = [19.99, 24.50, 15.00]

print(fruits)
print(numbers)
print(prices)

students = [
    ["Ali", 85, 92],
    ["Sara", 90, 88],
    ["Ahmad", 78, 82]
]

# Access the first student's data
print(students[0])  # ['Ali', 85, 92]

# Access Ali's name
print(students[0][0])  # Ali

# Access Sara's second score
print(students[1][2])  # 88
'''

numbers = [10, 20, 30]
print(numbers)  # [10, 20, 30]

numbers[1] = 25  # Change the second element
print(numbers)  # [10, 25, 30]