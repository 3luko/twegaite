import tkinter as tk
from tkinter import ttk, messagebox
import ttkbootstrap as tb
from ttkbootstrap.constants import *
import sqlite3
import random
import webbrowser

# Create a new SQLite database (or connect to it if it exists)
conn = sqlite3.connect('user_data.db')
c = conn.cursor()

# Create a table for storing user data
c.execute('''
CREATE TABLE IF NOT EXISTS users (
    userid INTEGER PRIMARY KEY, 
    firstname TEXT, 
    lastname TEXT, 
    phone TEXT, 
    address TEXT
)
''')
conn.commit()

def reset_user_entry():
    new_userid = random.randint(1000, 9999)
    user_id_entry.delete(0, tk.END)
    user_id_entry.insert(0, str(new_userid))
    first_name_entry.delete(0, tk.END)
    last_name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)

def save_user():
    userid = user_id_entry.get()
    firstname = first_name_entry.get()
    lastname = last_name_entry.get()
    phone = phone_entry.get()
    address = address_entry.get()

    c.execute("INSERT INTO users (userid, firstname, lastname, phone, address) VALUES (?, ?, ?, ?, ?)", 
              (userid, firstname, lastname, phone, address))
    conn.commit()
    messagebox.showinfo("Info", "User information saved successfully!")
    reset_user_entry()

def display_user():
    userid = display_user_id_entry.get()
    c.execute("SELECT * FROM users WHERE userid = ?", (userid,))
    user_data = c.fetchone()
    if user_data:
        user_info_text.delete(1.0, tk.END)
        user_info_text.insert(tk.END, f"UserID: {user_data[0]}\nFirst Name: {user_data[1]}\nLast Name: {user_data[2]}\nPhone: {user_data[3]}\nAddress: {user_data[4]}")
    else:
        messagebox.showwarning("Warning", "User not found!")

def delete_user():
    userid = display_user_id_entry.get()
    c.execute("DELETE FROM users WHERE userid = ?", (userid,))
    conn.commit()
    messagebox.showinfo("Info", "User deleted successfully!")
    display_user_id_entry.delete(0, tk.END)
    user_info_text.delete(1.0, tk.END)

def edit_user():
    userid = edit_user_id_entry.get()
    firstname = edit_first_name_entry.get()
    lastname = edit_last_name_entry.get()
    phone = edit_phone_entry.get()
    address = edit_address_entry.get()

    c.execute("UPDATE users SET firstname = ?, lastname = ?, phone = ?, address = ? WHERE userid = ?", 
              (firstname, lastname, phone, address, userid))
    conn.commit()
    messagebox.showinfo("Info", "User information updated successfully!")
    edit_user_id_entry.delete(0, tk.END)
    edit_first_name_entry.delete(0, tk.END)
    edit_last_name_entry.delete(0, tk.END)
    edit_phone_entry.delete(0, tk.END)
    edit_address_entry.delete(0, tk.END)

def open_webpay_link():
    with open("webpaylink.txt", "r") as file:
        webpay_link = file.read().strip()
    webbrowser.open(webpay_link)

def show_all_users():
    all_users_window = tk.Toplevel(app)
    all_users_window.title("All Users")

    tree = ttk.Treeview(all_users_window, columns=("UserID", "First Name", "Last Name", "Phone", "Address"), show="headings")
    tree.heading("UserID", text="UserID")
    tree.heading("First Name", text="First Name")
    tree.heading("Last Name", text="Last Name")
    tree.heading("Phone", text="Phone")
    tree.heading("Address", text="Address")
    tree.pack(fill=tk.BOTH, expand=True)

    for row in c.execute("SELECT * FROM users"):
        tree.insert("", tk.END, values=row)

app = tb.Window(themename="superhero")
app.title("Guests Management Application")
app.geometry("1000x520")

main_frame = ttk.Frame(app)
main_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

# Row 0: Image Banner
banner_img = tk.PhotoImage(file='banner.png')
banner_label = ttk.Label(main_frame, image=banner_img)
banner_label.grid(row=0, column=0, columnspan=3)

# Row 1, Column 0: User Entry Frame
user_frame = ttk.Frame(main_frame)
user_frame.grid(row=1, column=0, padx=10, pady=10)

user_id = random.randint(1000, 9999)
user_id_label = ttk.Label(user_frame, text="User ID")
user_id_label.grid(row=0, column=0, padx=10, pady=10)
user_id_entry = ttk.Entry(user_frame)
user_id_entry.insert(0, str(user_id))
user_id_entry.grid(row=0, column=1, padx=10, pady=10)

first_name_label = ttk.Label(user_frame, text="First Name")
first_name_label.grid(row=1, column=0, padx=10, pady=10)
first_name_entry = ttk.Entry(user_frame)
first_name_entry.grid(row=1, column=1, padx=10, pady=10)

last_name_label = ttk.Label(user_frame, text="Last Name")
last_name_label.grid(row=2, column=0, padx=10, pady=10)
last_name_entry = ttk.Entry(user_frame)
last_name_entry.grid(row=2, column=1, padx=10, pady=10)

phone_label = ttk.Label(user_frame, text="Phone Number")
phone_label.grid(row=3, column=0, padx=10, pady=10)
phone_entry = ttk.Entry(user_frame)
phone_entry.grid(row=3, column=1, padx=10, pady=10)

address_label = ttk.Label(user_frame, text="Address")
address_label.grid(row=4, column=0, padx=10, pady=10)
address_entry = ttk.Entry(user_frame)
address_entry.grid(row=4, column=1, padx=10, pady=10)

submit_button = ttk.Button(user_frame, text="Register Guest", command=save_user)
submit_button.grid(row=5, column=0, columnspan=2, pady=10)

# Row 1, Column 1: Display User Frame
display_frame = ttk.Frame(main_frame)
display_frame.grid(row=1, column=1, padx=10, pady=10)

display_user_id_label = ttk.Label(display_frame, text="User ID")
display_user_id_label.grid(row=0, column=0, padx=10, pady=10)
display_user_id_entry = ttk.Entry(display_frame)
display_user_id_entry.grid(row=0, column=1, padx=10, pady=10)

user_info_text = tk.Text(display_frame, width=40, height=10)
user_info_text.grid(row=1, column=0, columnspan=2, padx=10, pady=10)

display_user_button = ttk.Button(display_frame, text="Display Guest", command=display_user)
display_user_button.grid(row=2, column=0, columnspan=2, pady=10)

delete_user_button = ttk.Button(display_frame, text="Delete Guest", command=delete_user)
delete_user_button.grid(row=3, column=0, columnspan=2, pady=10)

# Row 1, Column 2: Edit User Frame
edit_frame = ttk.Frame(main_frame)
edit_frame.grid(row=1, column=2, padx=10, pady=10)

edit_user_id_label = ttk.Label(edit_frame, text="User ID")
edit_user_id_label.grid(row=0, column=0, padx=10, pady=10)
edit_user_id_entry = ttk.Entry(edit_frame)
edit_user_id_entry.grid(row=0, column=1, padx=10, pady=10)

edit_first_name_label = ttk.Label(edit_frame, text="First Name")
edit_first_name_label.grid(row=1, column=0, padx=10, pady=10)
edit_first_name_entry = ttk.Entry(edit_frame)
edit_first_name_entry.grid(row=1, column=1, padx=10, pady=10)

edit_last_name_label = ttk.Label(edit_frame, text="Last Name")
edit_last_name_label.grid(row=2, column=0, padx=10, pady=10)
edit_last_name_entry = ttk.Entry(edit_frame)
edit_last_name_entry.grid(row=2, column=1, padx=10, pady=10)

edit_phone_label = ttk.Label(edit_frame, text="Phone Number")
edit_phone_label.grid(row=3, column=0, padx=10, pady=10)
edit_phone_entry = ttk.Entry(edit_frame)
edit_phone_entry.grid(row=3, column=1, padx=10, pady=10)

edit_address_label = ttk.Label(edit_frame, text="Address")
edit_address_label.grid(row=4, column=0, padx=10, pady=10)
edit_address_entry = ttk.Entry(edit_frame)
edit_address_entry.grid(row=4, column=1, padx=10, pady=10)

edit_user_button = ttk.Button(edit_frame, text="Edit Guest", command=edit_user)
edit_user_button.grid(row=5, column=0, columnspan=2, pady=10)

# Row 2, Column 0: Webpay Link Frame
webpay_frame = ttk.Frame(main_frame)
webpay_frame.grid(row=2, column=0, columnspan=3, pady=10)

open_webpay_button = ttk.Button(webpay_frame, text="Open WebPay Link", command=open_webpay_link)
open_webpay_button.grid(row=0, column=0, padx=10, pady=10)

show_all_users_button = ttk.Button(webpay_frame, text="Show All Guest", command=show_all_users)
show_all_users_button.grid(row=0, column=1, padx=10, pady=10)

app.mainloop()
conn.close()
