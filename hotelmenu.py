#Define the menu of the restaurant
menu = {
    'Pizza':40,
    'Burger':50,
    'Pasta':60,
    'Salad':70,
    'coffee':80,
}

#greet the customer
print("Welcome to Prabhat Restro!")
print("Pizza - Rs40")
print("Burger - Rs50")
print("Pasta - Rs60")
print("Salad - Rs70")
print("coffee - Rs80")

order_total = 0

item_1 = input("Enter the name of the item you want to order = ")
if item_1 in menu:
    order_total += menu[item_1]
    print(f"Your item {item_1} has been added to your order")


else:
    print(f"Ordered item {item_1} is not available yet!")

another_order = input("Do you want to order another item? (yes/no) ")
if another_order == "yes":
    item_2 = input("Enter the name of the item you want to order = ")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"item {item_2} has been added to your order")

    else:
        print(f"Ordered item {item_2} is not available yet!")

        print(f"the total amount of items to pay is Rs{order_total}")

