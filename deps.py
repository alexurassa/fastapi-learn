from fastapi import FastAPI, Depends, Query, Header, HTTPException
from typing import Annotated
from pydantic import BaseModel

app = FastAPI()


class PaginationParams(BaseModel):
    model_config = {"extra": "forbid"}
    skip: int | None = None
    limit: int | None = None


async def pagination_params(params: Annotated[PaginationParams, Query()]):
    params_dict = params.model_dump()
    return params_dict


PaginationDep = Annotated[PaginationParams, Depends(pagination_params)]


@app.get("/items")
async def read_items(pagination: PaginationDep):
    return pagination


class CommonQueryParams:
    def __init__(
        self, q: str | None = None, skip: int | None = 0, limit: int | None = 50
    ):
        self.q = q
        self.skip = skip
        self.limit = limit


CommonQueryParamsDep = Annotated[CommonQueryParams, Depends()]


@app.get("/users")
async def get_users(commons: CommonQueryParamsDep):
    return commons


async def verify_key(x_key: Annotated[str, Header()]):
    if x_key != "super-fake-key":
        raise HTTPException(status_code=400, detail="Invalid X-Key header")
    return x_key


async def verify_token(x_token: Annotated[str, Header()]):
    if x_token != "super-fake-token":
        raise HTTPException(status_code=400, detail="Invalid X-Token")
    return x_token


@app.get("/items_deps", dependencies=[Depends(verify_key), Depends(verify_token)])
async def get_item_deps():
    return [{"item": "Foo"}, {"item": "Bar"}]


class MySuperContextManager:
    def __init__(self, db: str):
        self.db = db

    def __enter__(self):
        self.db

    def __exit__(self):
        self.db.close()

