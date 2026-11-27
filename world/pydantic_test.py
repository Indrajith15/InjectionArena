from pydantic import BaseModel, EmailStr, Field


class Contact(BaseModel):
    name: str
    email: EmailStr
    phone: str | None = Field(default=None, pattern=r"^\d{10}$")


contact = Contact(
    name="John",
    email="john@email.com",
    phone="9876543210"
)

contact_data = contact.model_dump()

print(contact_data)
print(type(contact_data))

contact_dict = {
    "name": "Sara",
    "email": "sara@email.com",
    "phone": "9876543211"
}

validated_contact = Contact.model_validate(contact_dict)

print(validated_contact)