from fastapi import FastAPI
from enum import Enum

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Goodbye world"}

@app.get("/item/{item_id}")
async def read_item(item_id: int):
    return item_id

@app.get("/user/me")
async def root():
    return {"user": "your profile"}

@app.get("/user/{user_id}")
async def read_item(user_id: str):
    return {"user": user_id + "'s profile"}

class ModelName(str, Enum):
    MacBook = "MacBook"
    Dell = "Dell"
    Lenovo = "Lenovo"

@app.get("/model/{model_name}")
async def rerieve_model(model_name : ModelName):
    if model_name is ModelName.MacBook:
        return "yay a MacBook!"
    if model_name.value == ModelName.Dell.value:
        return "Boo a Dell!"
    return "Lenovo is fine"


