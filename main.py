import json
from tkinter import *
from tkinter import messagebox
import pyperclip

# ---------------------------- COLORS ------------------------------- #
BACKGROUND = "#F7F0E8"     # Soft warm cream
CARD_BG = "#FFFFFF"        # White canvas area
PRIMARY_RED = "#D84A4A"    # Main accent red
DARK_RED = "#8C2C2C"       # Headings / strong text
TEXT_COLOR = "#333333"     # Readable dark gray
BUTTON_COLOR = "#E47A7A"   # Soft red for buttons
ENTRY_BG = "#FAF4F4"       # Light pinkish-white
HIGHLIGHT = "#F2C3C3"      # Soft highlights

# ---------------------------- FONTS ------------------------------- #
FONT_HEADING = ("Inter", 24, "bold")
FONT_LABEL = ("Inter", 13)           # More consistent look
FONT_BUTTON = ("Poppins", 12, "bold")
FONT_PASSWORD = ("Courier New", 14, "bold")

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generated_password() :
    import random
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n',
               'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B',
               'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
               'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    password_list = []
    [password_list.append(random.choice(letters)) for _ in range(nr_letters)]
    [password_list.append(random.choice(symbols)) for _ in range(nr_symbols)]
    [password_list.append(random.choice(numbers)) for _ in range(nr_numbers)]

    random.shuffle(password_list)
    password = "".join(password_list)
    password_entry.insert(0,password)
    pyperclip.copy(password)

# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    website = website_entry.get()
    email = email_or_username_entry.get()
    password = password_entry.get()

    new_data = {
        website: {
            "Email": email,
            "password": password,
        }
    }

    if len(website) == 0 or len(email) == 0 or len(password) == 0:
        messagebox.showinfo(title="Oops!", message="Please don't leave any fields empty.")
        return

    # Load old data
    try:
        with open("password_data.json", "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        data = {}

    # Update old data with new one
    data.update(new_data)

    # Save updated data
    with open("password_data.json", "w") as file:
        json.dump(data, file, indent=4)

    # Clear fields
    website_entry.delete(0, END)
    email_or_username_entry.delete(0, END)
    password_entry.delete(0, END)


# ---------------------------- FIND PASSWORD ------------------------------- #
def find_password():
    website = website_entry.get()
    try:
        with open("password_data.json","r") as searched_file :
            data = json.load(searched_file)
            if website in data :
                email = data[website]["Email"]
                password = data[website]["password"]
                messagebox.showinfo(title=" YOURs Website data 🌐📊", message=f" Email : {email}\n Password : {password}")
            else:
                messagebox.showerror(title="⚠️Error", message= " website details not found ")
    except FileNotFoundError :
        messagebox.showerror(title="⚠️Error File 📁", message= " NO Data file found ")

# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("PassWord Manager")
window.config(padx=100, pady=100, bg=BACKGROUND)

# ---------------------------- LOGO ------------------------------- #
canvas = Canvas(width=200, height=190, highlightthickness=0, bg=BACKGROUND)
password_image = PhotoImage(file="logo.png")
canvas.create_image(100, 95, image=password_image)
canvas.grid(column=1, row=0)

# ---------------------------- LABELS ------------------------------- #
website_text = Label(text="Website:", font=FONT_LABEL, bg=BACKGROUND, fg=TEXT_COLOR)
website_text.grid(column=0, row=1, sticky="w")

email_or_username_text = Label(text="Email / Username:", font=FONT_LABEL, bg=BACKGROUND, fg=TEXT_COLOR)
email_or_username_text.grid(column=0, row=2, sticky="w")

password_text = Label(text="Password:", font=FONT_LABEL, bg=BACKGROUND, fg=TEXT_COLOR)
password_text.grid(column=0, row=3, sticky="w")

# ---------------------------- ENTRIES ------------------------------- #
website_entry = Entry(width=36, bg=ENTRY_BG, fg=TEXT_COLOR, highlightbackground=HIGHLIGHT)
website_entry.grid(column=1, row=1, columnspan=3, pady=2)
website_entry.focus()

email_or_username_entry = Entry(width=36, bg=ENTRY_BG, fg=TEXT_COLOR, highlightbackground=HIGHLIGHT)
email_or_username_entry.grid(column=1, row=2, columnspan=3, pady=2)

password_entry = Entry(width=21, bg=ENTRY_BG, fg=TEXT_COLOR, highlightbackground=HIGHLIGHT, font=FONT_PASSWORD)
password_entry.grid(column=1, row=3, pady=2)

# ---------------------------- BUTTONS (You can add functions later) ------------------------------- #
generate_password_button = Button(
    text="Generate Password",
    font=FONT_BUTTON,
    bg=BUTTON_COLOR,
    fg="white",
    bd=0,
    command=generated_password
)
generate_password_button.grid(column=2, row=3, padx=5)

add_button = Button(
    text="Save Password",
    width=36,
    font=FONT_BUTTON,
    bg=PRIMARY_RED,
    fg="white",
    bd=0,
    command=save
)
add_button.grid(column=1, row=4, columnspan=2, pady=10,)

search_button = Button(
    text="Search",
    font=FONT_BUTTON,
    bg=PRIMARY_RED,
    fg="white",
    bd=0,
    command=find_password
)
search_button.grid(column=2, row=1,padx=10)
# ------------------------------------------------------------------ #

window.mainloop()

