from fastapi import FastAPI, Header, HTTPException, Depends
from typing import Annotated
from pydantic import BaseModel


app = FastAPI()

XTokenHeader = Annotated[str, Header()]


async def get_xtoken_header(x_token: XTokenHeader):
    if not x_token:
        raise HTTPException(status_code=400, detail="X-Token Header is required")
    if x_token != "halloffame":
        raise HTTPException(status_code=400, detail="Invalid X-Token Header")


class Item(BaseModel):
    id: str
    name: str
    description: str | None


fake_db = {
    "foo": {"id": "foo", "name": "Foo", "description": "This is my super hero."},
    "bar": {"id": "bar", "name": "Bar", "description": "This Bar goes Baz"},
}


@app.get("/items/{item_id}", response_model=Item)
async def read_item(item_id: str, xtoken: Annotated[str, Depends(get_xtoken_header)]):
    """The <code>xtoken</code>will create a nested header dependency, so it will also be available in this API"""
    if not item_id in fake_db:
        raise HTTPException(status_code=404, detail="Not found")
    return fake_db[item_id]


@app.post(
    "/items",
    response_model=Item,
    responses={201: {"description": "Item created successfully"}},
)
async def post_item(item: Item, xtoken: Annotated[str, Depends(get_xtoken_header)]):
    """The <code>xtoken</code>will create a nested header dependency, so it will also be available in this API"""
    if item.id in fake_db:
        raise HTTPException(status_code=400, detail="Item already exist")
    fake_db[item.id] = item
    return item
