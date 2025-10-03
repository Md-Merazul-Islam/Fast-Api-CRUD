from fastapi.responses import JSONResponse
from fastapi import FastAPI, HTTPException, Depends, status
from .models import Base
from .schemas import Todo, TodoCreate, TodoList, TodoUpdate
from .crud import get_todo, get_todos, create_todo, update_todo, count_todos, delete_todo
from .database import engine, get_db
from sqlalchemy.orm import Session
from app.database import engine, Base
from app import models
Base.metadata.create_all(bind=engine)
app = FastAPI(
    title="Todo API",
    description="A simple Todo API built with FastAPI and SQLAlchemy",
    version="1.0.0"
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to the Todo API! Visit /docs for API documentation.",
        "version": "1.0.0",
        "docs_url": "/docs",
        "redoc_url": "/redoc"
    }


@app.get("/health")
async def health_check():
    return {
        "status": status.HTTP_200_OK,
        "success": True,
        "message": "The API is healthy and running smoothly."
    }


@app.post("/todos/", response_model=Todo, status_code=status.HTTP_201_CREATED)
async def create_new_todo(todo: TodoCreate, db: Session = Depends(get_db)):
    return create_todo(db, todo)

@app.get("/todos/", response_model=TodoList)
async def read_todos(db: Session = Depends(get_db)):
    todos = get_todos(db)  # remove skip, limit
    count = count_todos(db)
    return TodoList(todos=todos, total=count)


@app.get("/todos/{todo_id}", response_model=Todo)
async def read_todo(todo_id: int, db: Session = Depends(get_db)):
    db_todo = get_todo(db, todo_id)
    if db_todo is None:
        raise HTTPException(status_code=404, detail="Todo not found", headers={
                            "WWW-Authenticate": "Bearer"})
    return db_todo


@app.put("/todos/{todo_id}", response_model=Todo)
async def update_todo_item(todo_id: int, todo: TodoUpdate, db: Session = Depends(get_db)):
    db_todo = update_todo(db, todo_id, todo)
    if db_todo is None:
        raise HTTPException(status_code=404, detail="Todo not found", headers={
                            "WWW-Authenticate": "Bearer"})
    return db_todo


@app.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo_item(todo_id: int, db: Session = Depends(get_db)):
    success = delete_todo(db, todo_id)
    if not success:
        raise HTTPException(status_code=404, detail="Todo not found", headers={
                            "WWW-Authenticate": "Bearer"})
    return None


@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "status": exc.status_code,
            "success": False,
            "message": exc.detail
        },
        headers=exc.headers
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
