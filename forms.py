from fastapi import FastAPI, Form
from typing import Annotated
from pydantic import BaseModel, Field

app = FastAPI()


class LoginPayload(BaseModel):
    username: str = Field(min_length=3, max_length=30)
    password: str = Field(min_length=8, max_length=128)


@app.post("/login")
async def login(data: Annotated[LoginPayload, Form()]) -> LoginPayload:
    return data
