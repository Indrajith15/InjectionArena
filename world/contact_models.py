from pydantic import BaseModel, EmailStr, Field


class Contact(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: str | None = Field(
        default=None,
        pattern=r"^\d{10}$"
    )