from fastapi import APIRouter
from core.database import get_recent_sessions, delete_last_session, delete_all_sessions

router = APIRouter(prefix="/api/history", tags=["history"])

@router.get("/")
async def history(limit: int = 10):
    sessions = get_recent_sessions(limit)
    return {"sessions": sessions}

@router.delete("/last")
async def delete_last():
    delete_last_session()
    return {"status": "success", "message": "Último registro eliminado"}

@router.delete("/all")
async def delete_all():
    delete_all_sessions()
    return {"status": "success", "message": "Todos los registros eliminados"}
