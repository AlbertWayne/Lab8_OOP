products = {
    "Laptop": {"price": 1000, "stock": 5},
    "Phone": {"price": 500, "stock": 10},
    "Headphones": {"price": 100, "stock": 20}
}

cart = {}

while True:
    print("\nAvailable Products:")
    for name, info in products.items():
        print(f"{name} - ${info['price']} (Stock: {info['stock']})")

    choice = input("\nOptions: [1] Add [2] Remove [3] View Cart [4] Checkout: ")

    if choice == "1":
        item = input("Enter product name to add: ")
        if item in products:
            qty = int(input(f"Enter quantity of {item}: "))
            if qty <= products[item]["stock"]:
                cart[item] = cart.get(item, 0) + qty
                products[item]["stock"] -= qty
                print(f"Successfully added {qty} {item}(s)")
            else:
                print("Error: Not enough stock.")
        else:
            print("Error: Invalid product selection.")

    elif choice == "2":
        item = input("Enter product name to remove: ")
        if item in cart:
            qty = int(input(f"Enter quantity to remove: "))
            if qty <= cart[item]:
                cart[item] -= qty
                products[item]["stock"] += qty
                if cart[item] == 0:
                    del cart[item]
                print(f"Successfully removed {qty} {item}(s)")
            else:
                print("Error: Cannot remove more than what is in cart.")
        else:
            print("Error: Item not in cart.")

    elif choice == "3":
        print("\n--- Cart Content ---")
        total = 0
        for item, qty in cart.items():
            cost = qty * products[item]["price"]
            total += cost
            print(f"{item} x{qty}: ${cost}")
        print(f"Total Price: ${total}")

    elif choice == "4":
        break