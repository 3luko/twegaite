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
        ttk.Label(self.search_tab, text="Search User (please enter user ID)", font=bold_font).grid(row=1, column=0, padx=5, pady=5, sticky=W)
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
        
        update_button = ttk.Button(self.update_tab, text="Update User", command=self.update_user, width=15, bootstyle=PRIMARY)
        update_button.grid(row=1, column=1, pady=10, sticky=E)
        
        self.update_fields = {}
        self.update_entries = {}
        
        self.update_result = ttk.Label(self.update_tab, text="", bootstyle=DANGER)
        self.update_result.grid(row=2, column=0, padx=5, pady=5, sticky=W)
            
        fields = ['First Name', 'Last Name', 'Address', 'Phone Number']
        for i, field in enumerate(fields, start=3):
            #Creating the labels of the input fields
            label = ttk.Label(self.update_tab, text=field + ":", font=bold_font)
            entry = ttk.Entry(self.update_tab, font=("Arial", 10), width=30)
            
            label.grid(row=i, column=0, padx=5, pady=5, sticky=W)
            entry.grid(row=i, column=1, padx=5, pady=5)
            
            self.update_fields[field] = label
            self.update_entries[field] = entry
            
            label.grid_remove()
            entry.grid_remove()
        
        
        self.cancel_button = ttk.Button(self.update_tab, text="Cancel", command=self.cancel_update, width=15, bootstyle=PRIMARY)
        self.cancel_button.grid(row=7, column=1, pady=5)
        self.cancel_button.grid_remove()
        
        self.confirm_button = ttk.Button(self.update_tab, text="Confirm", command=self.confirm_update, width=15, bootstyle=SUCCESS)
        self.confirm_button.grid(row=8, column=1, pady=5)
        self.confirm_button.grid_remove()
            
        # self.update_result = ttk.Label(self.search_tab, text="User Not Found", bootstyle=DANGER)
        # self.search_result.grid(row=2, column=0, padx=5, pady=5, sticky=W)
            
            
                
        
        # fields = ['First Name', 'Last Name', 'Address', 'Phone Number']
        # for i, field in enumerate(fields, start=2):
        #     #Creating the labels of the input fields
        #     label = ttk.Label(self.update_tab, text=field + ":", font=bold_font)
        #     entry = ttk.Entry(self.update_tab, font=("Arial", 10), width=30)
            
        #     label.grid(row=i, column=0, padx=5, pady=5, sticky=W)
        #     entry.grid(row=i, column=1, padx=5, pady=5)
            
        #     self.update_fields[field] = label
        #     self.update_entries[field] = entry
            
        #     label.grid_remove()
        #     entry.grid_remove()
        
        
        
        
            

        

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
        self.search_userid.delete(0, tk.END)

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
        
    def update_user(self):
        user_id = self.update_userID_entry.get()
        for entry in self.update_entries.values():
            entry.delete(0,tk.END)    
        
        self.update_result.config(text="")
        self.update_entries['First Name'].insert(0,"")
        self.update_entries['Last Name'].insert(0, "")
        self.update_entries['Address'].insert(0, "")
        self.update_entries['Phone Number'].insert(0, "")
        
        for label in self.update_fields.values():
            label.grid_remove()
        for entry in self.update_entries.values():
            entry.grid_remove()
        self.current_ID = user_id
        self.update_userID_entry.delete(0,tk.END)
        
        
        
        #If the user tried to click the button and there isn't any input
        if not user_id:
            self.update_result.config(text="Please enter a user ID", bootstyle=DANGER)
            return 
        #If the ID the user inputted isn't in the database it will return this 
        if not self.user_id_exists(user_id):
            self.update_result.config(text="User does not exist", bootstyle=DANGER)
            return 
        #Found the user
        else:
            for label in self.update_fields.values():
                label.grid()
            for entry in self.update_entries.values():
                entry.grid()
            cur.execute("SELECT * FROM base_users WHERE userid=?", (user_id,))
            result = cur.fetchone()
            userid, firstName, lastname, address, phoneNumber = result
            if result:
                self.update_entries['First Name'].insert(0, firstName)
                self.update_entries['Last Name'].insert(0, lastname)
                self.update_entries['Address'].insert(0, address)
                self.update_entries['Phone Number'].insert(0, phoneNumber)
            
            self.confirm_button.grid()
            self.cancel_button.grid()

                
    def cancel_update(self):
        print("cancel button")
        #Clearing inputs after confirmation
        for entry in self.update_entries.values():
            entry.delete(0,tk.END)
            entry.grid_remove()
        for fields in self.update_fields.values():
            fields.grid_remove()
            
        self.confirm_button.grid_remove()
        self.cancel_button.grid_remove()
            
            
        self.update_userID_entry.delete(0, tk.END)
        
    
    def confirm_update(self):
        cur.execute("UPDATE base_users SET firstname = ?, lastname = ?, address = ?, phonenum = ? WHERE userid = ?",
                    (self.update_entries['First Name'].get(),
                     self.update_entries['Last Name'].get(),
                     self.update_entries['Address'].get(),
                     self.update_entries['Phone Number'].get(),
                     self.current_ID))
                    
        conn.commit()
        
        #Clearing inputs after confirmation
        for entry in self.update_entries.values():
            entry.delete(0,tk.END)
            
        self.update_userID_entry.delete(0,tk.END)
            
        #hiding buttons and labels
        self.confirm_button.grid_remove()
        self.cancel_button.grid_remove()
        for label in self.update_fields.values():
            label.grid_remove()
        for entry in self.update_entries.values():
            entry.grid_remove()
        
        self.update_result.config(text="User successfully updated!", bootstyle=SUCCESS)
        
    #when a proper 
    def delete_user(self):
        pass
        
    
    def confirm_delete_user(self):
        pass
    
    def cancel_delete_user(self):
        pass
    
        
            

# Initialize the main application window
root = ttk.Window(themename="cosmo")  # Use a ttkbootstrap window for theming
app = Application(root)
root.mainloop()

