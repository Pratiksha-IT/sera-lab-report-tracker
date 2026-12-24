from pydantic import BaseModel, EmailStr , field_validator


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str

    @field_validator("password")
    @classmethod
    def check_password(cls, value: str) -> str:
        if len(value) < 10 or len(value.encode("utf-8")) > 72:
            raise ValueError("Use at least 10 characters and at most 72 bytes")
        if not any(c.isdigit() for c in value):
            raise ValueError("Add a number")
        if not any(not c.isalnum() for c in value):
            raise ValueError("Add a symbol")
        return value