from tkinter import *
from tkinter import messagebox
#create rooms
rooms = []
for room_number in range(101, 116):
    room_type = "double" if room_number % 2 == 0 else "single"
    rooms.append({"room_number": room_number, "room_type": room_type, "is_reserved": False})


#all colors
    
BG     = "#fdf6ec"  
CARD  = "#fff8f0"   
BROWN  = "#c47c2b"   
ORANGE = "#e8a87c"  
GREEN  = "#6aab72"   
RED    = "#d9534f"  
TEXT   = "#3d2b1f"  
MUTED  = "#9e8272"   
BORDER = "#e8d5c0"   
#-----------------------------------------------------------------------------
hotel = Tk()
hotel.title("Hotel")
hotel.geometry("480x500")
hotel.config(bg=BG)
hotel.resizable(False, False)

# functions
def refresh():
    room_list.delete(0, END)
    for room in rooms:
        status = " Reserved" if room["is_reserved"] else " Available"
        room_list.insert(END, f"  Room {room['room_number']}  |  {room['room_type'].capitalize()}  |  {status}")
        room_list.itemconfig(END, fg=RED if room["is_reserved"] else GREEN)

def book():
    selected = room_list.curselection()
    if not selected:
        messagebox.showwarning("!", "Please select a room!")
        return
#find selected room
    room = rooms[selected[0]]
    if room["is_reserved"]:
        messagebox.showerror("!", "Already reserved!")
        return
    room["is_reserved"] = True
    refresh()
    update_form()

def cancel():
    selected = room_list.curselection()
    if not selected:
        messagebox.showwarning("!", "Please select a room!")
        return
    room = rooms[selected[0]]
    if not room["is_reserved"]:
        messagebox.showerror("!", "Not reserved!")
        return
    room["is_reserved"] = False
    refresh()
    update_form()

def update_form():
    reserved = sum(1 for room in rooms if room["is_reserved"])
    total    = sum(100 if room["room_type"] == "single" else 200 for room in rooms if room["is_reserved"])
    info.config(text=f"Reserved: {reserved}   |   Total: ${total}")

#topic

Frame(hotel, bg=BROWN, height=4).pack(fill="x")

Label(hotel, text="  Hotel Management", font=("Segoe UI", 16, "bold"),
      bg=BG, fg=TEXT).pack(pady=(16, 4))

info = Label(hotel, text="Reserved: 0   |   Total: $0",
                  font=("Segoe UI", 9), bg=BG, fg=MUTED)
info.pack()

Frame(hotel, bg=BORDER, height=1).pack(fill="x", padx=20, pady=12)

# list
list_frame = Frame(hotel, bg=CARD, highlightthickness=1, highlightbackground=BORDER)
list_frame.pack(fill="both", expand=True, padx=20)


room_list = Listbox(list_frame, font=("Segoe UI", 11), bg=CARD, fg=TEXT,
                  selectbackground=ORANGE, selectforeground=TEXT,
                  bd=0, relief="flat", highlightthickness=0,activestyle="none",
                  cursor="hand2")
room_list.pack(fill="both", expand=True, padx=4, pady=4)

refresh()

#buttons
btn_frame = Frame(hotel, bg=BG)
btn_frame.pack(fill="x", padx=20, pady=16)

Button(btn_frame, text="Book", font=("Segoe UI", 11, "bold"),
       bg=BROWN, fg="white", bd=0, relief="flat", cursor="hand2",
       activebackground="#a0621e", activeforeground="white",
       padx=28, pady=10, command=book).pack(side=LEFT, padx=(0, 8))

Button(btn_frame, text="Cancel", font=("Segoe UI", 11, "bold"),
       bg=ORANGE, fg=TEXT, bd=0, relief="flat", cursor="hand2",
       activebackground="#d4845a", activeforeground=TEXT,
       padx=28, pady=10, command=cancel).pack(side=LEFT)

Button(btn_frame, text="Exit", font=("Segoe UI", 11),
       bg=BG, fg=MUTED, bd=0, cursor="hand2",
       activebackground=BORDER, activeforeground=TEXT,
       padx=20, pady=10, command=hotel.destroy).pack(side=RIGHT)

update_form()
hotel.mainloop()