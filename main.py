# main.py
from fastapi import FastAPI, UploadFile, File, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
import os, shutil

from dotenv import load_dotenv
load_dotenv()

from loaders import load_file_to_text
from rag_with_genai import query_rag


app = FastAPI()
templates = Jinja2Templates(directory="templates")
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    path = os.path.join(UPLOAD_DIR, file.filename)
    with open(path, "wb") as buf:
        shutil.copyfileobj(file.file, buf)
    text = load_file_to_text(path)
    # split text in reasonable chunks (e.g., every 1000 chars)
    chunks = [text[i:i+1000] for i in range(0, len(text), 1000)]
    result = query_rag(chunks, "Retrieve all financial fields and a quick summary.")
    return JSONResponse({"result": result})
