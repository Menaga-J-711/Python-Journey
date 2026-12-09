# # 🛠️ 4. Mini Project — Calculator Using Functions
# # Build a calculator where each operation has its own function.

# # Structure:
# # User Input
# #      ↓
# # Choose operation
# #      ↓
# # Function
# #  ┌─────────────┐
# #  │ add()       │
# #  │ subtract()  │
# #  │ multiply()  │
# #  │ divide()    │
# #  └─────────────┘
# #      ↓
# # Display result

# # For example:
# # Enter first number: 20
# # Enter second number: 5

# # 1. Add
# # 2. Subtract
# # 3. Multiply
# # 4. Divide

# # Enter choice: 1

# # Result: 25

# #--------------------------------


# #CODE



# def choice_display():
#     print()
#     print("----------Mini Calculator using Functions--------------")
#     print()
#     print("1. Addition\n2. Subraction\n3. Multiplication\n4. Division")
#     print()

# def add():
#     n1 = int(input("Enter First number :"))
#     n2 = int(input("Enter Second number :"))
#     return n1+n2
    
    
# def sub():
#     n1 = int(input("Enter First number :"))
#     n2 = int(input("Enter Second number :"))
#     return n1-n2

# def multiply():
#     n1 = int(input("Enter First number :"))
#     n2 = int(input("Enter Second number :"))
#     return n1*n2


# def divide():
#     n1 = int(input("Enter First number :"))
#     n2 = int(input("Enter Second number :"))
#     return n1 / n2



# def calculator(number):
#     match number:
#         case 1:
#             print("----This is addition----")
#             result=add()
#             print(" Result : ",result)
#         case 2:
#             print("----This is Subraction----")
#             result=sub()
#             print(" Result : ",result)
#         case 3:
#             print("----This is Multiplication----")
#             result = multiply()
#             print(" Result : ",result)
#         case 4:
#             print("----This is Division----")
#             result = divide()
#             print(" Result : ",result)
            
            
# while True:    
#      choice_display()

#      ch=int(input("Enter number from above you want to calculate : "))
#      calculator(ch)
#      again = input("Do you want to use again ?(PRESS Y or N) ")
#      if( again =='Y' or again =='y'):
#          choice_display()
#          ch=int(input("Enter number from above you want to calculate : "))
#          calculator(ch)
#          again = input("Do you want to use again ?(PRESS Y or N) ")
         
#      else:
#          print("Thanks for using !!")
#          break
         
         


# #OP
# # ----------Mini Calculator using Functions--------------

# # 1. Addition
# # 2. Subraction
# # 3. Multiplication
# # 4. Division

# # Enter number from above you want to calculate : 3
# # ----This is Multiplication----
# # Enter First number :30
# # Enter Second number :3
# #  Result :  90
# # Do you want to use again ?(PRESS Y or N) y

# # ----------Mini Calculator using Functions--------------

# # 1. Addition
# # 2. Subraction
# # 3. Multiplication
# # 4. Division

# # Enter number from above you want to calculate : 40
# # Do you want to use again ?(PRESS Y or N) y

# # ----------Mini Calculator using Functions--------------

# # 1. Addition
# # 2. Subraction
# # 3. Multiplication
# # 4. Division

# # Enter number from above you want to calculate : 4
# # ----This is Division----
# # Enter First number :40
# # Enter Second number :5
# #  Result :  8.0
# # Do you want to use again ?(PRESS Y or N) n
# # Thanks for using !!