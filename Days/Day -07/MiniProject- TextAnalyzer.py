# # 🛠️ 4. Mini Project — Text Analyzer

# # Ask the user for a sentence and display:
# # Enter a sentence: Python is easy to learn

# # Then produce:
# # Original text: Python is easy to learn
# # Number of characters: ...
# # Uppercase: PYTHON IS EASY TO LEARN
# # Lowercase: python is easy to learn
# # Number of spaces: ...
# # Number of vowels: ...
# # Reversed text: ...


# #Code

# inp_String = input("Enter a string : ")

# #Counting Vowels
# counting =0
# for i in inp_String:
#     if(i == 'a' or i == 'e' or i == 'i' or i == 'o'or i == 'u' ):
#         counting +=1


# print()
# print("----- TEXT ANALYZER --------")
# print(f"The Original String      : {inp_String}")
# print(f" Number of Characters    : {len(inp_String)}")
# print(f"Upper Case of the String : {inp_String.upper()}")
# print(f"Lower Case of the String : {inp_String.lower()}")
# print(f"REVERSED String          : {inp_String[::-1]}")
# print(f"Number of vowels         : {counting}")
# print(f"Number of Spaces         : {inp_String.count(" ")}")
# print()
# print("----- END ------")


# #OUTPUT

# # Enter a string : Python is Awesome Programming  Languages   

# # ----- TEXT ANALYZER --------
# # The Original String      : Python is Awesome Programming  Languages   
# #  Number of Characters    : 43
# # Upper Case of the String : PYTHON IS AWESOME PROGRAMMING  LANGUAGES   
# # Lower Case of the String : python is awesome programming  languages   
# # REVERSED String          :    segaugnaL  gnimmargorP emosewA si nohtyP
# # Number of vowels         : 12
# # Number of Spaces         : 8

