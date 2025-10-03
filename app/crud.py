from sqlalchemy.orm import  Session
from sqlalchemy import desc
from .models import Todo
from .schemas import TodoBase, TodoUpdate

def get_todo(db:Session, todo_id:int)->Todo:
   """Fetch a single todo item by its ID."""
   return db.query(Todo).filter(Todo.id==todo_id).first()
 
def get_todos(db:Session, skip:int=0, limit:int=100)->list[Todo]:
  """Fetch multiple todo items with pagination."""
  return db.query(Todo).order_by(desc(Todo.created_at)).offset(skip).limit(limit).all()

def create_todo(db:Session, todo:TodoBase)->Todo:
  """Create a new todo item."""
  db_todo= Todo(
    title = todo.title,
    description = todo.description,
    price = todo.price
  )
  db.add(db_todo)
  db.commit()
  db.refresh(db_todo)
  return db_todo


def update_todo(db:Session, todo_id:int, todo:TodoUpdate)->Todo:
  """"Update an existing todo item."""
  db_todo = get_todo(db, todo_id)
  if not db_todo:
    return None
  
  update_data= todo.model_dump(exclude_unset=True)
  for key, value in update_data.items():
    setattr(db_todo, key, value)
  
  db.commit()
  db.refresh(db_todo)
  return db_todo


def delete_todo(db:Session, todo_id:int)->bool:
  """Delete a todo item by its ID."""
  db_todo = get_todo(db,  todo_id)
  
  if not db_todo:
    return False
  db.delete(db_todo)
  db.commit()
  return True


def count_todos(db:Session)->int:
  """Count the total number of todo items."""
  return db.query(Todo).count()