#import libraries and create global variables
from sqlalchemy import Column,String,Integer,DateTime,func,Enum as sql_enum,UniqueConstraint
from app.core.database import Base
from app.shared.enums import UserStatus




#models 
class UserModel(Base):
    __tablename__="users"
    __table_args__ = (
        UniqueConstraint(
            "email",
            name="unique_users_email"
        ),
        UniqueConstraint(
            "phone",
            name="unique_users_phone"
        ),
    )

    id=Column(Integer,primary_key=True,autoincrement=True)
    first_name=Column(String(length=15),nullable=False)
    last_name=Column(String(length=20),nullable=False)
    email=Column(String(length=255),nullable=False)
    phone=Column(String(length=15),nullable=False)
    status=Column(sql_enum(UserStatus,name="user_status",values_callable=lambda enum_cls: [
            item.value for item in enum_cls
        ]),nullable=False,default=UserStatus.ACTIVE,server_default=UserStatus.ACTIVE.value)
    created_at=Column(DateTime,server_default=func.now(),nullable=False)
    updated_at=Column(DateTime,server_default=func.now(),onupdate=func.now(),nullable=False)
    last_login_at=Column(DateTime(timezone=True),nullable=True)







