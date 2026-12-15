# 5. Count Occurrences of Elements
# What to do:
# Given a list, count how many times each value appears.

# Sample Input:
# [10, 20, 10, 30, 20, 10, 40]

# # Expected Output:
# # 10 → 3 times
# # 20 → 2 times
# # 30 → 1 time
# # 40 → 1 time

# list1 = [10, 20, 10, 30, 20, 10, 40]

# count ={}

# for number in list1:
#     if number  in count:
#         count[number] += 1
#     else:
#         count[number] =1
# print()

# print("----------Count Occurrences of Elements-------")
# print(count)

# print()
# print("Displaying neatly")

# print()
# for number,occurance in count.items():
#     print(f"{number}  --> {occurance}")


# #OP
# # ----------Count Occurrences of Elements-------
# # {10: 3, 20: 2, 30: 1, 40: 1}

# # Displaying neatly

# # 10  --> 3
# # 20  --> 2
# # 30  --> 1
# # 40  --> 1