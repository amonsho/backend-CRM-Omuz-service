from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from utils.service import BaseService
from typing import Type, Optional, TypeVar, List
from pydantic import BaseModel
from dependencies.auth import auth_user
from utils.permissions import AbstructPermission
from omuz.models import User
SchemaType = TypeVar("SchemaType", bound=BaseModel)


class AmonRouter:

    def __init__(self, router: APIRouter, db: Session):
        self.router = router
        self.db = db

    def register(
        self,
        url: str,
        service: Type[BaseService],
        response_model: Optional[Type[SchemaType]] = None,
        permission_class: Type[AbstructPermission] = None,
    ):

        schema_add = service.schema_add
        schema_filter = service.schema_filter

        if response_model == None:
            response_model = service.schema_get

        if schema_filter == None:
            @self.router.get(url, response_model=List[response_model], tags=[service.__qualname__])
            def list_(db: Session = Depends(self.db), user: User = Depends(auth_user)):
                if permission_class != None:
                    permission_class().has_permission(user, 'get_all')
                return service(db=db).get_all()
        else:
            @self.router.get(url, response_model=List[response_model], tags=[service.__qualname__])
            def list_f(filters: schema_filter =  Query(...), db: Session = Depends(self.db), user = Depends(auth_user)):
                if permission_class != None:
                    permission_class().has_permission(user, 'get_all')
                return service(db).get_all(filters=filters)
            
        @self.router.post(url, response_model=response_model, tags=[service.__qualname__])
        def create(data: schema_add, db: Session = Depends(self.db), user = Depends(auth_user)):
            if permission_class != None:
                permission_class().has_permission(user, 'create')
            return service(db).create(data)

        @self.router.get(url + '/{id}', response_model=response_model, tags=[service.__qualname__])
        def retrive(id: int, db: Session = Depends(self.db), user = Depends(auth_user)):
            if permission_class != None:
                permission_class().has_permission(user, 'get_one')
            return service(db).get_one(id)
        
        @self.router.delete(url + '/{id}', response_model=response_model, tags=[service.__qualname__])
        def destroy(id: int, db: Session = Depends(self.db), user = Depends(auth_user)):
            if permission_class != None:
                permission_class().has_permission(user, 'delete')
            return service(db).delete(id)
        
        @self.router.put(url + '/{id}', response_model=response_model, tags=[service.__qualname__])
        def update(id: int, data: schema_add, db: Session = Depends(self.db), user = Depends(auth_user)):
            if permission_class != None:
                permission_class().has_permission(user, 'update')
            return service(db).update(id, data)