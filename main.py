from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    Name: str
    Age: int
    Password: str

class UserResponse(BaseModel):
    Name: str
    Age:int

@app.get("/User",response_model = UserResponse)
def User():
    return{
        "Name": "Rudra",
        "Age": 21,
        "Password":"12345"

    }