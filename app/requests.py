from fastapi import FastAPI, Request
from dataclasses import dataclass, field

app = FastAPI()


@dataclass
class Item:
    name: str
    price: float
    tags: list[str] = field(default_factory=list)
    description: str | None = None
    tax: float | None = None


@app.get("/items/next", response_model=Item)
async def read_next_item():
    return {
        "name": "Island In The Moon",
        "price": 12.99,
        "description": "A place to be playin' and havin' fun",
        "tags": ["breater"],
    }


@app.get("/root")
async def get_client_host(request: Request):
    host = request.client.host
    return {"host": host}
