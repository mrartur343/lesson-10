import sqlite3

connection = sqlite3.connect("itstep.sq3", 5)
cur = connection.cursor()

# cur.execute("CREATE TABLE first_table (name TEXT, surname TEXT, phone)")

name= input()
cur.execute(f"INSERT INTO first_table (name, surname, phone) VALUES ('{name}', 'Minesko', 234242342334);")
cur.execute("SELECT phone, surname FROM first_table ")

print(cur.fetchall())

connection.commit()
connection.close()