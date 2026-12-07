# Program 4 — Simple Username Validation
# Input:
# Enter username: Momuti123

# Check whether:
# - username length is at least 5
# - username contains only letters/numbers
# Output:
# Valid Username
print()
print("-------User Name Validation Program-------")
user = input("Enter Username : ")
length = len(user)
while True:
    if(length >=5 and user.isalnum()):
        print("Its a Valid User Name !!")
        break
    else:
        print("Invalid Username , Try Again.\n Atleast contain 5 Letters and numbers only !!")
        user = input("Enter Username : ")


#OUTPUT

# -------User Name Validation Program-------
# Enter Username : meenu7
# Its a Valid User Name !!


# -------User Name Validation Program-------
# Enter Username : meenu7@
# Invalid Username , Try Again.
#  Atleast contain 5 Letters and numbers only !!
# Enter Username : meenu4
# Its a Valid User Name !!