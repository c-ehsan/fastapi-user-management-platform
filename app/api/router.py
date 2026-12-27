#import libraries and create global variables
from fastapi import APIRouter
from app.api.v1.router import router as v1_router


router=APIRouter()
# if in the future we have v2 we can add with this way
router.include_router(v1_router,prefix="/v1")

