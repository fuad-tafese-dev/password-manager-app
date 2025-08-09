from tkinter import *
from tkinter import messagebox, simpledialog
import random
import string
import json
import pyperclip

data = {}


# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    letters = string.ascii_letters
    digits = string.digits
    symbols = '!@#$%^&*()'

    num_letters = random.randint(8, 10)
    num_digits = random.randint(2, 4)
    num_symbols = random.randint(2, 4)

    password = (
            random.choices(letters, k=num_letters) +
            random.choices(digits, k=num_digits) +
            random.choices(symbols, k=num_symbols)
    )

    random.shuffle(password)
    result = ''.join(password)
    password_entry.delete(0, END)
    password_entry.insert(0, result)
    pyperclip.copy(result)


# ---------------------------- SAVE PASSWORD ------------------------------- #
def confirm_save():
    if website_entry.get() == "" or email_entry.get() == "" or password_entry.get() == "":
        messagebox.showwarning("Validation Error", "All fields must be filled!")
        return

    response = messagebox.askokcancel(title="Confirmation",
                                      message=f"These are details you entered: \n Email: {email_entry.get()}\n Password: {password_entry.get()}\n Are you sure you want to save?")

    if response:
        add_data()
        messagebox.showinfo(title="Success", message="Password and Email successfully saved!")


def add_data():
    global data
    website_text = website_entry.get()
    email_text = email_entry.get()
    password_text = password_entry.get()
    new_data = {
        website_text: {
            'email': email_text,
            'password': password_text
        }
    }

    try:
        with open("data.json", "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        data = {}

    data.update(new_data)

    with open("data.json", "w") as file:
        json.dump(data, file, indent=4)

    website_entry.delete(0, END)
    password_entry.delete(0, END)


# ---------------------------- SEARCH ------------------------------- #
def search():
    global data
    website = website_entry.get()

    try:
        with open("data.json", "r") as file:
            data = json.load(file)

        if website in data:
            email = data[website]['email']
            password = data[website]['password']
            messagebox.showinfo(title=website, message=f"Email: {email}\nPassword: {password}")
        else:
            messagebox.showwarning(title="Error", message="No details for the website found.")

    except FileNotFoundError:
        messagebox.showwarning(title="Error", message="No data file found.")
    except json.JSONDecodeError:
        messagebox.showwarning(title="Error", message="Error reading data.")


# ---------------------------- EDIT ENTRY ------------------------------- #
def edit_entry():
    global data
    website = website_entry.get()

    if website in data:
        email = data[website]['email']
        password = data[website]['password']
        email_entry.delete(0, END)
        email_entry.insert(0, email)
        password_entry.delete(0, END)
        password_entry.insert(0, password)
    else:
        messagebox.showwarning(title="Error", message="No entry found to edit.")


# ---------------------------- DELETE ENTRY ------------------------------- #
def delete_entry():
    global data
    website = website_entry.get()

    if website in data:
        confirm = messagebox.askyesno(title="Confirmation",
                                      message=f"Are you sure you want to delete the entry for {website}?")
        if confirm:
            del data[website]
            with open("data.json", "w") as file:
                json.dump(data, file, indent=4)
            website_entry.delete(0, END)
            # email_entry.delete(0, END)
            password_entry.delete(0, END)
            messagebox.showinfo(title="Deleted", message="Entry successfully deleted.")
    else:
        messagebox.showwarning(title="Error", message="No entry found to delete.")


# ---------------------------- DISPLAY ALL ENTRIES ------------------------------- #
def display_all_entries():
    global data
    try:
        with open("data.json", "r") as file:
            data = json.load(file)

        all_entries = ""
        for website in data:
            all_entries += f"{website}: {data[website]['email']} | {data[website]['password']}\n"

        if all_entries:
            messagebox.showinfo(title="All Entries", message=all_entries)
        else:
            messagebox.showinfo(title="All Entries", message="No entries found.")
    except FileNotFoundError:
        messagebox.showwarning(title="Error", message="No data file found.")


# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(pady=100, padx=100)

canvas = Canvas(width=200, height=200)
logo_image = PhotoImage(file="../day_29/logo.png")
canvas.create_image(100, 100, image=logo_image)
canvas.grid(column=1, row=0)

website_text_label = Label(text='Website: ')
website_text_label.grid(column=0, row=1, pady=10)
website_entry = Entry(width=39)
website_entry.grid(column=1, row=1, pady=10, padx=5)
website_entry.focus()

search_button = Button(text='Search', width=20, command=search, bg="blue")
search_button.grid(column=2, row=1, pady=10, padx=5)

email_text_label = Label(text="Email/Username: ")
email_text_label.grid(column=0, row=2, pady=10)
email_entry = Entry(width=59)
email_entry.grid(column=1, row=2, columnspan=2, pady=10)
email_entry.insert(0, "fuadtafese113@gmail.com")

pass_text_label = Label(text='Password:')
pass_text_label.grid(column=0, row=3, pady=10)
password_entry = Entry(width=39)
password_entry.grid(column=1, row=3, pady=10)

generate_pass_button = Button(text='Generate Password', command=generate_password)
generate_pass_button.grid(column=2, row=3, pady=10, padx=5)

add_button = Button(width=58, text='Add', command=confirm_save)
add_button.grid(column=1, row=4, columnspan=2, pady=10)

# Additional buttons for new features
edit_button = Button(width=58, text='Edit', command=edit_entry)
edit_button.grid(column=1, row=5, columnspan=2, pady=10)

delete_button = Button(width=58, text='Delete', command=delete_entry)
delete_button.grid(column=1, row=6, columnspan=2, pady=10)

display_button = Button(width=58, text='Display All Entries', command=display_all_entries)
display_button.grid(column=1, row=7, columnspan=2, pady=10)

window.mainloop()
