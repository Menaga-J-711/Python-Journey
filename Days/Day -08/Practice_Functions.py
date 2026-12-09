# 🛠️ 2. Practice Programs
# Complete these:
# - [ ] Function to print Hello
# - [ ] Function to greet a user
# - [ ] Function to add two numbers
# - [ ] Function to subtract two numbers
# - [ ] Function to calculate square
# - [ ] Function to calculate area of rectangle
# - [ ] Function to check even/odd
# - [ ] Function to check positive/negative
# - [ ] Function to find greatest of two numbers
# - [ ] Function to calculate simple interest
# - [ ] Function to calculate BMI
# - [ ] Function to reverse a string


# - [ 1 ] Function to print Hello


# #Defining Function
# def printing_hello():
#     print("Hello, Python !!")

# #Calling Funciton
# printing_hello()



# # - [ 2 ] Function to greet a user

# def greet(user):
#     print(f"Hello ,{user}\n 'Welcome to Python World' ")

# str = input("Enter User Name :")
# greet(str)

# #OP --> Enter User Name : Menaga
# # Hello , Menaga
# #  'Welcome to Python World' 



# # - [ 3 ] Function to add two numbers

# def add(num1, num2):
#     return num1+num2
# n1 = int(input("Enter number : "))
# n2 = int(input("Enter number : "))

# print("Added number : ",add(n1,n2))

# #OP -->Enter number : 1
# # Enter number : 2
# # Added number :  3




# - [ 4 ] Function to calculate square

# def square_calculation(a):
#     return a**2
# n1 = int(input("Enter number for square :"))
# result = square_calculation(n1)
# print(f"Calculated square value of {n1} is {result}")

# #OUTPUT
# # Enter number for square :5
# # Calculated square value of 5 is 25




# - [ 5 ] Function to check even/odd


# #Defining odd_even Funtion

# def odd_even(num):
#     if(num %2 !=0):
#         return "odd"
#     else:
#         return "even"


# num = int(input("Enter Number :"))
# result = odd_even(num)

# print(f"The number is {result}")

# #OP
# # Enter Number :7
# # The number is odd
# # Enter Number :4
# # The number is even


# # - [6 ] Function to reverse a string

# #defining rev_str function
# def rev_str(string1):
#     # reversed_str = string1[::-1]
#     # return reversed_str
#     return string1[::-1]


# str = input("Enter String :")
# print(f"The Reversed String : {rev_str(str)}")

# # #OP
# # Enter String :menaga 
# # The Reversed String : aganem