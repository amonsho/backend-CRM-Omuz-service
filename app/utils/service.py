from typing             import Type, TypeVar
from abc                import ABC, abstractmethod
from pydantic           import BaseModel
from utils.repository   import AbstractRepository
from sqlalchemy.orm     import Session
from fastapi            import HTTPException
from sqlalchemy.exc     import IntegrityError

SchemaType = TypeVar("SchemaType", bound=BaseModel)

class AbstractService(ABC):
    
    @abstractmethod
    def get_all(self, filters: dict = None):
        ...
    @abstractmethod
    def get_one(self, pk: int):
        ...
    @abstractmethod
    def create(self):
        ...
    @abstractmethod
    def update(self):
        ...
    @abstractmethod
    def delete(self):
        ...


class BaseService(AbstractService):
    repo            :Type[AbstractRepository] = None
    schema_get      :SchemaType = None
    schema_add      :SchemaType = None
    schema_filter   :SchemaType = None



    def __init__(self, db: Session, **kwargs):
        self.db = db
        self.kwargs = kwargs

        if self.repo == None or self.schema_get == None:
            raise ValueError("repo and schema_get must be defined in subclasses")
        
        self._repo = self.repo(db)



    def get_all(self, filters: SchemaType=None):
        filters_dict = filters.model_dump(exclude_unset=True, exclude_none=True) if filters else None
        return self._repo.get_all(filters_dict)
        
    def get_one(self, pk):
        result = self._repo.get_one(pk)
        if not result:
            raise HTTPException(status_code=404, detail=f"{self.repo.model.__name__} not found with {self.repo.lookup_field} = {pk}")
        return result

    def create(self, data: SchemaType):
        if not isinstance(data, self.schema_add):
            raise TypeError(f"Expected an instance of {self.schema_add.name}, got {type(data).name}")
        data_dict = data.model_dump()

        try:

            result = self._repo.create(data_dict)
            self.db.commit()
            return self.schema_get.model_validate(result)
        
        except ValueError as e:
            self.db.rollback()
            raise HTTPException(400, detail=str(e)) from e
        except IntegrityError as e:
            self.db.rollback()
            raise HTTPException(400, detail=str(e)) from e
        

    def delete(self, lookup_value):
        try:
            result = self._repo.delete(lookup_value)
            if not result:
                raise HTTPException(status_code=404, detail=f"{self.repo.model.__name__} not found with {self.repo.lookup_field} = {lookup_value}")
            return self.schema_get.model_validate(result)
        finally:
            self.db.commit()

    def update(self, lookup_value, data: SchemaType):
        if not isinstance(data, self.schema_add):
            raise TypeError(f"Expected an instance of {self.schema_add.name}, got {type(data).name}")
        data_dict = data.model_dump()
        try:

            result = self._repo.update(lookup_value, data_dict)
            if not result:
                raise HTTPException(status_code=404, detail=f"{self.repo.model.__name__} with {self.repo.lookup_field} = {lookup_value} not found")
            self.db.commit()
            return result

        except ValueError as e:
            self.db.rollback()
            raise HTTPException(400, detail=str(e)) from e
