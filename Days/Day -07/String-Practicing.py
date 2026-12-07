# 🛠️ 2. Practice String Programs
# Complete these one by one:
# - [ ] Print each character of a string
# - [ ] Find length of a string
# - [ ] Reverse a string
# - [ ] Count vowels
# - [ ] Count a particular character
# - [ ] Convert string to uppercase
# - [ ] Convert string to lowercase
# - [ ] Remove extra spaces
# - [ ] Replace a word in a sentence
# - [ ] Check whether a string starts with a particular word
# - [ ] Check whether a string ends with a particular word
# - [ ] Check whether input contains only numbers
# - [ ] Check whether input contains only alphabets


#1.Print each character of a string

# str = "MenagaJ"
# for i in str:
#     print(i)
# print("Done")

# #OUTPUT
# M
# e
# n
# a
# g
# a
# J
# Done

# 2.Find length of a string

# print("Length of the string is ",len(str))

# #OUTPUT --->  Length of the string is  7


# 3.Reverse a string
# str2 ="".join(reversed(str))
# print(str2)

#OP --> JaganeM

# REVERSE USING STRING SLICING 
# str = input("Enter String: ")

# rev = str[::-1]
# print(rev)
#OP Enter String: menaga
# aganem

#3.Count vowels

# count =0
# for i in str:
#     if (i == 'a' or i == 'e' or i == 'i' or i == 'o' or i == 'u' ):
#         count +=1

# print(f"Vowel count in the given string is {count}")

#OUTPUT  --> Vowel count in the given string is 3

# 4.Count a particular character

# inp_str = input("Enter a string :")
# inp_ch = input("Enter a character to count from the given string :")
# counting = inp_str.count(inp_ch)
# print(f"The count character {inp_ch} in the String {inp_str} is {counting}")


#OP Enter a string :uhuhuyyy
# Enter a character to count from the given string :h
# The count character h in the String uhuhuyyy is 2

# - [ ] Convert string to uppercase
# - [ ] Convert string to lowercase

# inp_str = input("Enter a string :")
# inp_str1 = inp_str.upper()
# inp_str2 = inp_str.lower()
# print(f"The upper case of the given string is :{inp_str1}\nThe lower case of the given string is {inp_str2}")

#OP
# Enter a string :ThIs iS PyThooNN
# The upper case of the given string is :THIS IS PYTHOONN
# The lower case of the given string is this is pythoonn



# - [ ] Remove extra spaces

# inp_str = "     Heel   loo Pyhton    "

# rm_space = inp_str.strip()
# print(f" String before removing space {inp_str}\nThe string after removing the space {rm_space}")


# #OP
#  String before removing space      Heelloo Pyhton    
# The string after removing the space Heelloo Pyhton