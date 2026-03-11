import strawberry
from typing import List
from .models import Todo
from .database import SessionLocal

@strawberry.type
class TodoType:
    id: int
    title: str 
    completed: bool

@strawberry.type
class Query:

    @strawberry.field
    def todos(self) -> List[TodoType]:
        db = SessionLocal()
        todos = db.query(Todo).all()

        return [
            TodoType(
                id=t.id,
                title=t.title,
                completed=t.completed
            )
            for t in todos
        ]
    
@strawberry.type
class Mutation:

    @strawberry.mutation
    def create_todo(self, title: str) -> TodoType:
        db = SessionLocal()

        todo = Todo(title=title, completed=False)

        db.add(todo)
        db.commit()
        db.refresh(todo)

        return TodoType(
            id=todo.id,
            title=todo.title,
            completed=todo.completed
        )

    @strawberry.mutation
    def update_todo(self, id: int, completed: bool) -> TodoType:

        db = SessionLocal()

        todo = db.query(Todo).filter(Todo.id==id).first()

        todo.completed = True

        db.commit()
        db.refresh(todo)

        return TodoType(
            id=todo.id,
            title=todo.title,
            completed=todo.completed
        )
    
    @strawberry.mutation
    def delete_todo(self, id: int) -> bool:

        db = SessionLocal()

        todo = db.query(Todo).filter(Todo.id==id).first()

        db.delete(todo)
        db.commit()

        return True
    