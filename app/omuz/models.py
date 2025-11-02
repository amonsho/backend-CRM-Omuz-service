from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text, Enum as SqlEnum, Date
from sqlalchemy.orm import relationship, DeclarativeBase
from datetime import datetime
from enum import Enum


class BaseModel(DeclarativeBase):
    id          = Column(Integer, primary_key=True, index=True, autoincrement=True)
    created_at  = Column(DateTime, default=datetime.now)
    updated_at  = Column(DateTime, default=datetime.now, onupdate=datetime.now)


class BlackListedToken(BaseModel):
    __tablename__ = "blacklisted_tokens"
    token = Column(String, nullable=False,)


class User(BaseModel):
    __tablename__ = "user"

    full_name       = Column(String, nullable=False)
    phone_number    = Column(String, unique=True, nullable=False)
    password        = Column(String, nullable=False)
    birth_date      = Column(Date, nullable=True)
    address         = Column(String, nullable=True)
    is_superuser    = Column(Boolean, default=False)
    is_student      = Column(Boolean, nullable=True, default=None)

    student_profile = relationship("StudentProfile", back_populates="user", uselist=False)
    teacher_profile = relationship("TeacherProfile", back_populates="user", uselist=False)

class BaseNamedModel(BaseModel):
    __abstract__ = True
    name = Column(String, nullable=False)


class Branch(BaseNamedModel):
    __tablename__ = "branch"


    student_profile = relationship("StudentProfile", back_populates="branch")

class TeacherProfile(BaseModel):
    __tablename__ = "teacher_profile"
    
    user_id         = Column(Integer, ForeignKey('user.id', ondelete="CASCADE"), unique=True)
    user            = relationship("User", back_populates="teacher_profile")
    group           = relationship("Group", back_populates="teacher_profile")

class Group(BaseNamedModel):
    __tablename__ = "group"

    teacher_profile_id  = Column(Integer, ForeignKey('teacher_profile.id', ondelete="CASCADE"), unique=True)
    student_profile     = relationship("StudentProfile", back_populates="group")
    teacher_profile     = relationship("TeacherProfile", back_populates="group", uselist=False)

class StudentProfile(BaseModel):
    __tablename__ = "student_profile"

    group_id    = Column(Integer, ForeignKey('group.id', ondelete="CASCADE"), unique=True)
    branch_id   = Column(Integer, ForeignKey('branch.id', ondelete="CASCADE"), unique=True)
    user_id     = Column(Integer, ForeignKey('user.id', ondelete="CASCADE"), unique=True)
    user        = relationship("User", back_populates="student_profile")

    group       = relationship("Group", back_populates="student_profile")
    branch      = relationship("Branch", back_populates="student_profile")

