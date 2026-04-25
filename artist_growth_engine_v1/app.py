from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from jinja2 import Environment, FileSystemLoader
from pathlib import Path
from engine import generate_plan, export_csv, load_config

app = FastAPI(title="Chichii Growth Engine V1")

BASE = Path(__file__).parent
templates = Environment(loader=FileSystemLoader(BASE / "templates"))

last_export = None
last_rows = []

@app.get("/", response_class=HTMLResponse)
def home():
    cfg = load_config()
    tpl = templates.get_template("index.html")
    return tpl.render(config=cfg, rows=last_rows, export_available=last_export is not None)

@app.post("/generate", response_class=HTMLResponse)
def generate(days: int = Form(7), posts_per_day: int = Form(4), song_title: str = Form("")):
    global last_rows, last_export
    last_rows = generate_plan(days=days, posts_per_day=posts_per_day, song_title=song_title.strip() or None)
    last_export = export_csv(last_rows)
    cfg = load_config()
    tpl = templates.get_template("index.html")
    return tpl.render(config=cfg, rows=last_rows, export_available=True)

@app.get("/download")
def download():
    path = BASE / "exports" / "chichii_posting_plan.csv"
    return FileResponse(path, filename="chichii_posting_plan.csv", media_type="text/csv")
