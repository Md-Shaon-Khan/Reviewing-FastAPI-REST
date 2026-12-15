from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class User(BaseModel):
    name: str = Field(min_length=3)
    email: str = Field(min_length=10)
    age: int = Field(ge=18, le=80)
    username: str = Field(min_length=5)
    password: str
    phone: str | None = None
    is_active: bool = True

@app.post("/register")
def register_user(user: User):
    return {
        "message": "User registered successfully",
        "username": user.username
    }
