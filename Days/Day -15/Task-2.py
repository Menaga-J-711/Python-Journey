# # 🟠 Coding Challenge 2 — Slightly harder
# # Now let's test lists + loops + conditions.
# # 🛒 Shopping Bill
# # Write a program that:
# # 1. Takes the prices of 5 items from the user.
# # 2. Stores them in a list.
# # 3. Calculates the total.
# # 4. If the total is ₹1000 or more, give a 10% discount.
# # 5. Otherwise, there is no discount.
# # 6. Print:
# #    - Original total
# #    - Discount
# #    - Final total
# # Example
# # Enter price: 200
# # Enter price: 150
# # Enter price: 300
# # Enter price: 250
# # Enter price: 200

# # Original Total: 1100
# # Discount: 110
# # Final Total: 990


# #CODE


# price_list =[]

# for i in range(5):
#     n = int(input(f"Enter Price of item {i+1}: "))
#     price_list.append(n)

# print(f"Price List :{price_list}")
# #Calculting the total

# total =0

# for price in price_list:
#     total += price

# #detecting discount reach
# discount =0
# if(total>=1000):
#     discount = total*(10/100)
#     final_total = total-discount
# else:
#     final_total = total

# print(f"Total:{total}\nDiscount:{discount}\nFinal Amount :{final_total}")


# # #OP

# # Enter Price of item 1: 350
# # Enter Price of item 2: 234
# # Enter Price of item 3: 123
# # Enter Price of item 4: 670
# # Enter Price of item 5: 34
# # Price List :[350, 234, 123, 670, 34]
# # Total:1411
# # Discount:141.1
# # Final Amount :1269.9


# # Enter Price of item 1: 12
# # Enter Price of item 2: 23
# # Enter Price of item 3: 45
# # Enter Price of item 4: 56
# # Enter Price of item 5: 67
# # Price List :[12, 23, 45, 56, 67]
# # Total:203
# # Discount:0
# # Final Amount :203