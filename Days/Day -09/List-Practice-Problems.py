# 🛠️ 3. Practice Programs
# Complete:
# - [ ] Create and print a list
# - [ ] Access elements using positive indexing
# - [ ] Access elements using negative indexing
# - [ ] Slice a list
# - [ ] Update list elements
# - [ ] Add elements using append()
# - [ ] Add elements using insert()
# - [ ] Combine lists using extend()
# - [ ] Remove elements
# - [ ] Sort a list
# - [ ] Reverse a list
# - [ ] Find largest number
# - [ ] Find smallest number
# - [ ] Find sum of numbers
# - [ ] Search for an element
# - [ ] Count occurrences



#CODE

# # - [ 1 ] Create and print a list
# mylist = [2,'Menaga',56,'Listing elements',"Largest",88]
# print(mylist)

# # #OP
# # [2, 'Menaga', 56, 'Listing elements', 'Largest', 88]

# # - [ 2 ] Access elements using positive indexing

# mylist = [2,'Menaga',56,'Listing elements',"Largest",88]
# print(mylist[3])
# print(mylist[0])

# #OP
# # Listing elements
# # 2



# # - [ 3 ] Access elements using negative indexing
# mylist = [2,'Menaga',56,'Listing elements',"Largest",88]
# print(mylist[-4])
# res = mylist[-1]
# print(res)

# # #OP
# # 56
# # 88

# # - [4 ] Update list elements

# mylist = [2,'Menaga',56,'Listing elements',"Largest",88]

# mylist[4]='Smallest'
# print(mylist)

# # #OP
# # [2, 'Menaga', 56, 'Listing elements', 'Smallest', 88]


# - [ 5 ] Add elements using append()


# mylist = [2,'Menaga',56,'Listing elements',"Largest",88]
# mylist.append(123)
# print(mylist)


# # #OP
# # [2, 'Menaga', 56, 'Listing elements', 'Largest', 88, 123]



# # - [6 ] Combine lists using extend()

# mylist = [2,'Menaga',56,'Listing elements',"Largest",88]
# mylist.extend([123,"Stars","Sky",9.89])
# print(mylist)

# # #OP
# # [2, 'Menaga', 56, 'Listing elements', 'Largest', 88, 123, 'Stars', 'Sky', 9.89]


# - [ 7 ] Add elements using insert()
# mylist = [2,'Menaga',56,'Listing elements',"Largest",88]
# mylist.insert(2,"Karthiga")
# print(mylist)


# # #OP
# # [2, 'Menaga', 'Karthiga', 56, 'Listing elements', 'Largest', 88]

# - [ 8 ] Remove elements

#Using Remove Function
#on the remove function, we have to give the value which we need to remove from the list
# mylist = [2,'Menaga',56,'Listing elements',"Largest",88]
# res = mylist.remove(2)
# print(res)
# print(mylist)

# # #OP
# # ['Menaga', 56, 'Listing elements', 'Largest', 88]


#Using pop function
#pop funciton deletes the last element in the list aslo we can specify the particular index

# mylist = [2,'Menaga',56,'Listing elements',"Largest",88]
# res = mylist.pop(2)
# print(mylist)


# # #OP
# # [2, 'Menaga', 'Listing elements', 'Largest', 88]

# - [ 9 ] Slice a list

# mylist = [2,'Menaga',56,'Listing elements',"Largest",88]
# # mylist2 = mylist[2::]
# #Copying List 
# mylist2 = mylist[::]
# print(mylist2)

# #OP
# [2, 'Menaga', 56, 'Listing elements', 'Largest', 88]

# - [10 ] Reverse a list
# mylist = [2,'Menaga',56,'Listing elements',"Largest",88]
# mylist2 = mylist[::-1]
# print(f"Original List : {mylist}")
# print(f"Reversed List : {mylist2}")


# #OP
# Original List : [2, 'Menaga', 56, 'Listing elements', 'Largest', 88]
# Reversed List : [88, 'Largest', 'Listing elements', 56, 'Menaga', 2]