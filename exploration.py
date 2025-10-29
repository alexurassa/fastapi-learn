from fastapi import FastAPI, Body
from typing import Annotated
from pydantic import BaseModel, Field, HttpUrl

app = FastAPI()


class Image(BaseModel):
    name: str
    url: HttpUrl


class Item(BaseModel):
    name: str = Field(examples=["Foo"])
    description: str | None = Field(max_length=300, examples=["A really nice food"])
    price: float = Field(ge=0, examples=[9.932])
    tax: float = Field(ge=0, examples=[0.43])
    image: Image | None = Field(
        None, examples=[{"name:": "img1", "url": "https://example.com/images/img1.jpg"}]
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Wireless Bluetooth Headphones",
                    "description": "High-quality wireless headphones with noise cancellation and 30-hour battery life",
                    "price": 89.99,
                    "tax": 7.20,
                    "image": {
                        "url": "https://example.com/images/headphones.jpg",
                        "alt_text": "Black wireless headphones",
                    },
                },
                {"name": "Basic Notebook", "price": 3.50, "tax": 0.28},
            ]
        },
    }


@app.put("/items/{item_id}")
async def update_item(
    item_id: str,
    item: Annotated[
        Item,
        Body(
            openapi_examples={
                "normal": {
                    "summary": "A normal example",
                    "description": "A **normal** item works correctly.",
                    "value": {
                        "name": "Foo",
                        "description": "A very nice Item",
                        "price": 35.4,
                        "tax": 3.2,
                    },
                },
                "converted": {
                    "summary": "An example with converted data",
                    "description": "FastAPI can convert price `strings` to actual `numbers` automatically",
                    "value": {
                        "name": "Bar",
                        "price": "35.4",
                    },
                },
                "invalid": {
                    "summary": "Invalid data is rejected with an error",
                    "value": {
                        "name": "Baz",
                        "price": "thirty five point four",
                    },
                },
            },
        ),
    ],
):
    results = {"item_id": item_id, "item": item}
    return results


@app.post("/items")
async def create_multiple_images(images: list[Image]) -> list[Image]:
    return images


@app.post("/index-weights")
async def create_index_weights(weights: dict[int, float]) -> dict[int, float]:
    return weights
