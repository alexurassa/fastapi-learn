from fastapi.testclient import TestClient
import main

client = TestClient(main.app)


def test_read_item_by_id():
    response = client.get("/items/foo", headers={"X-Token": "halloffame"})
    print(response.headers)
    assert response.status_code == 200
    assert response.json() == {
        "id": "foo",
        "name": "Foo",
        "description": "This is my super hero.",
    }


def test_read_item_bad_token():
    response = client.get("/items/foo", headers={"X-Token": "hallofnature"})
    assert response.status_code == 400
    assert response.json() == {"detail": "Invalid X-Token Header"}


def test_read_item_without_token():
    response = client.get("/items/foo")
    assert response.status_code == 422
    assert response.json()["detail"][0]["msg"] == "Field required"


def test_read_item_not_exist():
    response = client.get("/items/waterwaternyash", headers={"X-Token": "halloffame"})
    assert response.status_code == 404
    assert response.json() == {"detail": "Not found"}


def test_posting_valid_item():
    response = client.post(
        "/items",
        headers={"X-Token": "halloffame"},
        json={"id": "fancy", "name": "Fancy", "description": "This is very fancy"},
    )
    assert response.status_code == 200
    assert response.json() == {
        "id": "fancy",
        "name": "Fancy",
        "description": "This is very fancy",
    }


def test_posting_existing_item():
    response = client.post(
        "/items",
        headers={"X-Token": "halloffame"},
        json={
            "id": "foo",
            "name": "The Foo ID Stealers",
            "description": "There goes my stealer",
        },
    )
    assert response.status_code == 400
    assert response.json() == {"detail": "Item already exist"}
