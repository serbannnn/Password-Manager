import random
import string
import pyperclip
import json
from tkinter import *
from tkinter import messagebox

letters = list(string.ascii_letters)
digits = list(string.digits)
symbols = list(string.punctuation)

window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

def generate_password():
    password_entry.delete(0, END)
    nr_letters = random.randint(8, 10)
    nr_digits = random.randint(2, 4)
    nr_symbols = random.randint(2, 4)

    password_letters = [random.choice(letters) for _ in range(nr_letters)]
    password_digits = [random.choice(digits) for _ in range(nr_digits)]
    password_symbols = [random.choice(symbols) for _ in range(nr_symbols)]

    password = password_letters + password_symbols + password_digits
    random.shuffle(password)
    password = "".join(password)
    password_entry.insert(0, password)
    pyperclip.copy(password)

def add_password():
    website = website_entry.get().strip().title()
    email = email_entry.get().strip()
    password = password_entry.get().strip()
    new_data = {
        website.title(): {
            "email" : email,
            "password" : password
        }
    }
    if len(website) == 0 or len(password) == 0 or len(email) == 0:
        messagebox.showinfo(title='Oops', message="Please don't leave any fields empty!")
    else:
        is_ok = messagebox.askokcancel(title=website, message=f"These are the details entered:\nEmail: {email}\nPassword: {password}\nAre you sure you want to save?")
        if is_ok:
            try:
                with open("data.json", "r") as file:
                    data = json.load(file)
            except FileNotFoundError:
                with open("data.json", "w") as file:
                    json.dump(new_data, file, indent=4)
            except json.JSONDecodeError:
                with open("data.json", "w") as file:
                    json.dump(new_data, file, indent=4)
            else:
                data.update(new_data)
                with open("data.json", "w") as file:
                    json.dump(data, file, indent=4)
            finally:
                website_entry.delete(0, END)
                password_entry.delete(0, END)

def search():
    website = website_entry.get().strip().title()
    if len(website) == 0:
        messagebox.showerror(title='Error', message="Enter a Website to search!")
    else:
        try:
            with open("data.json", "r") as file:
                data = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            messagebox.showerror(title='Error', message='No passwords saved yet!')
        else:
            try:
                website_info = data[website]
            except KeyError:
                messagebox.showerror(title='Error', message="You don't have a password saved for this website!")
            else:
                messagebox.showinfo(title=f"{website} credentials", message=f"Email: {website_info['email']}\nPassword: {website_info['password']}")

canvas = Canvas(height=200, width=200, highlightthickness=0)
try:
    logo_img = PhotoImage(file='logo.png')
    canvas.create_image(100, 100, image=logo_img)
except:
    pass
canvas.grid(row=0, column=1)

#Labels

website_label = Label(text='Website:')
website_label.grid(row=1, column=0)

email_label = Label(text='Email/Username:')
email_label.grid(row=2, column=0)

password_label = Label(text='Password:')
password_label.grid(row=3, column=0)


#Entries

website_entry = Entry()
website_entry.grid(row=1, column=1, sticky='ew')
website_entry.focus()

email_entry = Entry(width=35)
email_entry.grid(row=2, column=1, columnspan=2, sticky='ew')
email_entry.insert(0, "example@gmail.com")

password_entry = Entry(width=21, show="*")
password_entry.grid(row=3, column=1,sticky='w')

#Buttons

password_button = Button(text='Generate Password', command=generate_password)
password_button.grid(row=3, column=2, sticky='ew')

add_button = Button(text='Add', width=36, command=add_password)
add_button.grid(row=4, column=1, columnspan=2, sticky='ew')

search_button=  Button(text='Search', command=search)
search_button.grid(row=1, column=2, sticky='ew')

window.mainloop()
