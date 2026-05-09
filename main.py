from datetime import datetime

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(
        request=request, name="index.html", context={"ano_actual": datetime.now().year},
    )


@app.get("/Nandrolona", response_class=HTMLResponse)
async def Nandrolona(request: Request):
    return templates.TemplateResponse(
        request=request, name="Nandrolona.html", context={"ano_actual": datetime.now().year},
    )


@app.get("/Testosterona", response_class=HTMLResponse)
async def Testosterona(request: Request):
    return templates.TemplateResponse(
        request=request, name="Testosterona.html", context={"ano_actual": datetime.now().year},
    )

@app.get("/Oxandrolona", response_class=HTMLResponse)
async def Oxandrolona(request: Request):
    return templates.TemplateResponse(
        request=request, name="Oxandrolona.html", context={"ano_actual": datetime.now().year},
    )

@app.get("/Stanozolol", response_class=HTMLResponse)
async def Stanozolol(request: Request):
    return templates.TemplateResponse(
        request=request, name="Stanozolol.html", context={"ano_actual": datetime.now().year},
    )