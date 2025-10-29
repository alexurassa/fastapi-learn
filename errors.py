from fastapi import FastAPI, HTTPException


app = FastAPI()

items = {"foo": "This is foo"}


@app.get("/items/{item_id}")
async def get_item(item_id: str):
    if item_id not in items:
        raise HTTPException(
            status_code=404,
            detail="Item not found.",
            headers={"X-Error": "There goes my error."},
        )
    return items[item_id]
