import sqlite3

#  Connect to a database
conn = sqlite3.connect(r"C:\Users\vluka\OneDrive\Desktop\TwegaiteConvention\TWEGAITE-INTERNATIONAL-CONVENTION-2025\learn.db")

#Create a cursor
cur = conn.cursor()

#Create a "people" table
cur.execute('''CREATE TABLE IF NOT EXISTS people 
               (firstName TEXT, lastName TEXT)''')



#Close db objects
cur.close
conn.close()

