# # Challenge 1 — Easy
# # Write a Python program that:
# # 1. Takes 5 numbers from the user.
# # 2. Stores them in a list.
# # 3. Finds the sum of all numbers.
# # 4. Finds the largest number.
# # 5. Prints both.
# # Example
# # Enter number: 10
# # Enter number: 25
# # Enter number: 5
# # Enter number: 40
# # Enter number: 20

# # Sum: 100
# # Largest: 40

# list_1 =[]
# for i in range(5):
#     n = int(input("Enter number :"))
#     list_1.append(n)
# print(list_1)
#     #finding sum of all numbers in a list
# sum=0
# for num in list_1:
#     sum +=num

# #Finding largest num
# largest=0
# for num in list_1:
#     if(num>=largest):
#         largest = num

# #Displaying the result

# print(f"Sum:{sum}\nLargest:{largest}")


# # #OP

# # Enter number :8
# # Enter number :477
# # Enter number :879
# # Enter number :557
# # Enter number :993
# # [8, 477, 879, 557, 993]
# # Sum:2914
# # Largest:993


# #Review

# A few things I'd improve
# 1. Don't use sum as a variable name
# sum = 0

# sum() is already a Python built-in function.

# Better:
# total = 0

# This isn't breaking your current program, but it's a good habit.
# 2. Your largest-number logic has one limitation
# You wrote:
# largest = 0

# This works if all numbers are positive.

# But imagine the user enters:
# -10
# -20
# -5
# -30
# -15

# Your program would say:
# Largest: 0

# ❌ But 0 wasn't even entered.

# A better approach is to start with the first element of the list:
# largest = list_1[0]for num in list_1:    if num > largest:        largest = num

# Now it works with positive and negative numbers.