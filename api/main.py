from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from api.routers import inference, history
from core.database import init_db
from core.config import BASE_DIR

app = FastAPI(title="MangoVision API", description="Sistema de detección temprana de enfermedades en mangos")

@app.on_event("startup")
def on_startup():
    init_db()

# Incluir rutas API
app.include_router(inference.router)
app.include_router(history.router)

# Montar recursos estáticos (HTML, CSS, JS) para la interfaz visual
static_dir = BASE_DIR / "static"
app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")

@app.get("/")
async def root():
    return FileResponse(str(static_dir / "index.html"))
