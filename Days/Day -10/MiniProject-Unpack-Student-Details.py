# # 🛠️ Mini Project — Student Details
# # Store student information using a tuple:
# # Name
# # Age
# # Department
# # College
# # CGPA

# # Then unpack the tuple and display the details neatly.

# input_value = input("Enter Name,age,department,college, cgpa (Separate each by space ) :").split()
# #This prints the value as list but we need as tuple so , we can use Tuple(mapl(input)), on the input time or
# #converts the mytuple into tuple using tuple()
# print(input_value)
# mytuple = tuple(input_value)
# print(mytuple)


# #NOW unpacking the values

# name ,age,department,college,cgpa = mytuple


# #Displaying the values
# print()
# print("--------Un Packed Student Details-----------")

# print(f"Name    : {name}\nAge   : {age}\nDepartment    : {department}\nCollege    : {college}\nCGPA    : {cgpa}")
# print()

# # #OP
# # Enter Name,age,department,college, cgpa (Separate each by space ) :Menaga 22 CSE PSR 8.2                 
# # ['Menaga', '22', 'CSE', 'PSR', '8.2']
# # ('Menaga', '22', 'CSE', 'PSR', '8.2')

# # --------Un Packed Student Details-----------
# # Name    : Menaga
# # Age   : 22
# # Department    : CSE
# # College    : PSR
# # CGPA    : 8.2
