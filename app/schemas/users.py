#import libraries and create global variabels
from pydantic import BaseModel, Field,ConfigDict,EmailStr
from datetime import datetime
from shared.enums import UserStatus 


#schemas
#Base Schema
class BaseSchema(BaseModel):
    model_config=ConfigDict(extra="forbid")
    str_strip_whitespace=True


#User Base Schema
class UserBaseSchema(BaseSchema):
    first_name:str=Field(...,min_length=1,max_length=15,description="the first name of the user",title="FirstName")
    last_name:str=Field(...,min_length=1,max_length=20,description="the last name of the user",title="LastName")
    email:EmailStr=Field(...,description="the email of the user",title="Email")
    phone:str=Field(...,min_length=10,max_length=15,description="the phone number of the user",title="PhoneNumber")





#UserResponse Schema
class UserResponseSchema(UserBaseSchema):
    status:UserStatus
    created_at:datetime=Field(...,description="when user created")
    updated_at:datetime=Field(...,description="when user updated")
    last_login_at: datetime | None = None


    
#UserCreate Schema
class UserCreateSchema(UserBaseSchema):
    pass
#UserUpdate Schema
class UserUpdateSchema(UserBaseSchema):
    pass