# # - [ ] Find largest number


# limit = int(input("Enter number of elements in a list : "))

# mylist=[]

# #Using forloop to get elements from the user

# for i in range(limit):
#     num = int(input(f"Enter element {i+1} : "))
#     mylist.append(num)

# print(f"Given List : {mylist}")

# #Finding Largest Element in the given list
# largest =0
# for i in range(limit-1):
    
#     if(mylist[i]>mylist[i+1] and mylist[i]>largest):
#         largest = mylist[i]
#     elif(mylist[i+1]>largest):
#         largest = mylist[i+1]

#     # print(largest)

# print(f"Largest Element in the given list : {largest}")

# # #OP

# # Enter number of elements in a list : 6
# # Enter element 1 : 20
# # Enter element 2 : 30
# # Enter element 3 : 89
# # Enter element 4 : 45
# # Enter element 5 : 16
# # Enter element 6 : 25
# # Given List : [20, 30, 89, 45, 16, 25]
# # Largest Element in the given list : 89