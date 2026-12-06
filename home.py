#%%
inventory = {}
while True:
    print("\n--- Warehouse Management ---")
    print("1. Add product")
    print("2. Register sale")
    print("3. Show inventory")
    print("4. Low stock report")
    print("5. Calculate total inventory value")
    print("6. Exit")

    choice = input("Select an option: ")

    if choice == "1":
        name = input("Product name: ")
        quantity = int(input("Quantity: "))
        price = int(input("Price per unit (Rial): "))
        inventory[name] = {
            "quantity": quantity,
            "price": price}
        print("Product added successfully!")

    elif choice == "2":
        name = input("Product name: ")

        if name in inventory:
            amount = int(input("Sale quantity: "))
            if amount <= inventory[name]["quantity"]:
                inventory[name]["quantity"] -= amount
                print("Sale registered!")
            else:
                print("Not enough stock!")
        else:
            print("Product not found!")

    elif choice == "3":
        for name, info in inventory.items():
            print(name, "Quantity:", info["quantity"],
                  "Price:", info["price"])

    elif choice == "4":
        print("Low stock products:")
        for name, info in inventory.items():
            if info["quantity"] <= 5:
                print(name, "Remaining:", info["quantity"])

    elif choice == "5":
        total = 0
        for info in inventory.values():
            total += info["quantity"] * info["price"]
        print("Total inventory value:", total, "Rial")

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Invalid option!")

# %%
