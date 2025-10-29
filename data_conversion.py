from fastapi import FastAPI
from fastapi.encoders import jsonable_encoder
import typing
from pydantic import BaseModel
from datetime import datetime


class Item(BaseModel):
    name: str
    price: float
    description: str | None = None
    timestamp: datetime
    tax: float | None = 10.52


fake_db: dict[str, dict] = {}

app = FastAPI()


@app.put("/items/{id}")
async def update_item(id: str, item: Item) -> dict:
    json_dict = jsonable_encoder(item)
    existing_obj = fake_db[id]
    existing_obj.update(json_dict)
    fake_db[id] = existing_obj
    print(fake_db[id])
    return fake_db[id]
