from fastapi import FastAPI, Header
from typing import Annotated
from pydantic import BaseModel

app = FastAPI()


class APIHeader(BaseModel):
    model_config = {"extra": "forbid"}
    user_agent: str | None = None
    version: str | None = "v1"


@app.get("/header-params")
async def get_header_params(api_header: Annotated[APIHeader, Header()]):
    results = api_header.model_dump_json()
    return results


@app.get("/duplicate-headers")
async def get_duplicate_headers(x_token: Annotated[list[str], Header()]):
    return {"x_token": x_token[0].split(",")}
