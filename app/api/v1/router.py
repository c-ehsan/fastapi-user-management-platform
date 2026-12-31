#import routes -->in this stage we have user_router
from fastapi import APIRouter
from app.api.v1.routes.users import router as users_router

router=APIRouter()

router.include_router(users_router)