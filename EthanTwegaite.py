import sqlite3
import tkinter as tk
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
import random


conn = sqlite3.connect('registered.db')
cur = conn.cursor()

# Create and configure the main application window
class Application():
    def __init__(self, root):
        
        self.root = root
        self.root.title("Guest Management System")
        self.root.geometry("1000x520")

        # Setup tabs
        self.tab_control = ttk.Notebook(self.root, bootstyle="primary")
        self.setup_tabs()

    def setup_tabs(self):
        # Define tabs
        self.search_tab = ttk.Frame(self.tab_control)
        self.registration_tab = ttk.Frame(self.tab_control)
        self.update_tab = ttk.Frame(self.tab_control)
        self.delete_tab = ttk.Frame(self.tab_control)
        
        # Add tabs to the control
        self.tab_control.add(self.search_tab, text="Search User")
        self.tab_control.add(self.registration_tab, text="Registration")
        self.tab_control.add(self.update_tab, text="Update User")
        self.tab_control.add(self.delete_tab, text="Delete User")
        self.tab_control.pack(expand=1, fill="both")

        # Setup each tab
        self.setup_search_tab()
        self.setup_registration_tab()
        self.setup_update_tab()
        self.setup_delete_tab()

    def setup_search_tab(self):
        bold_font = ("Ariel", 12, "bold")

        # Image at the top of the screen
        self.search_header_image = ttk.PhotoImage(file='C:/Users/vluka/OneDrive/Desktop/twegaite/TWEGAITE-INTERNATIONAL-CONVENTION-2025/banner.png')
        header_label = ttk.Label(self.search_tab, image=self.search_header_image)
        header_label.grid(row=0, column=0, columnspan=2, pady=10)

        # Search user by Last Name or UserID
        ttk.Label(self.search_tab, text="UserID", font=bold_font).grid(row=1, column=0, padx=5, pady=5, sticky=W)
        self.search_userid = ttk.Entry(self.search_tab, font=("Arial", 12), width=30)
        self.search_userid.grid(row=1, column=1, padx=5, pady=5)

        # ttk.Label(self.search_tab, text="Last Name", font=bold_font).grid(row=2, column=0, padx=5, pady=5, sticky=W)
        # self.search_lastname = ttk.Entry(self.search_tab, font=("Arial", 12), width=30)
        # self.search_lastname.grid(row=2, column=1, padx=5, pady=5)

        search_button = ttk.Button(self.search_tab, text="Search", command=self.search_user, width=15, bootstyle=PRIMARY)
        search_button.grid(row=1, column=1, pady=10, sticky=E)

        # Add search result area
        self.search_result = ttk.Label(self.search_tab, text="")
        self.search_result.grid(row=5, column=0, padx=5, pady=5, sticky=W)
        
        self.search_name = ttk.Label(self.search_tab, text="")
        self.search_name.grid(row=5, column=0, padx=5, pady=5, sticky=W)
        
        self.search_address = ttk.Label(self.search_tab, text="")
        self.search_address.grid(row=6, column=0, padx=5, pady=5, sticky=W)
        
        self.search_phone = ttk.Label(self.search_tab, text="")
        self.search_phone.grid(row=7, column=0, padx=5, pady=5, sticky=W)

    def setup_registration_tab(self):
        bold_font = ("Ariel", 12, "bold")

        # Image at the top of the screen for the update tab
        self.registration_header_image = ttk.PhotoImage(file=r"C:\Users\vluka\OneDrive\Desktop\TwegaiteConvention\TWEGAITE-INTERNATIONAL-CONVENTION-2025\banner.png")
        header_label = ttk.Label(self.registration_tab, image=self.registration_header_image)
        header_label.grid(row=0, column=0, columnspan=2, pady=10)

        # First Name label and entry
        ttk.Label(self.registration_tab, text="First Name:", font=bold_font).grid(row=1, column=0, padx=5, pady=5, sticky=W)
        self.first_name_entry = ttk.Entry(self.registration_tab, font=("Arial", 10), width=30)
        self.first_name_entry.grid(row=1, column=1, padx=5, pady=5)

        # Last Name label and entry
        ttk.Label(self.registration_tab, text="Last Name:", font=bold_font).grid(row=2, column=0, padx=5, pady=5, sticky=W)
        self.last_name_entry = ttk.Entry(self.registration_tab, font=("Arial", 10), width=30)
        self.last_name_entry.grid(row=2, column=1, padx=5, pady=5)

        # Address label and entry
        ttk.Label(self.registration_tab, text="Address:", font=bold_font).grid(row=3, column=0, padx=5, pady=5, sticky=W)
        self.address_entry = ttk.Entry(self.registration_tab, font=("Arial", 10), width=30)
        self.address_entry.grid(row=3, column=1, padx=5, pady=5)

        # Phone Number label and entry
        ttk.Label(self.registration_tab, text="Phone Number:", font=bold_font).grid(row=4, column=0, padx=5, pady=5, sticky=W)
        self.phone_number_entry = ttk.Entry(self.registration_tab, font=("Arial", 10), width=30)
        self.phone_number_entry.grid(row=4, column=1, padx=5, pady=5)

        # Register button
        register_button = ttk.Button(self.registration_tab, text="Register", command=self.register_user, width=15, bootstyle=SUCCESS)
        register_button.grid(row=5, column=1, pady=10, sticky=E)

        # Registration Result
        self.registration_result = ttk.Label(self.registration_tab, text="")
        self.registration_result.grid(row=6, column=0, columnspan=2, pady=5)

    def setup_update_tab(self):
        bold_font = ("Ariel", 12, "bold")

        # Image at the top of the screen for the update tab
        self.update_header_image = ttk.PhotoImage(file=r'C:\Users\vluka\OneDrive\Desktop\TwegaiteConvention\TWEGAITE-INTERNATIONAL-CONVENTION-2025\banner.png')
        header_label = ttk.Label(self.update_tab, image=self.update_header_image)
        header_label.grid(row=0, column=0, columnspan=2, pady=10)

        # User ID label and entry for update
        ttk.Label(self.update_tab, text="Update User (please enter user ID)", font=bold_font).grid(row=1, column=0, padx=5, pady=5, sticky=W)
        self.update_userID_entry = ttk.Entry(self.update_tab, font=("Arial", 10), width=30)
        self.update_userID_entry.grid(row=1, column=1, padx=5, pady=5)
        
        update_button = ttk.Button(self.update_tab, text="Update User", command=lambda: self.update_user(self.update_userID_entry.get()), width=15, bootstyle=PRIMARY)
        update_button.grid(row=1, column=1, pady=10, sticky=E)
        
        #IF the user ID doesn't exist in the table, show an error.
        self.update_result = ttk.Label(self.update_tab, text="")
        self.update_result.grid(row=6, column=0, columnspan=2, pady=5)
        
        #If user is found it should show a form with data of that user_id
        #free to be changed by the user. 
        
        #After changes are made, it will ask you to confirm the changes
        #it will show an alert saying "are you sure?"
        #If user selects they are sure it will update that user information in the database.
        
        
            

        

    def setup_delete_tab(self):
        bold_font = ("Ariel", 12, "bold")

        # Image at the top of the screen for the delete tab
        self.delete_header_image = ttk.PhotoImage(file=r'C:\Users\vluka\OneDrive\Desktop\TwegaiteConvention\TWEGAITE-INTERNATIONAL-CONVENTION-2025\banner.png')
        header_label = ttk.Label(self.delete_tab, image=self.delete_header_image)
        header_label.grid(row=0, column=0, columnspan=2, pady=10)

        # User ID label and entry for deletion
        ttk.Label(self.delete_tab, text="Delete User (please enter user ID)", font=bold_font).grid(row=1, column=0, padx=5, pady=5, sticky=W)
        self.delete_userID_entry = ttk.Entry(self.delete_tab, font=("Arial", 10), width=30)
        self.delete_userID_entry.grid(row=1, column=1, padx=5, pady=5)
        
        #Button to delete the user
        delete_button = ttk.Button(self.delete_tab, text="Delete User", command=None, width=15, bootstyle=DANGER)
        delete_button.grid(row=1, column=1, pady=10, sticky=E)

    def search_user(self):
        user_id = self.search_userid.get()

        if user_id:
            cur.execute("SELECT * FROM base_users WHERE userid=?", (user_id,))
        else:
            self.search_result.config(text="Please enter UserID or Last Name", bootstyle=DANGER)
            return

        result = cur.fetchone()
        userid, firstName, lastname, address, phoneNumber = result
        if result:
            self.search_result.config(text=f"User found", bootstyle=SUCCESS)
            self.search_name.config(text=f"{firstName} {lastname}")
            self.search_address.config(text=f"{address}")
            self.search_phone.config(text=f"{phoneNumber}")
        else:
            self.search_result.config(text="No user found", bootstyle=WARNING)

    def register_user(self):
        first_name = self.first_name_entry.get()
        last_name = self.last_name_entry.get()
        address = self.address_entry.get()
        phone_number = self.phone_number_entry.get()

        if first_name and last_name and address and phone_number:
            self.insert_user(first_name, last_name, address, phone_number)
            self.registration_result.config(text="Successful Registration!", bootstyle=SUCCESS)

            # Clear the input fields
            self.first_name_entry.delete(0, 'end')
            self.last_name_entry.delete(0, 'end')
            self.address_entry.delete(0, 'end')
            self.phone_number_entry.delete(0, 'end')
        else:
            self.registration_result.config(text="Please fill all fields", bootstyle=DANGER)
            

    def user_id_exists(self, user_id):
        cur.execute("SELECT userid FROM base_users WHERE userid = ?", (user_id,))
        return cur.fetchone() is not None

    def insert_user(self, first_name, last_name, address, phone_number):
        while True:
            user_id = random.randint(1, 10000)
            if not self.user_id_exists(user_id):
                break

        cur.execute("INSERT INTO base_users (userid, firstname, lastname, address, phonenum) VALUES (?, ?, ?, ?, ?)",
                    (user_id, first_name, last_name, address, phone_number))
        conn.commit()
        
    def update_user(self, user_id):
        if not user_id:
            self.update_result.config(text="Please enter a user ID", bootstyle=DANGER)
            return 
        if not self.user_id_exists(user_id):
            self.update_result.config(text="User doesn't exist inside database", bootstyle=DANGER)
        else:
            self.update_result.config(text="User exists in database", bootstyle=SUCCESS)

# Initialize the main application window
root = ttk.Window(themename="cosmo")  # Use a ttkbootstrap window for theming
app = Application(root)
root.mainloop()

