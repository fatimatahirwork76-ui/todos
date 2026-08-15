from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from supabase import create_client

app = FastAPI()


# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Supabase
url = "https://uhrocmzeksepafmcllin.supabase.co"
key = os.environ.get("SUPABASE_KEY")
supabase = create_client(url, key)


# Todo Model
class Todo(BaseModel):
    title: str
    description: str
    is_completed: bool


# CREATE TODO
@app.post("/todos")
def create_todo(todo: Todo):

    data = {
        "title": todo.title,
        "description": todo.description,
        "is_completed": todo.is_completed
    }

    response = supabase.table("todos").insert(data).execute()

    return response.data


# GET ALL TODOS
@app.get("/todos")
def get_todos():

    response = supabase.table("todos").select("*").execute()

    return response.data


# UPDATE TODO
@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, todo: Todo):

    data = {
        "title": todo.title,
        "description": todo.description,
        "is_completed": todo.is_completed
    }

    response = supabase.table("todos").update(data).eq(
        "id", todo_id
    ).execute()

    return response.data


# DELETE TODO
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):

    response = supabase.table("todos").delete().eq(
        "id", todo_id
    ).execute()

    return response.data