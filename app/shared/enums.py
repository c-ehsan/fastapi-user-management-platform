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


#user sort field enum 
class UserSortField(str,Enum):
    FIRST_NAME="first_name"
    LAST_NAME="last_name"
    EMAIL="email"
    CREATED_AT="created_at"

#sort order enum
class SortOrder(str, Enum):
    ASC = "asc"
    DESC = "desc"