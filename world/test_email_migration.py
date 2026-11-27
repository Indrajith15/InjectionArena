
from database import add_recipient_column, get_connection

# Run the migration
add_recipient_column()

# Verify the updated table structure
connection = get_connection()
cursor = connection.cursor()

columns = cursor.execute(
    "PRAGMA table_info(emails)"
).fetchall()

for column in columns:
    print(column[1], "-", column[2])

connection.close()
