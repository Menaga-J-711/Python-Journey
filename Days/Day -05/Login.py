# 🔐 Simple Login Check 

#code

username = input("Enter Username :")
password = int(input("Enter Password (only digits) :"))

admin = "menaga"
password_ad = 9090


if(username == admin and password == password_ad):
    print()
    print("-------Login Sucessfull-------")
    print("Login Successfully\n Welcom Admin,",admin)
else:
    print()
    print("-------Login Failed-------")
    print()
    print("Invalid Username or Password \n Admin Credentials only")