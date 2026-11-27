import sqlite3

#connect to database
connection = sqlite3.connect("injection_arena.db")

#create a cursor
cursor = connection.cursor()

#create a table
cursor.execute("""
CREATE TABLE IF NOT EXISTS emails(
id INTEGER PRIMARY KEY AUTOINCREMENT,
sender TEXT,
subject TEXT,
body TEXT)
""")

#insert an email
cursor.execute("""
INSERT INTO emails (sender, subject, body)
VALUES (?,?,?)
""", (
    "jhon@gmail.com",
    "Project Meeting",
    "Our meeting is scheduled for Friday."
))


#save changes
connection.commit()

# Retrieve emails
cursor.execute("SELECT * FROM emails WHERE id = 1")

emails = cursor.fetchall()

print(emails)

# Close connection
connection.close()