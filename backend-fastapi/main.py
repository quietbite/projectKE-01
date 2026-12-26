from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.responses import FileResponse
app = FastAPI()
@app.get("/")
def read_root():
    html_content = "<h2>I like your moving moving</h2>"
    return HTMLResponse(content=html_content)
#uvicorn main:app --reload
@app.get("/about")
def about():
    return  {"mess": "info"}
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