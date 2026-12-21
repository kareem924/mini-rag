from fastapi import FastAPI, APIRouter
import os
router = APIRouter(
    prefix="/api/v1",
    tags=["api_v1"],
)

@router.get("/")
async def read_root():
    app_name = os.getenv("APP_NAME", "Default App")
    app_version = os.getenv("APP_VERSION")
    return {"Hello": "World", "App Name": app_name, "app version":app_version}