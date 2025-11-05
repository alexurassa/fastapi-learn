from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.testclient import TestClient


items: dict[str, dict] = {}


@asynccontextmanager
async def lifespan_event(app: FastAPI):
    items.setdefault("foo", {"name": "Foo"})
    items.setdefault("bar", {"name": "Bar"})
    yield
    items.clear()


app = FastAPI(lifespan=lifespan_event)


@app.get("/items/{item_id}")
async def read_item(item_id: str):
    return items[item_id]


def test_read_items():
    # simulation before the application starts
    assert items == {}

    # simulation after application started
    with TestClient(app) as client:
        assert items == {"foo": {"name": "Foo"}, "bar": {"name": "Bar"}}

        response = client.get("/items/foo")
        assert response.status_code == 200
        assert response.json() == {"name": "Foo"}

        # After the request is done the items will still be there
        assert items == {"foo": {"name": "Foo"}, "bar": {"name": "Bar"}}

    # simulation after closing the app
    assert items == {}
