# Grading Program By using Functions

# stu_name =''
# stu_dept =''
# stu_mark =0


# #Getting input from user 
# def user_input():
#     stu_name = input("Enter Student Name      :")
#     stu_dept = input("Enter Department        :")
#     stu_mark = int(input("Enter Student Mark  :"))
#     return stu_name,stu_dept,stu_mark


stu_name = input("Enter Student Name      :")
stu_dept = input("Enter Department        :")
stu_mark = int(input("Enter Student Mark  :"))

#Grade Calculator

def grade(mark):
    if(mark >=90):
        return 'A - Grade'
    elif(mark >=80):
        return 'B - Grade'
    elif(mark >=70):
        return 'C - Grade'
    elif(mark >=60):
        return 'D - Grade'
    elif(mark >=50):
        return 'E - Grade'
    elif(mark <50):
        return 'F - Grade'
    

#determing the status

def passOrfail(mark):
    if(mark<50):
        return ("Fail")
    else:
        return ("Pass")

#display function

def display(name,mark,dept,grade,passOrfail):
    print()
    print("----Student Grade Using Functions ----")
    print()
    print("Student Name         : ",name)
    print("Student Department   : ",dept)
    print("Student Mark         : ", mark)
    print("Grade                : ",grade)
    print("Status               : ",passOrfail)

# <----------------- End of Writing Funcitions ----------->

#Function Calls
grade_result = grade(stu_mark)
# user_input()
grade(stu_mark)
passOrfail_result = passOrfail(stu_mark)
display(stu_name,stu_mark,stu_dept,grade_result,passOrfail_result)