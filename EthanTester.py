import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox, font as tkfont
from ttkbootstrap import ttk
from tkinter import *
from ttkbootstrap.constants import *

# Create and configure the main application window
class Application:
    
    
    def __init__(self, root):
        self.root = root
        self.root.title("Guest Management System")
        self.root.geometry("1000x520")
        
        

        # Setup tabs
        self.tab_control = ttk.Notebook(self.root)
        self.setup_tabs()

    def setup_tabs(self):
        # Define tabs
        self.search_tab = tk.Frame(self.tab_control)
        self.registration_tab = tk.Frame(self.tab_control)
        self.update_tab = ttk.Frame(self.tab_control)
        self.delete_tab = tk.Frame(self.tab_control)
        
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
        
        bold_font = tkfont.Font(family="Ariel", size=12, weight="bold")
        
        
        # Image at the top of the screen
        self.search_header_image = tk.PhotoImage(file='C:/Users/vluka/OneDrive/Desktop/twegaite/TWEGAITE-INTERNATIONAL-CONVENTION-2025/banner.png')
        header_label = Label(self.search_tab, image=self.search_header_image)
        header_label.grid(row=0, column=0, columnspan=2, pady=10)  # Put image in row 0, span across two columns

        # Search user by Last Name or UserID
        #Label(self.search_tab, text="Search User", font=("Ariel", 15)).grid(row=1, column=0, columnspan=2, pady=15)

        #USERID
        Label(self.search_tab, text="UserID", font=bold_font, bg="black").grid(row=2, column=0, columnspan=2, padx=0, pady=0)  # Adjust padding as needed
        self.search_userid = Entry(self.search_tab, font=("Arial", 12))
        self.search_userid.grid(row=3, column=0, columnspan=2, padx=0, pady=0)

        #LASTNAME
        Label(self.search_tab, text="Last Name", font=bold_font).grid(row=4, column=0, columnspan=2, padx=0, pady=2)  # Adjust padding as needed
        self.search_lastname = Entry(self.search_tab, font=("Arial", 12))
        self.search_lastname.grid(row=5, column=0, columnspan=2, padx=0, pady=0)

        #SEARCH BUTTON
        search_button = Button(self.search_tab, text="Search", command=self.search_user, width=15)
        search_button.grid(row=6, column=0, columnspan=2, pady=10, )  # Span across two columns

        # Add search result area
        self.search_result = Label(self.search_tab, text="")
        self.search_result.grid(row=7, column=0, columnspan=2, pady=0)
        
        # Image at the top of the screen
        self.search_header_image = tk.PhotoImage(file='C:/Users/vluka/OneDrive/Desktop/twegaite/TWEGAITE-INTERNATIONAL-CONVENTION-2025/banner.png')
        header_label = Label(self.search_tab, image=self.search_header_image)
        header_label.grid(row=0, column=0, columnspan=2, pady=10)  # Put image in row 0, span across two columns

        # Search user by Last Name or UserID
        #Label(self.search_tab, text="Search User", font=("Ariel", 15)).grid(row=1, column=0, columnspan=2, pady=15)

        #USERID
        Label(self.search_tab, text="UserID", font=bold_font).grid(row=2, column=0, columnspan=2, padx=0, pady=0)  # Adjust padding as needed
        self.search_userid = Entry(self.search_tab, font=("Arial", 12))
        self.search_userid.grid(row=3, column=0, columnspan=2, padx=0, pady=0)

        #LASTNAME
        Label(self.search_tab, text="Last Name", font=bold_font).grid(row=4, column=0, columnspan=2, padx=0, pady=2)  # Adjust padding as needed
        self.search_lastname = Entry(self.search_tab, font=("Arial", 12))
        self.search_lastname.grid(row=5, column=0, columnspan=2, padx=0, pady=0)

        search_button = Button(self.search_tab, text="Search", command=self.search_user)
        search_button.grid(row=6, column=0, columnspan=2, pady=10)  # Span across two columns

        # Add search result area
        self.search_result = Label(self.search_tab, text="")
        self.search_result.grid(row=7, column=0, columnspan=2, pady=0)


    def setup_registration_tab(self):
        # Image at the top of the screen for the registration tab
        self.registration_header_image = tk.PhotoImage(file='C:/Users/vluka/OneDrive/Desktop/twegaite/TWEGAITE-INTERNATIONAL-CONVENTION-2025/banner.png')
        header_label = Label(self.registration_tab, image=self.registration_header_image)
        header_label.grid(row=0, column=0, columnspan=2, pady=10)  # Span the image across two columns at the top

        # Payment options label
        Label(self.registration_tab, text="Payment Options").grid(row=1, column=0, columnspan=2, pady=10)

        # CashApp label and entry
        Label(self.registration_tab, text="CashApp:").grid(row=2, column=0, sticky="e", padx=5)  # Align label to the right
        self.cashapp_entry = Entry(self.registration_tab)
        self.cashapp_entry.grid(row=2, column=1, padx=5, pady=5)

        # Zelle label and entry
        Label(self.registration_tab, text="Zelle:").grid(row=3, column=0, sticky="e", padx=5)  # Align label to the right
        self.zelle_entry = Entry(self.registration_tab)
        self.zelle_entry.grid(row=3, column=1, padx=5, pady=5)

        # Add other payment options similarly as needed using grid layout
        # ...
    


    def setup_update_tab(self):
        # Image at the top of the screen for the update tab
        self.update_header_image = tk.PhotoImage(file='C:/Users/vluka/OneDrive/Desktop/twegaite/TWEGAITE-INTERNATIONAL-CONVENTION-2025/banner.png')
        header_label = Label(self.update_tab, image=self.update_header_image)
        header_label.grid(row=0, column=0, columnspan=2, pady=10)  # Image spans two columns

        # Register New User form
        Label(self.update_tab, text="Register New User").grid(row=1, column=0, columnspan=2, pady=10)

        # First Name label and entry
        Label(self.update_tab, text="First Name:").grid(row=2, column=0, sticky="e", padx=5)  # Align label to the right
        self.first_name_entry = Entry(self.update_tab)
        self.first_name_entry.grid(row=2, column=1, padx=5, pady=5)

        # Last Name label and entry
        Label(self.update_tab, text="Last Name:").grid(row=3, column=0, sticky="e", padx=5)
        self.last_name_entry = Entry(self.update_tab)
        self.last_name_entry.grid(row=3, column=1, padx=5, pady=5)

        # Address label and entry
        Label(self.update_tab, text="Address:").grid(row=4, column=0, sticky="e", padx=5)
        self.address_entry = Entry(self.update_tab)
        self.address_entry.grid(row=4, column=1, padx=5, pady=5)

        # Phone Number label and entry
        Label(self.update_tab, text="Phone Number:").grid(row=5, column=0, sticky="e", padx=5)
        self.phone_number_entry = Entry(self.update_tab)
        self.phone_number_entry.grid(row=5, column=1, padx=5, pady=5)

        # Register button
        register_button = Button(self.update_tab, text="Register", command=self.register_user)
        register_button.grid(row=6, column=0, columnspan=2, pady=10)  # Button spans two columns


    def setup_delete_tab(self):
        self.delete_header_image = tk.PhotoImage(file='C:/Users/vluka/OneDrive/Desktop/twegaite/TWEGAITE-INTERNATIONAL-CONVENTION-2025/banner.png')
        header_label = Label(self.delete_tab, image=self.delete_header_image)
        header_label.grid(row=0, column=0, columnspan=2, pady=10)  # Put image in row 0, span across two columns
        # Early bird payments
        Label(self.delete_tab, text="Deleting User").grid(row=1, column=0, columnspan=2, pady=10)
        
        # Add Early Bird payment inputs similarly
        # ...

    def search_user(self):
        user_id = self.search_userid.get()
        last_name = self.search_lastname.get()
        
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        
        if user_id:
            cursor.execute("SELECT * FROM users WHERE user_id=?", (user_id,))
        elif last_name:
            cursor.execute("SELECT * FROM users WHERE last_name=?", (last_name,))
        else:
            self.search_result.config(text="Please enter UserID or Last Name")
            return
        
        result = cursor.fetchone()
        conn.close()
        
        if result:
            self.search_result.config(text=f"User found: {result}")
        else:
            self.search_result.config(text="No user found")

    def register_user(self):
        first_name = self.first_name_entry.get()
        last_name = self.last_name_entry.get()
        address = self.address_entry.get()
        phone_number = self.phone_number_entry.get()
        
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        
        user_id = "USR" + str(int(conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]) + 1)
        cursor.execute("INSERT INTO users (user_id, first_name, last_name, address, phone_number) VALUES (?, ?, ?, ?, ?)",
                       (user_id, first_name, last_name, address, phone_number))
        conn.commit()
        conn.close()
        
        messagebox.showinfo("Registration", f"User registered with ID: {user_id}")

if __name__ == "__main__":
    root = Tk()
    app = Application(root)
    root.mainloop()