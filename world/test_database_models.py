from database import get_connection
from contact_models import Contact


def get_validated_contacts():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, name, email, phone
        FROM contacts
    """)

    rows = cursor.fetchall()

    validated_contacts = []

    for row in rows:
        contact_data = {
            "id": row[0],
            "name": row[1],
            "email": row[2],
            "phone": row[3]
        }

        contact = Contact.model_validate(contact_data)

        validated_contacts.append(contact)

    connection.close()

    return validated_contacts


if __name__ == "__main__":
    contacts = get_validated_contacts()

    for contact in contacts:
        print(contact)