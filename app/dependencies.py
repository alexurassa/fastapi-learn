from fastapi import Header, HTTPException
from typing import Annotated


async def get_token_header(x_token: Annotated[str, Header()]):
    if x_token != "super-fake-x-token":
        raise HTTPException(status_code=400, detail="Invalid X-Token")
    return x_token


async def get_query_token(token: str):
    if token != "jessica":
        raise HTTPException(status_code=400, detail="No jessica token provided")
    yield
