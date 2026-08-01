from tkinter import *
from tkinter import messagebox

BG = "#fef9f0"
CARD = "#ffffff"
GREEN = "#1a7a6e"
LIGHT_GREEN = "#e8f5f3"
GOLD = "#d4880a"
GOLD_DARK = "#b06d00"
TEXT = "#1c1c2e"
MUTED = "#7a7a8a"
BORDER = "#b8ddd8"
LABEL = "#1a7a6e"

site = Tk()
site.title("Registration Form")
site.geometry("620x450")
site.config(bg=BG)
site.resizable(False, False)

email = StringVar()
home_phone = StringVar()
cell_phone = StringVar()
passport = StringVar()
signature = StringVar()
date = StringVar()


def save():
    address = address_box.get("1.0", END).strip()

    if email.get() == "":
        messagebox.showwarning("Warning", "Please enter email address!")
        return

    with open("registrations.txt", "a") as file:
        file.write(
            f"Address: {address} | "
            f"Email: {email.get()} | "
            f"Home Phone: {home_phone.get()} | "
            f"Cell Phone: {cell_phone.get()} | "
            f"Passport: {passport.get()} | "
            f"Signature: {signature.get()} | "
            f"Date: {date.get()}\n"
        )

    messagebox.showinfo("Saved", "Information saved successfully!")


Frame(site, bg=GREEN, height=5).pack(fill="x")

Label(
    site,
    text="Personal Registration Form",
    font=("Georgia", 16, "bold"),
    bg=BG,
    fg=GREEN
).pack(pady=(14, 2))

Label(
    site,
    text="Please fill in all required fields",
    font=("Segoe UI", 9),
    bg=BG,
    fg=MUTED
).pack()

Frame(site, bg=BORDER, height=2).pack(fill="x", padx=20, pady=10)

card = Frame(site, bg=CARD, highlightthickness=2, highlightbackground=BORDER)
card.pack(padx=20, fill="both", expand=True)

left = Frame(card, bg=CARD)
left.pack(side=LEFT, fill="both", padx=(20, 10), pady=16)

Label(
    left,
    text="Home Address",
    font=("Segoe UI", 9, "bold"),
    bg=CARD,
    fg=LABEL
).pack(anchor="w")

address_box = Text(
    left,
    width=26,
    height=4,
    font=("Segoe UI", 11),
    bg=LIGHT_GREEN,
    fg=TEXT,
    highlightthickness=1,
    highlightbackground=BORDER
)
address_box.pack(pady=(4, 14))

Label(
    left,
    text="Passport / Identity Card Number",
    font=("Segoe UI", 9, "bold"),
    bg=CARD,
    fg=LABEL
).pack(anchor="w")

Entry(
    left,
    textvariable=passport,
    font=("Segoe UI", 11),
    bg=LIGHT_GREEN,
    fg=TEXT,
    relief="flat",
    highlightthickness=1,
    highlightbackground=BORDER,
    highlightcolor=GREEN,
    width=26
).pack(pady=(4, 14))

Label(
    left,
    text="Signature",
    font=("Segoe UI", 9, "bold"),
    bg=CARD,
    fg=LABEL
).pack(anchor="w")

Entry(
    left,
    textvariable=signature,
    font=("Segoe UI", 11),
    bg=LIGHT_GREEN,
    fg=TEXT,
    relief="flat",
    highlightthickness=1,
    highlightbackground=BORDER,
    highlightcolor=GREEN,
    width=26
).pack(pady=(4, 0))

right = Frame(card, bg=CARD)
right.pack(side=LEFT, fill="both", expand=True, padx=(10, 20), pady=16)


def make_field(parent, text, var):
    Label(
        parent,
        text=text,
        font=("Segoe UI", 9, "bold"),
        bg=CARD,
        fg=LABEL
    ).pack(anchor="w")

    Entry(
        parent,
        textvariable=var,
        font=("Segoe UI", 11),
        bg=LIGHT_GREEN,
        fg=TEXT,
        relief="flat",
        highlightthickness=1,
        highlightbackground=BORDER,
        highlightcolor=GREEN
    ).pack(fill="x", pady=(4, 14))


make_field(right, "Email Address", email)
make_field(right, "Home Phone", home_phone)
make_field(right, "Cell Phone", cell_phone)
make_field(right, "Date", date)

btn_frame = Frame(site, bg=BG)
btn_frame.pack(fill="x", padx=20, pady=12)

Button(
    btn_frame,
    text="Save",
    font=("Segoe UI", 11, "bold"),
    bg=GOLD,
    fg="white",
    relief="flat",
    activebackground=GOLD_DARK,
    activeforeground="white",
    padx=28,
    pady=8,
    command=save
).pack(side=LEFT)

Button(
    btn_frame,
    text="Exit",
    font=("Segoe UI", 11),
    bg=BG,
    fg=MUTED,
    relief="flat",
    activebackground=BORDER,
    activeforeground=TEXT,
    padx=20,
    pady=8,
    command=site.destroy
).pack(side=RIGHT)

site.mainloop()