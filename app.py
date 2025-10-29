from fastapi import FastAPI, Query
from pydantic import BaseModel, AfterValidator
from typing import Annotated

app = FastAPI()


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float


items = [
    {"name": "Foo", "description": "", "price": 10000},
    {"name": "Bar", "description": "None", "price": 5000},
    {"name": "Baz", "description": "None", "price": 3500},
]


@app.get("/items")
async def read_items(
    skip: int | None = None, limit: int | None = None
) -> list[dict[str, str]]:
    """
    Returns all items, otherwise if `skip` and/or `limit` are specified,
    it returns a limited results set based on specified `skip` and `limit` query params
    """

    if skip and not limit:
        return items[skip:]
    if limit and not skip:
        return items[:limit]
    if limit and skip:
        return items[skip : skip + limit]
    return items


@app.post("/items")
async def create_item(item: Item) -> Item:
    """Add a new item to the list of items"""
    items.append(item.model_dump())
    return item


@app.get("/results")
async def get_results(
    q: Annotated[
        str | None,
        Query(
            min_length=3,
            max_length=50,
            pattern="^This\s.*",
            title="Query string",
            description="Query string for the items to search in the database.",
            alias="item-query",
            deprecated=True,
        ),
    ] = None,
) -> dict[str, str]:
    """Returns an object of results."""

    results: dict[str, str] = {
        "title": "Annotated query params",
        "description": "Query parameter validation using python's Annotated type",
    }
    results.update({"q": q})
    return results


@app.get("/queryParams")
async def get_query_params(
    q: Annotated[
        list[str] | None,
        Query(
            min_length=1,
            max_length=3,
            alias="query",
            title="Query list",
            description="A list containing queries that should match to DB fetch.",
        ),
    ],
):
    query_params = {"q": q}
    return query_params


def check_valid_id(id: str) -> str:
    if not id.startswith(("isbn-", "imdb-")):
        raise ValueError(
            'Invalid ID format, Book ID should start with "isbn-" or "imdb-"'
        )
    return id


@app.get("/book/{book_id}")
async def get_book_number(
    book_id: Annotated[str, AfterValidator(check_valid_id)],
):
    return {
        "book_id": book_id,
    }
