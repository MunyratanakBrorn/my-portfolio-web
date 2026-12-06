from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, PlainTextResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

import content

BASE = Path(__file__).parent

app = FastAPI(title=content.SITE["name"], docs_url=None, redoc_url=None)
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")
templates = Jinja2Templates(directory=BASE / "templates")


def render(request: Request, template: str, active: str, title: str, **ctx):
    return templates.TemplateResponse(
        request,
        template,
        {"site": content.SITE, "active": active, "title": title, **ctx},
    )


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return render(
        request,
        "home.html",
        "home",
        content.SITE["name"],
        terminal=content.TERMINAL,
        stats=content.STATS,
        projects=content.PROJECTS[:3],
        products=content.SHOP[:3],
    )


@app.get("/shop", response_class=HTMLResponse)
async def shop(request: Request):
    return render(request, "shop.html", "shop", "Shop", items=content.SHOP)


@app.get("/projects", response_class=HTMLResponse)
async def projects(request: Request):
    return render(request, "projects.html", "projects", "Projects", items=content.PROJECTS)


@app.get("/skills", response_class=HTMLResponse)
async def skills(request: Request):
    return render(request, "skills.html", "skills", "Skills", groups=content.SKILLS)


@app.get("/about", response_class=HTMLResponse)
async def about(request: Request):
    return render(request, "about.html", "about", "About", about=content.ABOUT)


@app.get("/health", response_class=PlainTextResponse)
async def health():
    return "ok"
