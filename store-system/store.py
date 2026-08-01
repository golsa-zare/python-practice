from os import system

users = [
    {"username": "admin", "password": "1234", "role": "admin"},
    {"username": "user", "password": "1111", "role": "user"}
]
products = [
    {"id": 1, "name": "Water", "quantity": 10, "price": 5000, "is_available": True},
    {"id": 2, "name": "Glass", "quantity": 5, "price": 20000, "is_available": True},
    {"id": 3, "name": "Tea", "quantity": 20, "price": 15000, "is_available": True},
    {"id": 4, "name": "Coffee", "quantity": 12, "price": 30000, "is_available": True},
    {"id": 5, "name": "Milk", "quantity": 8, "price": 18000, "is_available": True}
]
orders = []
cart = []
attempts = 0
system('cls')

while True:
    print("\n=== LOGIN ===")
    username = input("username: ")
    password = input("password: ")
    current_user = None
    for user in users:
        if user["username"] == username and user["password"] == password:
            current_user = user
            break
    if current_user is None:
        attempts += 1
        print("wrong username or password")
        if attempts >= 3:
            print("Too many failed attempts. Account blocked.")
            break
        continue
    print("login successful")
    system('cls')
    attempts = 0

    if current_user["role"] == "admin":
        while True:
            print("=== ADMIN MENU ===")
            print("1. Add Product\n2. Show Product List\n3. Add Quantity\n4. Show Orders\n5. Finished Products\n6. Remove Product\n7. Log out")
            choice = input("choose: ")
            if choice == "1":
                pid = int(input("id: "))
                name = input("name: ")
                quantity = int(input("quantity: "))
                price = int(input("price: "))
                found = False
                for product in products:
                    if product["id"] == pid:
                        product["quantity"] += quantity
                        product["price"] = price
                        product["is_available"] = product["quantity"] > 0
                        found = True
                        system('cls')
                        print("updated")
                        break
                if not found:
                    products.append({"id": pid, "name": name, "quantity": quantity, "price": price, "is_available": quantity > 0})
                    system('cls')
                    print("added\n")
            elif choice == "2":
                print("\nID\tName\tQuantity\tPrice\n" + "-"*45)
                for product in products:
                    print(product["id"], "\t", product["name"], "\t", product["quantity"], "\t", product["price"])
                print()
            elif choice == "3":
                pid = int(input("id: "))
                for product in products:
                    if product["id"] == pid:
                        product["quantity"] += int(input("add quantity: "))
                        product["is_available"] = product["quantity"] > 0
                        system('cls')
                        print("updated")
                        break
            elif choice == "4":
                if len(orders) == 0:
                    system('cls')
                    print("no orders")
                else:
                    for item in orders:
                        print(item)
                
            elif choice == "5":
                for product in products:
                    if product["quantity"] == 0: print(product["id"], product["name"])
                print()
            elif choice == "6":
                pid = int(input("id: "))
                for i in range(len(products)):
                    if products[i]["id"] == pid:
                        del products[i]
                        system('cls')
                        print("removed")
                        break
            elif choice == "7": break
    elif current_user["role"] == "user":
        while True:
            print("=== USER MENU ===")
            print("1. Show Product List\n2. Add to Cart\n3. Checkout\n4. Show My Orders\n5. Log out")
            choice = input("choose: ")
            if choice == "1":
                print("\nID\tName\tQuantity\tPrice\n" + "-"*45)
                for product in products:
                    print(product["id"], "\t", product["name"], "\t", product["quantity"], "\t", product["price"])
                print()
            elif choice == "2":
                pid = int(input("product id: "))
                found = False
                for product in products:
                    if product["id"] == pid:
                        found = True
                        quantity = int(input("quantity: "))
                        if quantity > product["quantity"]:
                            print("not enough stock")
                        else:
                            total = quantity * product["price"]
                            cart.append({"id": product["id"], "name": product["name"], "quantity": quantity, "total": total})
                            product["quantity"] -= quantity
                            product["is_available"] = product["quantity"] > 0
                            system('cls')
                            print("unit price:", product["price"])
                            print("total price:", total)
                        break
                if not found: print("invalid id!!!")
            elif choice == "3":
                if len(cart) == 0: print("cart is empty")
                else:
                    print("1. Card to Card\n2. Online")
                    input("payment: ")
                    for item in cart:
                        orders.append(f"Bought {item['quantity']} of {item['name']}")
                    cart = []
                    system('cls')
                    print("success")
            elif choice == "4":
                if len(orders) == 0:
                    print("no orders yet")
                else:
                    for order in orders:
                        print(order)
                print()
            elif choice == "5":
                break
input()        