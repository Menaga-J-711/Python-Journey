# We'll practice combining what you've learned:
# - 🟢 Lists
# - 🟢 Tuples
# - 🟢 Sets
# - 🟢 Dictionaries
# - 🟢 Loops
# - 🟢 Conditions
# - 🟢 Functions

# Task-1
# . Find Duplicate Values in a List

# Sample Input:
# [10, 20, 30, 20, 40, 10, 50]

# Expected Output:
# Duplicate Values: 10, 20

mylist = [10, 20, 30, 20, 40, 10, 50,50,50]
mylist2=[]
dup_list=[]
for i in range(len(mylist)):
    if mylist[i] not in mylist2:
        mylist2.append(mylist[i])
    else:
        dup_list.append(mylist[i])


print()
print("----------Listing Duplicate Values---------")
print(f"Original List --->{mylist}")
print(f"List without duplicate elements \n{mylist2}")
print(f" Duplicate Elements on the given list \n{dup_list}")

# OUTPUT

# ----------Listing Duplicate Values---------
# Original List --->[10, 20, 30, 20, 40, 10, 50, 50, 50]
# List without duplicate elements 
# [10, 20, 30, 40, 50]
#  Duplicate Elements on the given list 
# [20, 10, 50, 50]