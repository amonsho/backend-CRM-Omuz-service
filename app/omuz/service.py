from utils.service import BaseService
from fastapi import HTTPException
from omuz.repository import *
from omuz.schemas import *
from omuz.models import User

class UserService(BaseService):
    repo            = UserRepository
    schema_get      = UserSchemaGet
    schema_add      = UserSchemaAdd
    schema_filter   = UserSchemaFilter

    def get_by_phone(self, phone_number) -> User:
        result = self.db.query(self.repo.model).filter(self.repo.model.phone_number == phone_number).first()
        if result == None:
            raise HTTPException(status_code=404, detail='User not found')
        return result
    
    
class BranchService(BaseService):
    repo = BranchRepository
    schema_add = BranchSchemaAdd
    schema_get = BranchSchemaGet

class GroupService(BaseService):
    repo = GroupRepository
    schema_add = GroupSchemaAdd
    schema_get = GroupSchemaGet

class StudentProfileService(BaseService):
    repo = StudentProfileRepository
    schema_add = StudentProfileSchemaAdd
    schema_get = StudentProfileSchemaGet

class TeacherProfileService(BaseService):
    repo = TeacherProfileRepository
    schema_add = TeacherProfileSchemaAdd
    schema_get = TeacherProfileSchemaGet

