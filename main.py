from fastapi import FastAPI, HTTPException, status


app = FastAPI()

@app.post("/create_user",status_code = status.HTTP_201_CREATED)
def create_user():
    return{
        "message":"Status code applied"
    }

@app.get("/user/{user_id}")
def User(user_id:int):
    if user_id != 1:
        raise HTTPException(
            status_code = 404,
            detail = "User Not Found"
        )
    return{
        "Name": " Rudra"
    }