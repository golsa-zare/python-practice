from os import system

seats = [
    ["O", "O", "O", "O"],
    ["O", "O", "O", "O"],
    ["O", "O", "O", "O"],
    ["O", "O", "O", "O"]
]


def show_all_seats():
    system('cls')
    print("\n========== All cinema seats ==========\n")

    for row in seats:
        for seat in row:
            print(seat, end=" | ")
        print()


def reserve_seat():
    system('cls')
    print("\n========== Seat Reservation ==========\n")
    for row in seats:
        for seat in row:
            print(seat, end=" ")
        print()

    row = input("\nEnter row number (1-4): ")
    col = input("Enter column number (1-4): ")

    if not row.isdigit() or not col.isdigit():
        print("Invalid input!")
        return

    row_num = int(row)
    col_num = int(col)

    if 1 <= row_num <= 4 and 1 <= col_num <= 4:
        if seats[row_num - 1][col_num - 1] == "O":
            seats[row_num - 1][col_num - 1] = "X"
            print(f"Seat ({row_num}, {col_num}) successfully reserved!")
        else:
            print(f"Seat ({row_num}, {col_num}) is already reserved!")
    else:
        print("Invalid row or column number!")


def cancel_booking():
    system('cls')
    print("\n========== Cancel Booking ==========\n")

    row = input("Enter row number (1-4): ")
    col = input("Enter column number (1-4): ")

    if not row.isdigit() or not col.isdigit():
        print("Invalid input!")
        return

    row_num = int(row)
    col_num = int(col)

    if 1 <= row_num <= 4 and 1 <= col_num <= 4:
        if seats[row_num - 1][col_num - 1] == "X":
            seats[row_num - 1][col_num - 1] = "O"
            print(f"Seat ({row_num}, {col_num}) successfully canceled!")
        else:
            print(f"Seat ({row_num}, {col_num}) is already empty!")
    else:
        print("Invalid row or column number!")


def view_booked_seats():
    system('cls')
    print("\n========== View booked seats ==========\n")

    booked_count = 0
    for row in range(len(seats)):
        for seat in range(len(seats[row])):

            if seats[row][seat] == "X":
                booked_count += 1
                print(f"Booked Seat: Row {row + 1}, Seat {seat + 1}")

    if booked_count == 0:


        print("No seats are currently booked.")
    else:

        print(f"\nTotal booked seats: {booked_count}")





def empty_seats():
    system('cls')
    print("\n========== Empty Seats ==========\n")
    empty_count = 0
    for row in seats:
        for seat in row:
            if seat == "O":
                empty_count += 1

    print(f"Number of empty seats: {empty_count}")


while True:
    print("""
========================
      CINEMA MENU
========================
1. All cinema seats
2. Seat reservation
3. Cancel booking
4. View booked seats
5. Empty seats
6. Logout
========================
""")

    choice = input("Choose: ")

    if choice == "1":
        show_all_seats()
    elif choice == "2":
        reserve_seat()
    elif choice == "3":
        cancel_booking()
    elif choice == "4":
        view_booked_seats()
    elif choice == "5":
        empty_seats()
    elif choice == "6":
        break
    else:
        print("Invalid choice!")

input()