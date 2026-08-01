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


def find_product(product_id):
    for product in products:
        if product["id"] == product_id:
            return product
    return None


def show_products():
    system('cls')
    print("\nID\tName\Quantity\tPrice\n" + "-" * 40)


    for product in products:

        print(product["id"], "   ", product["name"], "   ", product["quantity"], "   ", product["price"])
        print("\n")

#----------------login----------------
def login():
    attempts = 0

    while attempts < 3:
        system('cls')

        print("=== LOGIN ===")
        username = input("username: ")
        password = input("password: ")

        for user in users:
            if user["username"] == username and user["password"] == password:
                system('cls')
                print("login successful\n\n")
                return user

        attempts += 1
        print("wrong username or password")

    print("blocked")
    return None


#---------------- admin functions--------------
def add_product():
    pid = int(input("id: "))
    name = input("name: ")
    qty = int(input("quantity: "))
    price = int(input("price: "))

    product = find_product(pid)

    if product:
        product["quantity"] += qty
        product["price"] = price
    else:
        products.append({
            "id": pid,
            "name": name,
            "quantity": qty,
            "price": price,
            "is_available": True
        })


def add_quantity():
    system('cls')
    pid = int(input("id: "))
    product = find_product(pid)

    if product:
        add_qty = int(input("add quantity: "))
        product["quantity"] += add_qty


def show_finished_products():

    found = False

    for product in products:
        if product["quantity"] == 0:
            print(product["id"], product["name"])
            found = True

    if not found:
        print("no finished products!")


def remove_product():
    system('cls')

    pid = int(input("id: "))
    product = find_product(pid)

    if product:
        products.remove(product)


#---------------- user function ----------------
def add_to_cart():


    pid = int(input("product id: "))
    product = find_product(pid)

    if not product:
        print("invalid id!!!")
        return

    qty = int(input("quantity: "))

    if qty > product["quantity"]:
        print("not enough stock")
        return

    total = qty * product["price"]

    cart.append({
        "id": product["id"],
        "name": product["name"],
        "quantity": qty,
        "total": total
    })

    product["quantity"] -= qty
    print("total:", total)


def checkout():
    system('cls')

    if len(cart) == 0:
        print("cart empty")
        return

    input("payment method (card/cash) :")

    for item in cart:
        orders.append(f"Bought {item['quantity']} of {item['name']}")
        print(end=" ")
        
        

    cart.clear()
    print("success")
    print("\n")


#---------------- menus ----------------
def admin_menu():
    while True:

        print("""
=== ADMIN MENU ===
1. Add Product
2. Show Products
3. Add Quantity
4. Show Orders
5. Finished Products
6. Remove Product
7. Logout
""")

        choice = input("choose: ")

        if choice == "1":
            add_product()
        elif choice == "2":
            show_products()
        elif choice == "3":
            add_quantity()
        elif choice == "4":
            print(orders if orders else "no orders")
        elif choice == "5":
            show_finished_products()
        elif choice == "6":
            remove_product()
        elif choice == "7":
            break


def user_menu():
    while True:

        print("=== USER MENU ===")
        print("1. Show Products")
        print("2. Add to Cart")
        print("3. Checkout")
        print("4. Show Orders")
        print("5. Logout")

        choice = input("choose: ")

        if choice == "1":
            show_products()

        elif choice == "2":
            add_to_cart()

        elif choice == "3":
            checkout()

        elif choice == "4":
            if len(orders) == 0:
                print("no orders yet")
            else:
                for o in orders:
                    print(o)

        elif choice == "5":
            break


#---------------- main ----------------
def main():
    user = login()

    if not user:
        return

    if user["role"] == "admin":
        admin_menu()
    else:
        user_menu()


main()
input()