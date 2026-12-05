# Project 3 — Countdown
# Input:
# Enter starting number: 10

# Output:
# 10
# 9
# 8
# 7
# ...
# 1


#CODE


num = int (input("Enter Number for Count Down : "))
print()
print("------------Count Down Started -----------")
print()
for i in range(num,0,-1):
    print(i)

print("Count Down Completed !!!")