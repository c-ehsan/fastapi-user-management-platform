#import libraries and create global variabels
from pydantic import BaseModel, Field


#schemas
#UserBase Schema
class UserBaseSchema(BaseModel):
    pass
#UserResponse Schema
class UserResponseSchema(UserBaseSchema):
    pass
#UserCreate Schema
class UserCreateSchema(UserBaseSchema):
    pass
#UserUpdate Schema
class UserUpdateSchema(UserBaseSchema):
    pass