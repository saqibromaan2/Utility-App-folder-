def vending_machine():
    products = {
        "A1": {"name": "Soda", "price": 1.50},
        "A2": {"name": "Chips", "price": 2.00},
        "A3": {"name": "Candy", "price": 1.00},
        "B1": {"name": "Water", "price": 1.25},
    }
    
    current_balance = 0.0

    print("Welcome to the Python Vending Machine!")

    while True:
        print("\n--- Available Products ---")
        for code, item in products.items():
            print(f"{code}: {item['name']} - ${item['price']:.2f}")
        print(f"Current Balance: ${current_balance:.2f}")

        choice = input("Enter product code (e.g., A1), 'insert' to add money, or 'quit' to exit: ").upper()

        if choice == "QUIT":
            print("Thank you for using the vending machine!")
            break
        elif choice == "INSERT":
            try:
                amount = float(input("Enter amount to insert: $"))
                if amount > 0:
                    current_balance += amount
                    print(f"Inserted ${amount:.2f}. New balance: ${current_balance:.2f}")
                else:
                    print("Invalid amount. Please enter a positive value.")
            except ValueError:
                print("Invalid input. Please enter a numerical value for money.")
        elif choice in products:
            item_price = products[choice]['price']
            if current_balance >= item_price:
                current_balance -= item_price
                print(f"Dispensing {products[choice]['name']}. Enjoy!")
                print(f"Remaining balance: ${current_balance:.2f}")
            else:
                print(f"Insufficient funds. Please insert more money. You need ${item_price - current_balance:.2f} more.")
        else:
            print("Invalid choice. Please enter a valid product code, 'insert', or 'quit'.")

# Run the vending machine program
vending_machine()