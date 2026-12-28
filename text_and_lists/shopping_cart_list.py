##E_2-shopping cart list

num_of_items = int(input("Enter the number of items you want to buy: "))

for i in range(num_of_items):
    item_name = input(f"Enter the name of item {i+1}: ")
    item_quantity = float(input(f"Enter the quantity of {item_name}: "))
    item_price = float(input(f"Enter the price of 1 {item_name}: "))
    total_item_price = item_quantity * item_price

    if i == 0:
        total_price = total_item_price
    else:
        total_price += total_item_price

print("Shopping list:")
for i in range(num_of_items):
    print(f"Item {i+1}: {item_name}, Quantity: {item_quantity}, Price per item: {item_price}, Total itemprice: {total_item_price}")
    
print("The total price of the items in the shopping cart is:", total_price)
print("Thank you for shopping with us!")