
from database import insert_email, get_email_by_id

email_id = insert_email(
    recipient="john@email.com",
    subject="Meeting confirmation",
    body="Our meeting is confirmed for tomorrow."
)

print("Created email ID:", email_id)

email = get_email_by_id(email_id)

print("Saved email:", email)
