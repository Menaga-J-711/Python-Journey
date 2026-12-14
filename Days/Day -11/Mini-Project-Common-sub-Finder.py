# 🛠️ 4. Mini Project — Common Subjects Finder using set
# Imagine two students have selected subjects.
# Student A:
# Python, Java, SQL, Linux

# Student B:
# Python, SQL, HTML, CSS

# Use sets to find:
# Common subjects:
# Python
# SQL

# Student A only:
# Java
# Linux

# Student B only:
# HTML
# CSS

# All subjects:
# Python
# Java
# SQL
# Linux
# HTML
# CSS 

student_1 ,student_2= input("Enter Name of Student A and B (Separate by space): ").split()
print()

myset_1 = {"Python", "Java", "SQL", "Linux"}
myset_2 ={"Python", "SQL", "HTML", "CSS"}

#Using sets to find the common subject of both students

common_sub = myset_1.intersection(myset_2)
print(f" The Common Subject btw {student_1} and {student_2} :\n {common_sub}")

# Student A only:
only_1 = myset_1.difference(myset_2)

print(f" The Subjects {student_1} taking alone :\n {only_1}")


# Student B only:

only_2 = myset_2.difference(myset_1)

print(f" The Subjects {student_2} taking alone :\n {only_2}")

# All subjects:

print("--------Listing All the Subjects ---------")
all_sub = myset_1.union(myset_2)
print("By as set:", all_sub)

#To list all those subject in one by one
#change the set into tuple and unpack into varialbes

mytuple =tuple(all_sub)
var1,var2,var3,var4,var5,var6 = mytuple
print(f"{var1}\n{var2}\n{var3}\n{var4}\n{var5}\n{var6}")


#OP
# Enter Name of Student A and B (Separate by space): mena dhuya

#  The Common Subject btw mena and dhuya :
#  {'SQL', 'Python'}
#  The Subjects mena taking alone :
#  {'Linux', 'Java'}
#  The Subjects dhuya taking alone :
#  {'CSS', 'HTML'}
# --------Listing All the Subjects ---------
# {'SQL', 'CSS', 'Linux', 'Java', 'Python', 'HTML'}
# SQL
# CSS
# Linux
# Java
# Python
# HTML