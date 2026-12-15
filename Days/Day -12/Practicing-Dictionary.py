# - [ ] Create a student dictionary
# - [ ] Access values
# - [ ] Add a new value
# - [ ] Update a value
# - [ ] Delete a value
# - [ ] Loop through keys and values
# - [ ] Find whether a key exists

# - [ ] Create a student dictionary
student_dictionary = {"name":"Menaga", "age":22,"subjects":["Web Development","Cloud","DBMS","M1"],"Dept":"CSE"}
# print(student_dictionary)

# #OP
# {'name': 'Menaga', 'age': 22, 'subjects': ['Web Development', 'Cloud', 'DBMS', 'M1'], 'Dept': 'CSE'}

# - [ ] Access values

# #Through for loops

# for i, j in student_dictionary.items():
#     print(i,j)

# # #OP
# # name Menaga
# # age 22
# # subjects ['Web Development', 'Cloud', 'DBMS', 'M1']
# # Dept CSE


#2. access using get method

# result = student_dictionary.get("subjects")
# print(result)
# # #Op
# # ['Web Development', 'Cloud', 'DBMS', 'M1']

# #displaying the keys alone

# for i in student_dictionary:
#     print(i)

# #OP
# # name
# # age
# # subjects
# # Dept

#Displaying values alone

# for i in student_dictionary.values():
#     print(i)

# #     #OP
# #     Menaga
# # 22
# # ['Web Development', 'Cloud', 'DBMS', 'M1']
# # CSE

# - [ ] Add a new value

student_dictionary["sem"] = "final"
# print(student_dictionary)

# # #OP
# # {'name': 'Menaga', 'age': 22, 'subjects': ['Web Development', 'Cloud', 'DBMS', 'M1'], 'Dept': 'CSE', 'sem': 'final'}

# - [ ] Update a value

student_dictionary.update({"sem":4})
# print(student_dictionary)


# # #OP
# # {'name': 'Menaga', 'age': 22, 'subjects': ['Web Development', 'Cloud', 'DBMS', 'M1'], 'Dept': 'CSE', 'sem': 4}


# - [ ] Delete a value

# del student_dictionary["age"]
# print(student_dictionary)
# # #OP
# {'name': 'Menaga', 'subjects': ['Web Development', 'Cloud', 'DBMS', 'M1'], 'Dept': 'CSE', 'sem': 4}

#Using POP
# res = student_dictionary.popitem()
# print(res)
# print(student_dictionary)


# # #OP
# # ('sem', 4)
# # {'name': 'Menaga', 'age': 22, 'subjects': ['Web Development', 'Cloud', 'DBMS', 'M1'], 'Dept': 'CSE'}


#Remove using pop()
# res = student_dictionary.pop("Dept")
# print(res)
# print(student_dictionary)

# #OP
# # CSE
# # {'name': 'Menaga', 'age': 22, 'subjects': ['Web Development', 'Cloud', 'DBMS', 'M1'], 'sem': 4}

# - [ ] Find whether a key exists

# if "sem" in student_dictionary:
#     print("Key present")
# else:
#     print("Key not present")

#     # #OP
#     # Key present