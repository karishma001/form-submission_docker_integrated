from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from pymongo import MongoClient
import os
app = FastAPI()

# Setup templates directory
templates = Jinja2Templates(directory="templates")

# MongoDB connection
MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017/")

client = MongoClient(MONGO_URL)
db = client["form_db"]
collection = db["users"]

# Serve static files (optional, remove if no static files)
#app.mount("/static", StaticFiles(directory="static"), name="static")

# GET: Show form
@app.get("/", response_class=HTMLResponse)
async def read_form(request: Request):
    return templates.TemplateResponse("form.html", {"request": request})

# POST: Handle form submission
@app.post("/submit")
async def submit_form(
    name: str = Form(...),
    role: str = Form(...),
    age: int = Form(...)
):
    data = {"name": name, "role": role, "age": age}
    inserted = collection.insert_one(data)
    # Redirect to home page after submission
    return RedirectResponse(url="/", status_code=303)
