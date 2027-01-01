#this page we write routes project
from fastapi import APIRouter,status,Depends,HTTPException,Query,Path
from app.schemas.users import UserBaseSchema , UserCreateSchema , UserResponseSchema , UserUpdateSchema,UserListResponseSchema,PaginationSchema
from app.models.user import UserModel
from app.shared.enums import UserStatus,UserType,SortOrder,UserSortField
from sqlalchemy.orm import Session
from app.core.database import database
from sqlalchemy.exc import IntegrityError
from sqlalchemy import or_


router=APIRouter(prefix="/users",tags=["Users"])



# POST /
@router.post("/",status_code=status.HTTP_201_CREATED,response_model=UserResponseSchema)
async def create_user(request:UserCreateSchema,db:Session=Depends(database.get_db)):
    user_obj=UserModel(**request.model_dump())
    try:
        db.add(user_obj)
        db.commit()
        db.refresh(user_obj)

        return user_obj

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email or phone number already exists"
        )

    

# GET /
@router.get("/",status_code=status.HTTP_200_OK,response_model=UserListResponseSchema)
async def retrieve_users_list(
    page:int=Query(...,gt=0,description="The current page number."),
    limit:int=Query(...,gt=0,le=100,description="The maximum number of users returned per page"),
    search:str|None=Query(None,min_length=1,description="Search users by first name, last name or email."),
    status_filter:UserStatus|None=Query(None,alias="status",description="Filter users by account status."),
    sort:UserSortField | None = Query(None,description="Field used to sort users."),
    order:SortOrder|None=Query(None,description="order users by asc or desc"),
    db:Session=Depends(database.get_db)):


    query=db.query(UserModel)
    #search
    if search and search.strip():
        search_pattern=f"%{search.strip()}%"

        query=query.filter(
            or_(
                UserModel.first_name.ilike(search_pattern),
                UserModel.last_name.ilike(search_pattern),
                UserModel.email.ilike(search_pattern),
            )
        )
    #implement status filter
    if status_filter is not None:
        query=query.filter(
            UserModel.status==status_filter
        )


    
    #calculate total users
    total=query.count()
    #calculate pages
    pages=(total+limit-1)//limit


    #implement sorting and ordering 
    sort_fields = {
    UserSortField.FIRST_NAME: UserModel.first_name,
    UserSortField.LAST_NAME: UserModel.last_name,
    UserSortField.EMAIL: UserModel.email,
    UserSortField.CREATED_AT: UserModel.created_at,
    }



    if sort is not None:
        sort_column=sort_fields[sort]

        if order==SortOrder.ASC:
            query=query.order_by(
                sort_column.asc(),
                UserModel.id.asc()
            )
        else:
            query=query.order_by(
                sort_column.desc(),
                UserModel.id.desc())

    else:
        query = query.order_by(UserModel.id.asc())





    #pagination
    users=query.limit(limit).offset((page-1)*limit).all()


    return {
            "results":users,
            "pagination": {
            "page": page,
            "limit": limit,
            "total": total, 
            "pages": pages
            }
        }

    

# GET /{user_id}
@router.get("/{user_id}",status_code=status.HTTP_200_OK,response_model=UserResponseSchema)
async def retrieve_user_by_id(user_id:int=Path(gt=0),db:Session=Depends(database.get_db)):
    user_obj=db.query(UserModel).filter_by(id=user_id).one_or_none()
    if user_obj:
        return user_obj

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"user was not found")




# PUT /{user_id}
@router.put("/{user_id}",status_code=status.HTTP_200_OK,response_model=UserResponseSchema)
async def update_user(request:UserUpdateSchema,user_id:int,db:Session=Depends(database.get_db)):
    user_obj=db.query(UserModel).filter_by(id=user_id).one_or_none()
    if user_obj is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    try:
        update_data = request.model_dump()

        for field, value in update_data.items():
            setattr(user_obj, field, value)

        db.commit()
        db.refresh(user_obj)

        return user_obj

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email or phone number already exists"
        )
 

# DELETE /{user_id}
@router.delete("/{user_id}",status_code=status.HTTP_200_OK,response_model=UserResponseSchema)
async def delete_user(user_id:int,db:Session=Depends(database.get_db)):
    user_obj=db.query(UserModel).filter_by(id=user_id).one_or_none()
    print(user_obj)
    if user_obj:
        db.delete(user_obj)
        db.commit()
        return user_obj

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="couldnt found user")








