from fastapi import FastAPI
from pydantic import BaseModel


class Item(BaseModel):
    name: str
    price: float


class ResponseMsg(BaseModel):
    message: str


app = FastAPI()


@app.post("/items", response_model=ResponseMsg)
async def create_item(item: Item):
    """Allows creating a new item"""
    return {"message": "Item received"}


@app.get("/items", response_model=list[Item])
async def get_items():
    """Returns a list of available items"""
    return [
        {"name": "Bombat", "price": 9.22},
        {"name": "Mercurial", "price": 39.48},
    ]
