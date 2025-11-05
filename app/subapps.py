from fastapi import FastAPI

app = FastAPI()


@app.get("/app")
async def main_app():
    return {"message": "Hello world from main app"}


subapi = FastAPI()


@subapi.get("/sub")
async def get_subapp():
    return {"message": "Hello world from sub application"}


app.mount("/subapi", subapi)
