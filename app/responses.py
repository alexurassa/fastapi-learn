from fastapi import FastAPI, status
from fastapi.responses import JSONResponse, StreamingResponse, FileResponse, Response
from pydantic import BaseModel


class Item(BaseModel):
    name: str | None = None
    size: int | None = None


items: dict[str, Item] = {
    "fighters": {"name": "Fighters", "size": 6},
    "defenders": {"name": "Defenders", "size": 10},
}

app = FastAPI()


@app.put(
    "/items/{item_id}",
    responses={
        201: {"description": "New item created"},
        200: {
            "description": "OK",
            "content": {
                "application/json": {"example": {"name": "Fighters", "size": 10}},
                "application/xml": {
                    "example": {"<?xml doc >" "<Item.name>Fighters</Item.name>"}
                },
            },
        },
    },
    response_model=Item,
)
async def upsert_item(
    item_id: str,
    payload: Item,
):
    if item_id in items:
        existing_item_data = items[item_id]
        existing_item_model = Item(**existing_item_data)
        updates = payload.model_dump(exclude_unset=True)
        existing_item_model.model_copy(update=updates)
        updated_data = existing_item_model.model_dump()
        items[item_id] = updated_data
        return existing_item_model
    else:
        new_data = payload.model_dump()
        items[item_id] = new_data
        return JSONResponse(
            status_code=status.HTTP_201_CREATED, content=Item(**items[item_id])
        )


async def video_streamer():
    with open("./Aquaculture Systems - A Basic Overview.mp4", mode="rb") as video_file:
        yield video_file


@app.get("/stream")
async def stream_video():
    return StreamingResponse(content=video_streamer(), media_type="video/mp4")


@app.get("/file", response_class=FileResponse)
async def get_file():
    file_path = "./Aquaculture Systems - A Basic Overview.mp4"
    response = FileResponse(
        path=file_path,
    )
    response.set_cookie(key="fakesession", value="somefake-session value")
    return response
