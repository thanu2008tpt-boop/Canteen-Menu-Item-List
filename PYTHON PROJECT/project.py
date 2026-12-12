menu = {
    "Idly": 30,
    "Dosa": 40,
    "Poori": 35,
    "Meals": 80,
    "Tea": 15
}

bill = 0

while True:
    print("\n===== COLLEGE CANTEEN MENU =====")
    print("1. Display Menu")
    print("2. Add Food Item")
    print("3. Search Food Item")
    print("4. Calculate Total Bill")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nFood Items and Prices:")
        for item, price in menu.items():
            print(item, " - Rs.", price)

    elif choice == "2":
        name = input("Enter food name: ")
        price = float(input("Enter food price: "))

        if name.strip() != "" and price > 0:
            menu[name] = price
            print("Food item added successfully!")
        else:
            print("Invalid food details!")

    elif choice == "3":
        name = input("Enter food name to search: ")

        if name in menu:
            print(name, "Price: Rs.", menu[name])
        else:
            print("Food item not found!")

    elif choice == "4":
        total = 0

        for item, price in menu.items():
            print(item, "-", price)

        name = input("Enter food item: ")
        quantity = int(input("Enter quantity: "))

        if name in menu and quantity > 0:
            total = menu[name] * quantity
            print("Total Bill: Rs.", total)
        else:
            print("Invalid item or quantity!")

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice! Try again.")