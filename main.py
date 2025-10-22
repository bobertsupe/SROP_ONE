from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from motor.motor_asyncio import AsyncIOMotorClient

# --- Инициализация приложения ---
app = FastAPI(title="FastAPI + MongoDB WebApp")

templates = Jinja2Templates(directory="templates")

# --- Подключение к MongoDB ---
MONGO_URL = "mongodb://host.docker.internal:27017"
client = AsyncIOMotorClient(MONGO_URL)
db = client["user_database"]
collection = db["users"]


# --- 1. Главная страница ---
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


# --- 2. О проекте ---
@app.get("/about", response_class=HTMLResponse)
async def about(request: Request):
    info = {
        "developer": "Саид Азимов",
        "project": "FastAPI + MongoDB WebApp",
        "description": "Учебный проект с подключением к базе MongoDB."
    }
    return templates.TemplateResponse("about.html", {"request": request, "info": info})


# --- 3. Получение всех пользователей ---
@app.get("/users", response_class=HTMLResponse)
async def list_users(request: Request):
    users_cursor = collection.find({})
    users = await users_cursor.to_list(length=100)
    return templates.TemplateResponse("users.html", {"request": request, "users": users})


# --- 4. Добавление пользователя ---
@app.get("/add", response_class=HTMLResponse)
async def add_form(request: Request):
    return templates.TemplateResponse("add.html", {"request": request})


@app.post("/add", response_class=HTMLResponse)
async def add_user(request: Request, name: str = Form(...), age: int = Form(...)):
    new_user = {"name": name, "age": age}
    await collection.insert_one(new_user)
    return templates.TemplateResponse("success.html", {"request": request, "message": f"Пользователь {name} добавлен."})


# --- 5. Удаление пользователя ---
@app.get("/delete", response_class=HTMLResponse)
async def delete_form(request: Request):
    return templates.TemplateResponse("delete.html", {"request": request})


@app.post("/delete", response_class=HTMLResponse)
async def delete_user(request: Request, name: str = Form(...)):
    result = await collection.delete_many({"name": name})
    if result.deleted_count > 0:
        msg = f"Удалено {result.deleted_count} пользователей с именем {name}."
    else:
        msg = f"Пользователь с именем {name} не найден."
    return templates.TemplateResponse("success.html", {"request": request, "message": msg})
