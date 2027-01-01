#import libraries and create global variabels
from pydantic import BaseModel, Field,ConfigDict,EmailStr
from datetime import datetime
from app.shared.enums import UserStatus 
from typing import List
from app.validators.regex_patterns import ValidationPatterns
#schemas
#Base Schema
class BaseSchema(BaseModel):
    model_config=ConfigDict(str_strip_whitespace=True,extra="forbid")



#Pagination Schema
class PaginationSchema(BaseModel):
    page:int=Field(...,gt=0,description="The current page number.")
    limit:int=Field(...,gt=0,le=100,description="The maximum number of users returned per page")
    total:int=Field(...,ge=0,description="total pages number")
    pages:int=Field(...,ge=0,description="which pages")
    
#User Base Schema
class UserBaseSchema(BaseSchema):
    first_name:str=Field(...,min_length=1,max_length=15,pattern=ValidationPatterns.name,description="the first name of the user",title="FirstName")
    last_name:str=Field(...,min_length=1,max_length=20,pattern=ValidationPatterns.lastname,description="the last name of the user",title="LastName")
    email:EmailStr=Field(...,description="the email of the user",pattern=ValidationPatterns.email,title="Email")
    phone:str=Field(...,min_length=10,max_length=15,pattern=ValidationPatterns.phone,description="the phone number of the user",title="PhoneNumber")





#UserResponse Schema
class UserResponseSchema(UserBaseSchema):
    id:int=Field(...,description="unique id of the user")
    status:UserStatus
    created_at:datetime=Field(...,description="when user created")
    updated_at:datetime=Field(...,description="when user updated")
    last_login_at: datetime | None = None

class UserListResponseSchema(BaseModel):
    pagination:PaginationSchema
    results:List[UserResponseSchema]

    
#UserCreate Schema
class UserCreateSchema(UserBaseSchema):
    pass
#UserUpdate Schema
class UserUpdateSchema(UserBaseSchema):
    pass
