from tkinter import *
from tkinter import messagebox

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

BG = "#f0f4ff"
WHITE = "#ffffff"
BLUE = "#3a5bd9"
BLUE2 = "#2d48b5"
LIGHT_BG = "#e8edff"
TEXT = "#1e2a55"
MUTED = "#555e7a"
BORDER = "#dce3f5"
GREEN = "#2ecc71"
RED = "#e74c3c"

hotel = Tk()
hotel.title("Hotel Management")
hotel.geometry("600x600")
hotel.config(bg=BG)
hotel.resizable(False, False)


def refresh():
    listbox.delete(0, END)

    for room in rooms:
        status = "Reserved" if room["is_reserved"] else "Available"
        color = RED if room["is_reserved"] else GREEN

        listbox.insert(END,f"Room {room['room_number']} | {room['room_type'].capitalize()} | {status}")
        index = listbox.size() - 1
        listbox.itemconfig(index, fg=color)


def book_room():
    selected = listbox.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Please select a room first!")
        return
    room = rooms[selected[0]]

    if room["is_reserved"]:
        messagebox.showerror("Error", "This room is already reserved!")
        return

    room["is_reserved"] = True
    with open("reservations.txt", "a") as file:
      file.write(
        f"Room {room['room_number']} | "
        f"{room['room_type']} | "
        f"Reserved\n"
    )
    refresh()
    update_form()

    messagebox.showinfo("Success",f"Room {room['room_number']} reserved successfully!")


def cancel_room():
    selected = listbox.curselection()
    if not selected:
        messagebox.showwarning("Warning", "Please select a room first!")
        return
    room = rooms[selected[0]]

    if not room["is_reserved"]:
        messagebox.showerror("Error", "This room is not reserved!")
        return

    room["is_reserved"] = False

    refresh()
    update_form()

    messagebox.showinfo("Cancelled",f"Room {room['room_number']} is now available.")


def filter_rooms(mode):
    listbox.delete(0, END)

    for room in rooms:

        if mode == "all":
            show = True

        elif mode == "available":
            show = not room["is_reserved"]

        elif mode == "reserved":
            show = room["is_reserved"]

        elif mode == "single":
            show = room["room_type"] == "single"

        elif mode == "double":
            show = room["room_type"] == "double"

        else:
            show = False

        if show:
            status = "Reserved" if room["is_reserved"] else "Available"
            color = RED if room["is_reserved"] else GREEN

            listbox.insert(
                END,
                f"Room {room['room_number']} | {room['room_type'].capitalize()} | {status}"
            )

            index = listbox.size() - 1
            listbox.itemconfig(index, fg=color)


def update_form():
    reserved_count = sum(
        1 for room in rooms
        if room["is_reserved"]
    )

    total_amount = sum(
        100 if room["room_type"] == "single" else 200
        for room in rooms
        if room["is_reserved"]
    )

    reserved_label.config(text=f"Reserved: {reserved_count}")
    total_label.config(text=f"Total: ${total_amount}")


Frame(hotel, bg=BLUE, height=4).pack(fill="x")

header = Frame(
    hotel,
    bg=WHITE,
    highlightthickness=1,
    highlightbackground=BORDER
)
header.pack(fill="x", padx=20, pady=(16, 0))

Label(
    header,
    text="Hotel Management",
    font=("Segoe UI", 16, "bold"),
    bg=WHITE,
    fg=BLUE
).pack(side=LEFT, padx=16, pady=12)

reserved_label = Label(
    header,
    text="Reserved: 0",
    font=("Segoe UI", 9),
    bg=WHITE,
    fg=MUTED
)
reserved_label.pack(side=RIGHT, padx=8, pady=12)

total_label = Label(
    header,
    text="Total: $0",
    font=("Segoe UI", 9),
    bg=WHITE,
    fg=MUTED
)
total_label.pack(side=RIGHT, padx=8, pady=12)

frame = Frame(hotel, bg=BG)
frame.pack(fill="x", padx=20, pady=(10, 4))

Label(
    frame,
    text="Filter:",
    font=("Segoe UI", 9),
    bg=BG,
    fg=MUTED
).pack(side=LEFT, padx=(0, 6))

frame = Frame(hotel, bg=BG)
frame.pack(fill="x", padx=20, pady=(10, 4))

Label(
    frame,
    text="Filter:",
    font=("Segoe UI", 9),
    bg=BG,
    fg=MUTED
).pack(side=LEFT, padx=(0, 6))

Button(
    frame,
    text="All",
    font=("Segoe UI", 9),
    bg=LIGHT_BG,
    fg=BLUE,
    relief="flat",
    cursor="hand2",
    activebackground=BLUE,
    activeforeground="white",
    padx=10,
    pady=4,
    command=lambda: filter_rooms("all")
).pack(side=LEFT, padx=3)

Button(
    frame,
    text="Available",
    font=("Segoe UI", 9),
    bg=LIGHT_BG,
    fg=BLUE,
    relief="flat",
    cursor="hand2",
    activebackground=BLUE,
    activeforeground="white",
    padx=10,
    pady=4,
    command=lambda: filter_rooms("available")
).pack(side=LEFT, padx=3)

Button(
    frame,
    text="Reserved",
    font=("Segoe UI", 9),
    bg=LIGHT_BG,
    fg=BLUE,
    relief="flat",
    cursor="hand2",
    activebackground=BLUE,
    activeforeground="white",
    padx=10,
    pady=4,
    command=lambda: filter_rooms("reserved")
).pack(side=LEFT, padx=3)

Button(
    frame,
    text="Single",
    font=("Segoe UI", 9),
    bg=LIGHT_BG,
    fg=BLUE,
    relief="flat",
    cursor="hand2",
    activebackground=BLUE,
    activeforeground="white",
    padx=10,
    pady=4,
    command=lambda: filter_rooms("single")
).pack(side=LEFT, padx=3)

Button(
    frame,
    text="Double",
    font=("Segoe UI", 9),
    bg=LIGHT_BG,
    fg=BLUE,
    relief="flat",
    cursor="hand2",
    activebackground=BLUE,
    activeforeground="white",
    padx=10,
    pady=4,
    command=lambda: filter_rooms("double")
).pack(side=LEFT, padx=3)

list_frame = Frame(
    hotel,
    bg=WHITE,
    highlightthickness=1,
    highlightbackground=BORDER
)
list_frame.pack(fill="both", expand=True, padx=20, pady=(4, 0))

listbox = Listbox(
    list_frame,
    font=("Segoe UI", 11),
    bg=WHITE,
    fg=TEXT,
    selectbackground=LIGHT_BG,
    selectforeground=BLUE,
    relief="flat",
    highlightthickness=0,
    activestyle="none",
    cursor="hand2"
)
listbox.pack(fill="both", expand=True, padx=4, pady=4)

btn_frame = Frame(hotel, bg=BG)
btn_frame.pack(fill="x", padx=20, pady=14)

Button(
    btn_frame,
    text="Book Room",
    font=("Segoe UI", 10, "bold"),
    bg=BLUE,
    fg="white",
    relief="flat",
    cursor="hand2",
    activebackground=BLUE2,
    activeforeground="white",
    padx=20,
    pady=8,
    command=book_room
).pack(side=LEFT, padx=(0, 8))

Button(
    btn_frame,
    text="Cancel Reservation",
    font=("Segoe UI", 10, "bold"),
    bg=LIGHT_BG,
    fg=BLUE,
    relief="flat",
    cursor="hand2",
    activebackground=BORDER,
    activeforeground=BLUE,
    padx=20,
    pady=8,
    command=cancel_room
).pack(side=LEFT)

Button(
    btn_frame,
    text="Exit",
    font=("Segoe UI", 10),
    bg=BG,
    fg=MUTED,
    relief="flat",
    cursor="hand2",
    activebackground=BORDER,
    activeforeground=TEXT,
    padx=20,
    pady=8,
    command=hotel.destroy
).pack(side=RIGHT)

refresh()
update_form()

hotel.mainloop()