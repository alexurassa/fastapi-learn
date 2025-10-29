from pydantic import BaseModel, PositiveInt, ValidationError
from datetime import datetime


class User(BaseModel):
    id: int
    name: str = "John Doe"
    signup_ts: datetime | None = None
    tastes: dict[str, PositiveInt]


external_data = {
    "id": 123,
    "na,me": "Omari",
    "signup_ts": datetime.now(),
    "tastes": {"sweet": 7, "cabbage": "1", "wine": 3},
}
user = User(**external_data)


if __name__ == "__main__":
    print(user.id)
    print(user.name)
    print(user.tastes)

    try:
        user2 = User(**{'id': 'invalid id', 'tastes': {}})
        print(user2.name)
    except ValidationError as e:
        print(e.errors())



async def read_results(results: list[int]) -> list[int]:
    return results

@app.get('/burges/')
async def get_burgers():
    burgers = await get_burgers()
    return burgers