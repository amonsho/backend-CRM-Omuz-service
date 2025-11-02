from utils.repository import SqlAlchemyRepository
from omuz.models import *


class UserRepository(SqlAlchemyRepository):
    model = User

class BranchRepository(SqlAlchemyRepository):
    model = Branch

class GroupRepository(SqlAlchemyRepository):
    model = Group

class StudentProfileRepository(SqlAlchemyRepository):
    model = StudentProfile


class TeacherProfileRepository(SqlAlchemyRepository):
    model = TeacherProfile

    