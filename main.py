import random
import string

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi import Request


app = FastAPI()
templates= Jinja2Templates(directory="templates")

def generatepass():
    letters = random.sample(string.ascii_letters, 4)
    digits = random.sample(string.digits, 3)
    symbols = random.sample("!@#$%^&*()", 3)
    password_list = letters + digits + symbols
    random.shuffle(password_list)
    final_pass = ''.join(password_list)
    
    return final_pass

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "password":""})

@app.get("/generate", response_class=HTMLResponse)
def generate_password(request: Request):
    password = generatepass()
    return templates.TemplateResponse("index.html", {"request": request, "password": password})

