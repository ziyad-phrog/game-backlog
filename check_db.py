import sqlite3

connection=sqlite3.connect('backlog.db')
cursor=connection.cursor()

cursor.execute(
    "SELECT * FROM users"
)
rows=cursor.fetchall()

for row in rows:
    print(f"Username:{row[1]}")

connection.close()