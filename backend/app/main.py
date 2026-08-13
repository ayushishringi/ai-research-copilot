from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Optional

from app.api.document import router as document_router

app = FastAPI()
class User(BaseModel):
    name: str
    age: Optional[int] = Field(default=None, ge=0, le=120)

@app.get("/")
def root():
    return {
    "message": "Welcome to AI Research Copilot API"
}

@app.get("/hello/{name}")
def hello_name(name: str):
    return {
    "message": f"Hello {name}!"
}

@app.get("/greet")
def greet(name: str):
    return {
    "message": f"Greetings {name}!"
}

@app.post("/users")
def create_user(user: User):
    return {
        "message": f"Welcome {user.name}!",
        "age": user.age
    }


app.include_router(document_router)