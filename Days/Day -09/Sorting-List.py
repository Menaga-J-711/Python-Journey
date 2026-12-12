# # - [ ] Sort a list

# limit = int(input("Enter number of elements in a list : "))
# number =0
# mylist=[]
# while number <limit:
#     num= int(input("Enter Element for list :"))
#     mylist.insert(number,num)
#     number+=1



# print("Before sorting:", mylist)

# # 2. Repeat the pass 'n' times
# for pass_num in range(limit):
    
#     # 3. Stop at (n - 1) so 'j + 1' never goes out of range
#     for j in range(limit - 1):
        
#         # Compare two side-by-side numbers
#         if mylist[j] > mylist[j + 1]:
#             # Swap them using a temp variable
#             temp = mylist[j]
#             mylist[j] = mylist[j + 1]
#             mylist[j + 1] = temp

# print("After sorting: ", mylist)

# #OP
# # Enter number of elements in a list : 5
# # Enter Element for list :39
# # Enter Element for list :69
# # Enter Element for list :28
# # Enter Element for list :57
# # Enter Element for list :19
# # Before sorting: [39, 69, 28, 57, 19]
# # After sorting:  [19, 28, 39, 57, 69]




# #this is also the working code with different logic , but not recommended

# # print()
# # for i in range(limit):
# #     for j in range(limit):
# #         print (f"i= {i}")
# #         print(f"j={j}")
# #         if(mylist[j]>mylist[i]):
# #             temp = mylist[i]
# #             mylist[i] = mylist[j]
# #             mylist[j] = temp
            
# #         print(f"List Displaying for each iteration {mylist}")

# # print()        
# # print(f"Sorted Final List {mylist}")

    
