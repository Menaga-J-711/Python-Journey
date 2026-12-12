# # - [ ] Find smallest number


# limit = int(input("Enter number of elements in a list : "))

# mylist=[]

# #Using forloop to get elements from the user

# for i in range(limit):
#     num = int(input(f"Enter element {i+1} : "))
#     mylist.append(num)

# print(f"Given List : {mylist}")

# #Finding Smallest Element in the given list
# smallest = mylist[0]

# for i in mylist:
#     print(f"i= {i},Current_Smallest = {smallest}")
#     if i <smallest:
#         smallest = i

# print(f" The Smallest value from the given value  is {smallest}")


# #OP

# # Enter number of elements in a list : 6
# # Enter element 1 : 89
# # Enter element 2 : 38
# # Enter element 3 : 46
# # Enter element 4 : 18
# # Enter element 5 : 40
# # Enter element 6 : 33
# # Given List : [89, 38, 46, 18, 40, 33]
# # i= 89,Current_Smallest = 89
# # i= 38,Current_Smallest = 89
# # i= 46,Current_Smallest = 38
# # i= 18,Current_Smallest = 38
# # i= 40,Current_Smallest = 18
# # i= 33,Current_Smallest = 18
# #  The Smallest value from the given value  is 18