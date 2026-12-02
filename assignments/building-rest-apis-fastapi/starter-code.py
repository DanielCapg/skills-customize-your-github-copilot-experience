from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI(title="Task API")

tasks = [
    {"id": 1, "title": "Learn FastAPI", "description": "Build a REST API", "completed": False},
]


class Task(BaseModel):
    # Add title, description, and completed fields.
    pass


@app.get("/tasks")
def list_tasks():
    # Return all tasks.
    pass


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    # Find and return the requested task.
    pass


@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task(task: Task):
    # Create a new task with a numeric ID and return it.
    pass


@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):
    # Replace the matching task and return the updated task.
    pass
