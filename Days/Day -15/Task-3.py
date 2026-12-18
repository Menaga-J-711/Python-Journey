# # 🔥 Coding Challenge 3 — Functions
# # Now we're going to test whether you can take the same fundamentals and organize them into a function.
# # 📊 Student Marks Analyzer
# # Write a program that:
# # 1. Takes marks of 5 subjects from the user.
# # 2. Stores them in a list.
# # 3. Creates a function:
# # def calculate_average(...):

# # 4. The function should calculate and return the average.
# # 5. In the main program:
# #    - Get the average.
# #    - If average ≥ 90 → A
# #    - If average ≥ 75 → B
# #    - If average ≥ 60 → C
# #    - Otherwise → D
# # 6. Display:
# # Marks: [85, 90, 78, 92, 88]
# # Average: 86.6
# # Grade: B



# #defining average function

# def average(mylist):
#     total =0
#     for mark in mylist:
#         total+=mark

#     avg = total/len(mylist)
#     return avg



# #calculating Grade

# def grade(avg):
#     if(avg>=90):
#         print(f"Grade: A")
#     elif(avg>=75):
#         print(f"Grade: B")
#     elif(avg>=60):
#         print(f"Grade: C")
#     else:
#         print(f"Grade: D")




# mark_list=[]
# #Getting marks
# for i in range(5):
#     n = int(input(f"Enter mark of subject {i+1}: "))
#     mark_list.append(n)

# avg =average(mark_list)

# #Display
# print(f"Marks :{mark_list}")

# print(f"Average :{avg}")
# grade(avg)





# # #OP
# # Enter mark of subject 1: 90
# # Enter mark of subject 2: 90
# # Enter mark of subject 3: 90
# # Enter mark of subject 4: 90
# # Enter mark of subject 5: 90
# # Marks :[90, 90, 90, 90, 90]
# # Average :90.0
# # Grade: A









# # #REVIEW
# # 🟡 One small improvement
# # Your grade() function prints the grade instead of returning it:
# # def grade(avg):    if avg >= 90:        print("Grade: A")

# # That's not wrong.

# # But if we want the function to behave more flexibly, we could do:
# # def grade(avg):    if avg >= 90:        return "A"    elif avg >= 75:        return "B"    elif avg >= 60:        return "C"    else:        return "D"

# # Then:
# # result = grade(avg)print(f"Grade: {result}")

# # Why?
# # Because average() calculates and returns a value, while grade() could also calculate and return a value.

# # But your current version is absolutely valid for the level you're testing. 👍