from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional
from decimal import Decimal

#create input 
class TodoBase(BaseModel):
  title: str
  description: Optional[str] = None
  price :Decimal

class TodoCreate(TodoBase):
  pass
  

#update korar jonno 
class TodoUpdate(TodoBase):
  title : Optional[str] = None
  description : Optional[str] = None
  price : Optional[Decimal] = None
  is_complete : Optional[int] = None

  
  
class Todo(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    description: Optional[str] = None
    price: Decimal
    is_complete: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
class TodoList(BaseModel):
  total: int
  todos: list[Todo]


