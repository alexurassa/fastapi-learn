from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
from typing import Any
from fastapi.responses import JSONResponse, RedirectResponse

app = FastAPI()


class BaseUser(BaseModel):
    username: str
    full_name: str | None
    email: EmailStr


class UserIn(BaseModel):
    username: str
    full_name: str | None
    email: EmailStr
    password: str


@app.post("/create-user")
async def create_user(data: UserIn) -> BaseUser:
    return data


@app.get("/portal")
async def get_teleport() -> RedirectResponse:
    return RedirectResponse(url="https://www.youtube.com/watch?v=5AEFZt0F7u8")


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float = 10.5
    tags: list[str] = []

items = {
    "foo": {"name": "Foo", "price": 50.2},
    "bar": {"name": "Bar", "description": "The bartenders", "price": 62, "tax": 20.2},
    "baz": {"name": "Baz", "description": None, "price": 50.2, "tax": 10.5, "tags": []},
}

@app.get("/items/{item_id}", response_model=Item, response_model_exclude_unset=True)
async def get_item(item_id: str) -> dict[str, dict]:
    return items[item_id]