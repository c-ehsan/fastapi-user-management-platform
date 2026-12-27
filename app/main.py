#import libraries and create global variables
from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.api.router import router as api_router
import uvicorn
#Adding some tags to have a guide 
tag_metadata = [
    {
        "name": "Users",
        "description": "Operations related to user management.",
    }
]

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Application startup")

    yield

    print("Application shutdown")


app = FastAPI(
    title="User Management Platform",
    version="1.0.0",
    lifespan=lifespan,
    openapi_tags=tag_metadata,
)

app.include_router(
    api_router,
    prefix="/api"
)

#run server
uvicorn.run(app=app)
