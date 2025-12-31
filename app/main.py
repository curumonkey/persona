from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import logging

# ---- Logging setup ----
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("persona")

# ---- App instance ----
app = FastAPI(title="Persona Frontend")

# ---- Static + Templates ----
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

# ---- Routes ----
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    # Just render index.html; JS inside will call Burrow backend
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/login", response_class=HTMLResponse)
def login_page(request: Request):
    # Render login.html; JS inside will post to Burrow backend /api/v1/auth/token
    return templates.TemplateResponse("login.html", {"request": request})

@app.get("/logout")
def logout():
    # Redirect to login page; frontend JS clears JWT
    logger.info("User logged out")
    return RedirectResponse(url="/login")
