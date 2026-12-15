# # 3. Find Common Elements Between Two Lists
# # What to do:
# # Given two lists, find the values that are present in both lists.

# # Sample Input:
# # List 1: [10, 20, 30, 40, 50]
# # List 2: [30, 40, 50, 60, 70]

# # Expected Output:
# # Common Elements: 30, 40, 50

# list1=[10, 20, 30, 40, 50]
# list2=[30, 40, 50, 60, 70]



# #this code needs to fix
# # for i in range(len(list1)):
# #     for j in range(len(list2)):
# #         if(list1[i] in list2[j] ):
# #             common_list.append(list1[i])
# #         else:
# #             continue



# set1= set(list1)
# set2=set(list2)
# commons_set=set1.intersection(set2)
# commons_list =list(commons_set)
# print()
# print("---------Common On the given lists -----------")
# print()
# print(f"The given list \nList 1 :{list1}\nList 2 :{list2}\nCommon element among the list : {commons_list}")


# #OP
# # ---------Common On the given lists -----------

# # The given list 
# # List 1 :[10, 20, 30, 40, 50]
# # List 2 :[30, 40, 50, 60, 70]
# # Common element among the list : [40, 50, 30]