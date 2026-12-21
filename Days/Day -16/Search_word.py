# #Searching particular word on the file content

# search_word = input("Enter word to search : ")

# with open(r"D:\Python_Journey_Project\Python-Journey\Days\Day -16\textFile_sample.txt","r") as demo:
#      lines = demo.readlines()

# total_lines = len(lines)
# total_words = 0
# line_number =1
# found =False
# for line in lines:
#      words = line.split()
#      total_words += len(words)
#      if search_word in line.lower():
#           found = True
#           print(f"The word found in line number {line_number}")
#      line_number +=1


# if found == False:
#     print("Word Not found")


# #     #OP
# #     Enter word to search : squad
# # The word found in line number 5
# # The word found in line number 6
# # The word found in line number 7
# # The word found in line number 8

# # Enter word to search : hello
# # The word found in line number 5
# # The word found in line number 6
# # The word found in line number 7
# # The word found in line number 8