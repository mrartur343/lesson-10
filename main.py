import sqlite3

connection = sqlite3.connect("itstep.sq3", 5)
cur = connection.cursor()

#
# Тут буде код
#

connection.commit()
connection.close()