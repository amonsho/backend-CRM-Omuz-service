from typing import Literal, List
from abc import ABC, abstractmethod


class AbstructPermission(ABC):
    student_actions : List[Literal['get_all', 'get_one', 'create', 'update', 'delete']] = None
    teacher_actions : List[Literal['get_all', 'get_one', 'create', 'update', 'delete']] = None

    not_allow_status_code = 403
    
    @abstractmethod
    def has_permission(self, user, action: Literal['get_all', 'get_one', 'create', 'update', 'delete']):
        ...