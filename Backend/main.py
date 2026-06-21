from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

from database import engine
from models import Base

Base.metadata.create_all(bind=engine)

app = FastAPI(title="StreamDare")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

challenges = []

# Encontra a pasta frontend automaticamente
frontend_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "frontend"))

# Permite que o HTML encontre o CSS/JS na nova rota
app.mount("/streamdare/static", StaticFiles(directory=frontend_path), name="static")

# ROTA PRINCIPAL: Quando digitas /streamdare, ele abre o teu site
@app.get("/streamdare")
def serve_streamdare():
    return FileResponse(os.path.join(frontend_path, "index.html"))

# Rotas da API (mantêm-se iguais)
@app.get("/challenges")
def get_challenges():
    return challenges

@app.post("/challenge")
def create_challenge(challenge: dict):
    challenges.append(challenge)
    return {"success": True, "challenge": challenge}
