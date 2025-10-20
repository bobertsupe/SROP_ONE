from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI(title="Demo WebApp на FastAPI")

# Подключаем папку для HTML-шаблонов
templates = Jinja2Templates(directory="templates")

# Фейковые данные (например, как будто из базы)
data_store = [
    {"id": 1, "name": "Ноутбук", "price": 350000},
    {"id": 2, "name": "Монитор", "price": 120000},
    {"id": 3, "name": "Клавиатура", "price": 20000}
]


# --- 1. Главная страница ---
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


# --- 2. О проекте ---
@app.get("/about", response_class=HTMLResponse)
async def about(request: Request):
    info = {
        "developer": "Саид Азимов",
        "project": "FastAPI WebApp",
        "description": "Учебное веб-приложение для демонстрации маршрутов."
    }
    return templates.TemplateResponse("about.html", {"request": request, "info": info})


# --- 3. Страница с данными ---
@app.get("/data", response_class=JSONResponse)
async def get_data():
    return data_store


# --- 4. Страница с формой для добавления данных ---
@app.get("/add", response_class=HTMLResponse)
async def add_form(request: Request):
    return templates.TemplateResponse("add.html", {"request": request})


@app.post("/add", response_class=HTMLResponse)
async def add_item(request: Request, name: str = Form(...), price: int = Form(...)):
    new_item = {"id": len(data_store) + 1, "name": name, "price": price}
    data_store.append(new_item)
    return templates.TemplateResponse("success.html", {"request": request, "item": new_item})
