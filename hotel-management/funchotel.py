from os import system

rooms = []

for room_number in range(101, 116):

    if room_number % 2 == 0:
        room_type = "double"
    else:
        room_type = "single"

    rooms.append({
        "room_number": room_number,
        "room_type": room_type,
        "is_reserved": False
    })


def show_all_rooms():
    print("\n========== All Rooms ==========\n")
    for room in rooms:
        print(f"Room: {room['room_number']} | Type: {room['room_type']} | Reserved: {room['is_reserved']}")



def book_room():
    system("cls")  
    print("\n========== Booking Room ==========")

    room_input = input("Enter room number (101-115): ")

    if not room_input.isdigit():
        print("Invalid input!")
        return

    requested_room_number = int(room_input)

    for room in rooms:
        if room["room_number"] == requested_room_number:
            if not room["is_reserved"]:
                room["is_reserved"] = True
                print("Room reserved successfully!")
            else:
                print("This room is already reserved!")
            return
    print("Room not found!")


def show_empty_rooms():
    print("\n========== Empty Rooms ==========\n")
    for room in rooms:
        if not room["is_reserved"]:
            print(f"Room: {room['room_number']} | Type: {room['room_type']}")


def search_by_type():
    system("cls")  
    print("\n========== Search Rooms ==========")

    requested_type = input("Enter type (single/double): ").strip().lower()

    found = False

    for room in rooms:
        if room["room_type"] == requested_type:
            print(f"Room: {room['room_number']} | Reserved: {room['is_reserved']}")
            found = True

    if not found:
        print("No rooms found!")


def count_reserved_rooms():
    count = sum(1 for room in rooms if room["is_reserved"])
    print("Reserved rooms:", count)


def total_payments():
    total = 0
    for room in rooms:
        if room["is_reserved"]:
            total += 100 if room["room_type"] == "single" else 200
    print("Total payments:", total)


while True:
    print("""
========== Welcome ==========
1. Show all rooms
2. Book a room
3. Show empty rooms
4. Search by type
5. Count reserved rooms
6. Total payments
7. Exit
============================
""")

    choice = input("Choose: ")

    if choice == "1":
        show_all_rooms()
    elif choice == "2":
        book_room()
    elif choice == "3":
        show_empty_rooms()
    elif choice == "4":
        search_by_type()
    elif choice == "5":
        count_reserved_rooms()
    elif choice == "6":
        total_payments()
    elif choice == "7":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")


input()