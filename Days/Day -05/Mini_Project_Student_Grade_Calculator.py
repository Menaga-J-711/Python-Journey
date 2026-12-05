# # 🎓 Student Grade Calculator
# # Now combine everything you've learned so far:
# # input()
# # variables
# # type conversion
# # operators
# # conditions


# # 90–100 → A
# # 75–89  → B
# # 60–74  → C
# # 50–59  → D
# # Below 50 → F

# # Your program should ask:
# # Enter student name:
# # Enter marks:

# # Then produce something like:
# # ========================
# #       RESULT
# # ========================      

# # Student : Momuti
# # Marks   : 82
# # Grade   : B
# # Status  : PASS

# # ========================


# #Code


# stdu_name = input("Enter Name :")
# stu_mark = int(input("Enter Mark :"))

# #Declaring Grade
# if(stu_mark >=90):
#     grade = "A"
# elif(stu_mark>=80):
#     grade ="B"
# elif (stu_mark >= 70):
#     grade ="C"
# elif(stu_mark>=60):
#     grade = "D"
# elif(stu_mark>=50):
#     grade = "E"
# else:
#     grade ="F"


# #Declaring Status
# if(grade == "A" or grade == "B" or grade == "C" or grade == "D" or grade == "E"  ):
#     status = "Pass"
# else:
#     status = "Fail"

# #Displaying Result

# print()
# print("-------Student Grade--------")
# print("Student name : ", stdu_name)
# print("Mark :", stu_mark)
# print("Grade : ",grade)
# print("Status :", status)




# #Output


# # Enter Name :Menaga
# # Enter Mark :90

# # -------Student Grade--------
# # Student name :  Menaga
# # Mark : 90
# # Grade :  A
# # Status : Pass


# # Enter Name :lachu
# # Enter Mark :49

# # -------Student Grade--------
# # Student name :  lachu
# # Mark : 49
# # Grade :  F
# # Status : Fail