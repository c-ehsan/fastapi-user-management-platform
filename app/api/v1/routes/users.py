#this page we write routes project
from fastapi import APIRouter,status
from app.schemas.users import UserBaseSchema , UserCreateSchema , UserResponseSchema , UserUpdateSchema

router=APIRouter(prefix="/users",tags=["Users"])



# POST /
@router.post("/",status_code=status.HTTP_201_CREATED)
async def create_user():
    pass
    

# GET /
@router.get("/",status_code=status.HTTP_200_OK)
async def retrieve_users_list():
    pass

# GET /{user_id}
@router.get("/{user_id}",status_code=status.HTTP_200_OK)
async def retrieve_user_by_id(user_id:int):
    pass

# PUT /{user_id}
@router.put("/{user_id}",status_code=status.HTTP_200_OK)
async def update_user(user_id:int):
    pass

# DELETE /{user_id}
@router.delete("/{user_id}",status_code=status.HTTP_200_OK)
async def delete_user(user_id:int):
    pass






