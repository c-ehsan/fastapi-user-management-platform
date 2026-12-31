#import enum library
from enum import Enum

#user types enum
class UserType(str,Enum):
    admin="ADMIN"
    manager="MANAGER"
    user="USER"



#user status enum
class UserStatus(str,Enum):
    ACTIVE="active"
    INACTIVE="inactive"
