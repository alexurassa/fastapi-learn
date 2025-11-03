from fastapi import FastAPI
import db
from routers import route_users

description = """
## This app provides some cool APIs

**We love developing APIs**

### This is a sample headline that is underlined
-----------------

Followed by a sample listing:-
- First
- Second
- Third
- Fourth

> A blockquote is written here noting Nelson Mandela

```py
from contextlib import asynccontextmanager
from fastapi import FastAPI


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield
```

And this is an inline code <code>const myFunc = () => "something cool"</code>
"""

tags_with_metadata = [
    {
        "name": "users",
        "description": """
This group contains all APIs that deal with users
> This is a very extensive documentation for all APIs that corresponds to users
""",
        "externalDocs": {
            "name": "UrassaFoundation Documentation",
            "url": "https://docs.urassafoundation.com",
            "description": "Documentation for UrassaFoundation APIs",
        },
    }
]


app = FastAPI(
    lifespan=db.lifespan,
    summary="UrassaFoundation APIs are free and open source APIs aiming at transforming the accessibility of quality information throughout the continent of Africa regarding all the health issues",
    description=description,
    version="v1.0.2",
    contact={
        "name": "Urassa Alex",
        "email": "alex@urassafoundation.com",
        "url": "https://urassafoundation.com",
    },
    terms_of_service="https://www.apache.org/licenses/LICENSE-2.0.txt",
    license_info={
        "name": "Apache License, Version 2.0",
        "url": "https://www.apache.org/licenses/LICENSE-2.0.txt",
    },
    openapi_tags=tags_with_metadata,
    docs_url=None,  # this disables the SwaggerUI Documentation, which  ofcourse we use that for development purposes only
    redoc_url="/v1/redoc",  # This is very good for production use, where the clients will use it to read and use your APIs
)
app.include_router(route_users.router)
