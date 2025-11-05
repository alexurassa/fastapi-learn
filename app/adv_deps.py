from typing import Annotated
from fastapi import FastAPI, Depends

app = FastAPI()


class FixedContentQueryChecker:
    def __init__(self, fixed_content: str):
        self.fixed_content = fixed_content

    def __call__(self, q: str | None = ""):
        if q:
            return self.fixed_content in q
        return False


checker = FixedContentQueryChecker(
    "urassa"
)  # Init the obj with a fixed content `urassa`


@app.get("/checker")
async def query_checker(fixed_content_included: Annotated[bool, Depends(checker)]):
    return {"fixed_content_in_query": fixed_content_included}
