from typing import Optional, List, Union
from datetime import date
from passlib.hash import pbkdf2_sha256
from pydantic import BaseModel, model_validator, Field



class BaseSchemaGet(BaseModel):

    class Config:
        from_attributes = True


class UserSchemaGet(BaseSchemaGet):
    id: int
    full_name: Optional[str] = None
    phone_number: str
    # password: str
    birth_date: date
    address: str = None
    is_superuser: bool
    is_student: Optional[bool] = None


class UserSchemaAdd(BaseModel):
    full_name: Optional[str] = None
    phone_number: str
    password: str
    birth_date: date
    address: str = None
    is_superuser: bool
    is_student: Optional[bool] = None

    @model_validator(mode="after")
    def custom_validate(self):
        self.password = pbkdf2_sha256.hash(self.password)
        return self


class UserSchemaFilter(BaseModel):
    phone_number: Optional[str] = None
    is_student: Optional[bool] = None


class BranchSchemaAdd(BaseModel):
    name: str


class BranchSchemaGet(BaseSchemaGet):
    id: int
    name: str


class GroupSchemaAdd(BaseModel):
    name: str
    teacher_profile_id :int


class GroupSchemaGet(BaseSchemaGet):
    id: int
    name: str


class StudentProfileSchemaGet(BaseSchemaGet):
    id: int
    user: UserSchemaGet
    group: GroupSchemaGet
    branch: BranchSchemaGet


class StudentProfileSchemaAdd(BaseModel):
    group_id: int
    branch_id: int
    user_id: int

class TeacherProfileSchemaAdd(BaseModel):
    user_id :int

class TeacherProfileSchemaGet(BaseSchemaGet):
    user    :UserSchemaGet
    group   :List[GroupSchemaGet]



class ProfileMeSchemaGet(UserSchemaGet):
    student_profile :Optional[StudentProfileSchemaGet] = Field(default=None, exclude=True)
    teacher_profile :Optional[TeacherProfileSchemaGet] = Field(default=None, exclude=True)

    profile: Optional[Union[StudentProfileSchemaGet, TeacherProfileSchemaGet]] = None

    @model_validator(mode="after")
    def custom_validate(self):
        if self.is_student == True:
            self.profile = self.student_profile
        elif self.is_student == False:
            self.profile = self.teacher_profile

        return self