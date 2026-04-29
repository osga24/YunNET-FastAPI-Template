from itertools import count
from pathlib import Path

from fastapi import FastAPI, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

app = FastAPI(title="Todo List Template")


class Todo(BaseModel):
    id: int
    title: str
    completed: bool = False


todo_id_counter = count(1)
todos: list[Todo] = [
    Todo(id=next(todo_id_counter), title="Create first task"),
    Todo(id=next(todo_id_counter), title="Ship FastAPI template"),
]


def get_todo(todo_id: int) -> Todo:
    for todo in todos:
        if todo.id == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")


@app.get("/", response_class=HTMLResponse)
async def index(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"todos": todos},
    )


@app.get("/todos")
async def list_todos() -> list[Todo]:
    return todos


@app.get("/health")
async def healthcheck() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/todos")
async def create_todo(title: str = Form(...)) -> RedirectResponse:
    normalized_title = title.strip()
    if not normalized_title:
        raise HTTPException(status_code=400, detail="Title cannot be empty")

    todo = Todo(id=next(todo_id_counter), title=normalized_title)
    todos.append(todo)
    return RedirectResponse(url="/", status_code=303)


@app.post("/todos/{todo_id}/toggle")
async def toggle_todo(todo_id: int) -> RedirectResponse:
    todo = get_todo(todo_id)
    todo.completed = not todo.completed
    return RedirectResponse(url="/", status_code=303)


@app.post("/todos/{todo_id}/delete")
async def delete_todo(todo_id: int) -> RedirectResponse:
    todo = get_todo(todo_id)
    todos.remove(todo)
    return RedirectResponse(url="/", status_code=303)
