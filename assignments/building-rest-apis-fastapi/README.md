# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a small REST API using FastAPI that manages an in-memory collection of tasks. Students will practice defining routes, handling request data, and returning appropriate HTTP responses.

## 📝 Tasks

### 🛠️ Create a FastAPI Application

#### Description
Start with the provided `starter-code.py` and define a FastAPI application that serves task data stored in memory.

#### Requirements
Completed program should:

- Import and create a `FastAPI` application.
- Define an in-memory list of task dictionaries.
- Define a `Task` Pydantic model with `title`, `description`, and `completed` fields.
- Run the application locally with `uvicorn starter-code:app --reload`.

### 🛠️ Add Task Listing and Retrieval

#### Description
Add endpoints that allow a client to list tasks and retrieve one task by ID.

#### Requirements
Completed program should:

- Add a `GET /tasks` endpoint that returns all tasks.
- Add a `GET /tasks/{task_id}` endpoint that returns one task.
- Return a `404` response with a clear detail message when a task ID does not exist.
- Example request:
  ```text
  GET /tasks/1
  ```

### 🛠️ Create and Update Tasks

#### Description
Complete the API with endpoints for creating and updating tasks.

#### Requirements
Completed program should:

- Add a `POST /tasks` endpoint that accepts a `Task` model and returns the created task.
- Assign a new numeric ID to each created task.
- Add a `PUT /tasks/{task_id}` endpoint that updates an existing task.
- Return `404` for an ID that does not exist.
- Return `201` for a successful `POST` request.

### 🛠️ Stretch: Filter Completed Tasks

#### Description
Enhance the task list endpoint with an optional query parameter.

#### Requirements
Completed program should:

- Accept an optional `completed` query parameter on `GET /tasks`.
- Return only completed tasks when `completed=true`.
- Return only incomplete tasks when `completed=false`.
- Return all tasks when the parameter is omitted.
