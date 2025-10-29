from fastapi import FastAPI, HTTPException
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str | None = None
    description: str | None = None
    price: float | None = None
    tax: float = 10.5
    tags: list[str] = []


items = {
    "foo": {"name": "Foo", "price": 50.2},
    "bar": {"name": "Bar", "description": "The bartenders", "price": 62, "tax": 20.2},
    "baz": {"name": "Baz", "description": None, "price": 50.2, "tax": 10.5, "tags": []},
}


@app.get("/items/{item_id}")
async def read_item(item_id: str) -> Item:
    return items[item_id]


@app.patch("/items/{item_id}")
async def update_item(item_id: str, item: Item):
    if not item_id in items:
        raise HTTPException(detail="Item not found", status_code=404)
    else:
        stored_item_model = Item(**items[item_id])
        updates = item.model_dump(exclude_unset=True)
        updated_model = stored_item_model.model_copy(update=updates)
        return {"item": jsonable_encoder(updated_model)}
