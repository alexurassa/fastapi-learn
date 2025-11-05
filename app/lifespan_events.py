from contextlib import asynccontextmanager
from fastapi import FastAPI, Body
from typing import Annotated


def fake_answer_to_every_number(xvalue: int | float):
    return xvalue * 40


ml_models = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    ml_models["answer_every_number"] = fake_answer_to_every_number
    yield
    print("Clearing the resources")
    ml_models.clear()  # called when app is stopped/upon shutdown


app = FastAPI(lifespan=lifespan)


@app.post("/get-answer")
async def get_answer(value: Annotated[int | float, Body()]) -> dict[str, int | float]:
    result = ml_models["answer_every_number"](value)
    return {"result": result}
