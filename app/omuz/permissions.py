from utils.permissions import AbstructPermission
from fastapi import HTTPException
from omuz.models import User
from typing import Literal


class BaseOmuzPermission(AbstructPermission):

    def has_permission(self, user: User, action: Literal['get_all', 'get_one', 'create', 'update', 'delete']):
        print(user.is_superuser)
        if user.is_superuser:
            return True
        elif user.is_student == True:
            if action in self.student_actions:
                return True
            raise HTTPException(status_code=self.not_allow_status_code)
        
        elif user.is_student == False:
            if action in self.teacher_actions:
                return True
            raise HTTPException(status_code=self.not_allow_status_code)
        else:
            raise HTTPException(status_code=self.not_allow_status_code)


class BranchPermission(BaseOmuzPermission):
    student_actions = ['get_one', 'get_all']
    teacher_actions = ['get_one', 'get_all']

class UserPermission(BaseOmuzPermission):
    student_actions = ['get_all']
    teacher_actions = ['get_all', 'get_one', 'update']

class GroupPermission(BaseOmuzPermission):
    student_actions = ['get_all', 'get_one']
    teacher_actions = ['get_all', 'get_one', 'update']

class StudentProfilePermission(BaseOmuzPermission):
    student_actions = ['get_all', 'get_one']
    teacher_actions = ['get_all', 'get_one']


class TeacherProfilePermission(BaseOmuzPermission):
    student_actions = ['get_all', 'get_one']
    teacher_actions = ['get_all', 'get_one', 'update']