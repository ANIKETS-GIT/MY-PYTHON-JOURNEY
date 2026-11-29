# 6. API Data Cleaner
# An API sends everything as strings: item_price = "499.99", item_qty = "4", in_stock = "1". 
# Convert them to proper types (float, int, bool), 
# calculate the total cost, and print the type of each variable using type() to prove the conversion worked

item_price = "499.99"
item_qty = "4"
in_stock = "1"

item_price = float(item_price)
item_qty = int(item_qty)
in_stock = bool(in_stock)

total_cost = item_price * item_qty
print("total_cost :",total_cost)

print("class_type :",type(item_price))
print("class_type :",type(item_qty))
print("class_type :",type(in_stock))

