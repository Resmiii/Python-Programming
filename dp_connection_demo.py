import sqlite3

try:

    # Connect to the database
    connection = sqlite3.connect('reshmi_db.db')
    cursor = connection.cursor()
    # Select and print data
    cursor.execute("Select * FROM student")
    print("Students in the database:")
    for row in cursor.fetchall():
        print(row)
except sqlite3.Error as e:
    print(f"Sqlite error: {e}")
finally:
    if connection:
        connection.close()
