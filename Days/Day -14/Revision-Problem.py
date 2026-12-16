# # 8. Create a List of Dictionaries
# # What to do:
# # Store information about multiple students. Each student should have their own dictionary, and all dictionaries should be stored together in a list.

# # Sample Input:
# # Student 1:
# # Name: Arun
# # Mark: 85

# # Student 2:
# # Name: Priya
# # Mark: 92

# # Student 3:
# # Name: Kumar
# # Mark: 76

# # Expected Output:
# # Arun  → 85
# # Priya → 92
# # Kumar → 76

# # Think of the structure as:
# # List
# #  ├── Student Dictionary
# #  ├── Student Dictionary
# #  └── Student Dictionary


##Here we using nested dictionary

# #Creating Dictionary for students

# student_dict ={"student_1":{"name":"Menaga","mark":89},
#                "student_2":{"name":"Arun","mark":90},
#                "student_3":{"name":"Pavi","mark":92}}

# #making a list of it
# student_list =[]
# student_list.append(student_dict)
# # print(student_list)

# print()
# print("----------Student and Marks----------")
# print()
# # If you want to keep your exact student_dict nested inside student_list, include [0] before every student key.
# # Because student_list only has one element—the student_dict you appended at index 0.


# print(f"{student_list[0]["student_1"]['name']}     ---->   {student_list[0]['student_1']['mark']}\n{student_list[0]["student_2"]['name']}    ----->  {student_list[0]["student_2"]['mark']}\n{student_list[0]["student_3"]['name']}    ----->  {student_list[0]["student_3"]['mark']}")


# # #OP
# # ----------Student and Marks----------

# # Menaga     ---->   89
# # Arun    ----->  90
# # Pavi    ----->  92