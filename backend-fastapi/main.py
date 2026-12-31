from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.responses import FileResponse
from fastapi import HTTPException
from datetime import datetime
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/")
def read_root():
    html_content = "<h2>I like your moving moving</h2>"
    return HTMLResponse(content=html_content)
#uvicorn main:app --reload
@app.get("/about")
def about():
    return  {"user": "tasks"}
@app.get("/date")
def date():
    data = "26.12.2026"
    return HTMLResponse(content=data)
@app.get("/page")
def page():
    return FileResponse("index.html")
@app.get("/users/{id}")
def users(id: int):
    return HTMLResponse(f"твой айди: {id}")
@app.get("/users/{id}/{balance}")
def users(balance: float):

    return HTMLResponse(f"your balance :{balance}")
tasks = [{"id": 1, "name": "Поздравить всех с праздниками", "done": True},
         {"id": 2, "name": "Досмотреть overgeard", "done": True},
         {"id": 3, "name": "Провести тренировку", "done": False},
         {"id": 4, "name": "Провести созвон в 20:30", "done": False},
         {"id": 5, "name": "Сходить на прогулку", "done": False}]
next_task_id = 6
users = [{"id": 1, "name": "Егор"},
         {"id": 2, "name": "Кирилл"}]
next_user_id = 3

@app.get("/tasks")
def get_tasks():
    rows = ""
    for task in tasks:
        status = "выполнено" if task["done"] else "не выполнено"
        rows += f"<li>{task['name']} — {status}</li>"
    #return f"<h2>Мои задачи</h2><ul>{rows}</ul>"
    return tasks

@app.get("/users")
def get_users():
    rows = ""
    for user in users:
        rows += f"<li>{user['id']} — {user['name']}</li>"
    #return f"<h2>Пользователи</h2><ul>{rows}</ul>"
    return users

@app.get("/time", response_class=HTMLResponse)
def get_time():
    return f"<h3>{datetime.now().isoformat()}</h3>"

@app.get("/tasks/search")
def get_tasks_bysearch(q:str ):
    query = q.lower()
    return [task for task in tasks if query in task["name"].lower()]

@app.post("/tasks")
def post_tasks(name):
    global next_task_id
    new_task = {"id": next_task_id, "name": name, "done": False}
    tasks.append(new_task)
    next_task_id += 1
    return new_task

@app.post("/users")
def create_users(name: str):
    global next_user_id
    new_user = {"id": next_user_id, "name": name}
    users.append(new_user)
    next_user_id += 1
    return new_user

@app.put("/tasks/{task_id}")
def change_task(task_id: int, name: str, done: bool):
    for task in tasks:
        if task["id"] == task_id:
            task["name"] = name
            task["done"] = done
            return task
    raise HTTPException(status_code = 404)

@app.put("/users/{user_id}")
def change_users(user_id: int, name: str):
    for user in users:
        if user["id"] == user_id:
            user["name"] = name
            return user
    raise HTTPException(status_code = 404, detail="Не знайшли хлопца")

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for i, item in enumerate(tasks):
        if item["id"] == task_id:
            tasks.pop(i)
            return {"message": "Задача была удалена"}
    raise HTTPException(status_code=404, detail="Не знайшли task")

@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    for i,user in enumerate(users):
        if user["id"] == user_id:
            users.pop(i)
            return users
    raise HTTPException(status_code=404, detail="Не знайшли хлопца")
