from enum import Enum
from fastapi import FastAPI, status
from pydantic import BaseModel

app = FastAPI()


class Tags(Enum):
    items = "items"
    users = "users"


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None
    tags: set[str] = set()


@app.get("/items", response_model=Item, tags=[Tags.items])
async def read_items():
    return {"name": "foo", "price": 43.83}


@app.post(
    "/items",
    tags=[Tags.items],
    status_code=status.HTTP_201_CREATED,
    response_description="The created item",
)
async def create_item(item: Item) -> Item:
    """
    Create an item with all the information:

    - **name**: each item must have a name
    - **description**: a long description
    - **price**: required
    - **tax**: if the item doesn't have tax, you can omit this
    - **tags**: a set of unique tag strings for this item
    """
    return item


@app.get(
    "/users",
    tags=[Tags.users],
    summary="A list of users",
    description="Returns a list of users each with a username",
)
async def read_users():
    return [{"username": "urassalex"}]
