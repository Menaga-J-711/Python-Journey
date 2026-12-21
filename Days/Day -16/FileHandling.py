#Reading the file

# sample_file =open(r"D:\Python_Journey_Project\Python-Journey\Days\Day -16\textFile_sample.txt")
# #To display the content of the opened file
# print(sample_file.read())

# #OP

# # This is the sample text file.this consist of the content for initiation.
# # Hi this is "Menaga".
# # welcome all. for this file.

# sample_file =open(r"D:\Python_Journey_Project\Python-Journey\Days\Day -16\textFile_sample.txt")
# #To display the content of the opened file
#this returns the first line ofthe content as string format
# print(sample_file.readline())

# # #OP
# # This is the sample text file.this consist of the content for initiation.



# sample_file =open(r"D:\Python_Journey_Project\Python-Journey\Days\Day -16\textFile_sample.txt")
# #To display the content of the opened file
# #Readlines  () returns the content as a list format
# print(sample_file.readlines())

# #OP
# ['This is the sample text file.this consist of the content for initiation.\n', 'Hi this is "Menaga".\n', 'welcome all. for this file.\n']


#Append ()

# sample_file =open(r"D:\Python_Journey_Project\Python-Journey\Days\Day -16\textFile_sample.txt","a")
# #To display the content of the opened file
# #Readlines  () returns the content as a list format
# sample_file.write("Appending the new content,Helloooo Squadd")
# sample_file.close()
# display_file = open(r"D:\Python_Journey_Project\Python-Journey\Days\Day -16\textFile_sample.txt")
# print(display_file.read())

# #OP
# This is the sample text file.this consist of the content for initiation.
# Hi this is "Menaga".
# welcome all. for this file.
# Appending the new content
#  Helloooo SquaddAppending the new content
#  Helloooo SquaddAppending the new content
#  Helloooo SquaddAppending the new content
#  Helloooo Squadd

# #Opening the file using with open

# with open(r"D:\Python_Journey_Project\Python-Journey\Days\Day -16\textFile_sample.txt","r")as demo:
#     print(demo.read())

# # OP

# This is the sample text file.this consist of the content for initiation.
# Hi this is "Menaga".
# welcome all. for this file.
# Appending the new content
#  Helloooo SquaddAppending the new content
#  Helloooo SquaddAppending the new content
#  Helloooo SquaddAppending the new content
#  Helloooo SquaddAppending the new content, Helloooo SquaddAppending the new content,Helloooo Squadd

#reading for specific index

# with open(r"D:\Python_Journey_Project\Python-Journey\Days\Day -16\textFile_sample.txt","r")as demo_file:
#     print(demo_file.read(25))

# #OP
# This is the sample text f