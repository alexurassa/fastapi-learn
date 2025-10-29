from fastapi import FastAPI, Path, Query
from typing import Annotated

app = FastAPI()


@app.get("/items/{item_id}")
async def read_items(
    item_id: Annotated[str, Path(title="Item ID", pattern="^item-\d+")],
    q: Annotated[str | None, Query(title="Query parameter", alias="item-query")] = None,
):
    results = {"id": item_id}
    if q:
        results.update({"q": q})

    return results
