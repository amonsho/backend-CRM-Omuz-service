from abc import ABC, abstractmethod
from sqlalchemy import Table
from sqlalchemy.orm import Session
from typing import TypeVar
from pydantic import BaseModel
from sqlalchemy.orm.attributes import InstrumentedAttribute
from sqlalchemy import insert, select, delete, update
from sqlalchemy import inspect
from fastapi import HTTPException


SchemaType = TypeVar("SchemaType", bound=BaseModel)

class AbstractRepository(ABC):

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

class SqlAlchemyRepository(AbstractRepository):
    model           :Table = None
    lookup_field    :str = 'id'

    def __init__(self, db: Session):
        self.db = db

        if self.model == None:
            raise ValueError("model must be defined in subclasses")


    def get_all(self, filters: dict = None):
        stmt = select(self.model)
        if filters:
            for field, value in filters.items():
                if hasattr(self.model, field):
                    stmt = stmt.where(getattr(self.model, field) == value)
        return self.db.execute(stmt).scalars().all()
    
    def get_one(self, pk):
        return self.db.query(self.model).filter(getattr(self.model, self.lookup_field) == pk).first()
    
    def create(self, data: dict):
        many_to_many_data = {}

        for field in data.copy():
            attr = getattr(self.model, field, None)
            if isinstance(attr, InstrumentedAttribute) and hasattr(attr.property, "secondary"):
                many_to_many_data[field] = data.pop(field)

        self._check_foreign_keys(data)

        stmt = insert(self.model).values(**data).returning(self.model)
        res =  self.db.execute(stmt)
        instance = res.scalar_one()

        if instance:
            for field, values in many_to_many_data.items():
                attr = getattr(self.model, field)
                related_model = attr.property.mapper.class_
                related_objects = self.db.execute(
                    select(related_model).where(related_model.id.in_(values))
                )
                setattr(instance, field, related_objects.scalars().all())


        return instance
    
    def _check_foreign_keys(self, data: dict):
        mapper = inspect(self.model)

        for column in mapper.columns:
            if column.foreign_keys:
                fk_column_name = column.name
                fk_value = data.get(fk_column_name)

                if fk_value is not None:
                    fk = list(column.foreign_keys)[0]
                    target_table = fk.column.table
                    target_column = fk.column

                    stmt = select(target_table).where(target_column == fk_value)
                    res = self.db.execute(stmt)
                    found = res.first()

                    if not found:
                        raise ValueError(f"ForeignKey constraint failed: {fk_column_name}={fk_value} does not exist in {target_table.name}")
    
    def delete(self, lookup_value):
        
        stmt = (
            delete(self.model)
            .where(getattr(self.model, self.lookup_field) == lookup_value)
            .returning(self.model)
        )            
        res = self.db.execute(stmt)
        return res.scalar_one_or_none()
    
    def update(self, lookup_value, data: dict):
        many_to_many_data = {}
        for field in data.copy():
            attr = getattr(self.model, field, None)
            if isinstance(attr, InstrumentedAttribute) and hasattr(attr.property, "secondary"):
                many_to_many_data[field] = data.pop(field)

        self._check_foreign_keys(data)

        stmt = (
            update(self.model)
            .where(getattr(self.model, self.lookup_field) == lookup_value)
            .values(**data)
            .returning(self.model)
        )
        res = self.db.execute(stmt)
        instance = res.scalar_one_or_none()

        if instance:
            for field, values in many_to_many_data.items():
                attr = getattr(self.model, field)
                related_model = attr.property.mapper.class_
                related_objects = self.db.execute(
                    select(related_model).where(related_model.id.in_(values))
                )
                setattr(instance, field, related_objects.scalars().all())
                
        return instance