from fastapi import APIRouter, Depends
from utils.router import AmonRouter
from db.db import get_db
from omuz.service import *
from omuz.permissions import *
from dependencies.auth import auth_user
from omuz.schemas import ProfileMeSchemaGet

router = APIRouter()

@router.get('/me', tags=["Profile"], response_model=ProfileMeSchemaGet)
def get_me(user = Depends(auth_user)):
    return user


amon_router = AmonRouter(router, get_db)


amon_router.register('/user'            , UserService           , permission_class=UserPermission)
amon_router.register('/branch'          , BranchService         , permission_class=BranchPermission)
amon_router.register('/student-profile' , StudentProfileService , permission_class=StudentProfilePermission)
amon_router.register('/group'           , GroupService          , permission_class=GroupPermission)
amon_router.register('/teacher-profile' , TeacherProfileService , permission_class=TeacherProfilePermission)
