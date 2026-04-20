from fastapi import APIRouter, UploadFile, File
from fastapi.responses import StreamingResponse, JSONResponse
import shutil
import cv2
import base64
import asyncio
from core.vision import vision_system
from core.database import save_session, update_session
from core.config import DATA_DIR

router = APIRouter(prefix="/api/inference", tags=["inference"])

# Estado de la sesión actual
current_session_info = {
    "tipo_entrada": None,
    "nombre_archivo": None,
    "session_id": None
}

async def db_update_task(session_id: int):
    """Tarea en segundo plano que actualiza la base de datos cada 2 segundos"""
    # Esperamos hasta 5 segundos para que el generador del stream inicie
    for _ in range(10):
        if vision_system.is_running:
            break
        await asyncio.sleep(0.5)
        
    while vision_system.is_running and current_session_info["session_id"] == session_id:
        stats = vision_system.get_stats()
        update_session(
            session_id=session_id,
            total_detectados=stats["total"],
            mangos_enfermos=stats["enfermos"],
            mangos_sanos=stats["sanos"],
            duracion_segundos=stats["duracion"]
        )
        await asyncio.sleep(2)

@router.post("/start_camera")
async def start_camera():
    vision_system.stop()
    current_session_info["tipo_entrada"] = "camara"
    current_session_info["nombre_archivo"] = None
    current_session_info["session_id"] = save_session("camara", None, 0, 0, 0, 0.0)
    
    asyncio.create_task(db_update_task(current_session_info["session_id"]))
    return {"status": "success", "message": "Camera ready"}

@router.post("/start_video")
async def start_video(file: UploadFile = File(...)):
    vision_system.stop()
    file_path = DATA_DIR / file.filename
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    current_session_info["tipo_entrada"] = "video"
    current_session_info["nombre_archivo"] = file.filename
    current_session_info["session_id"] = save_session("video", file.filename, 0, 0, 0, 0.0)
    
    asyncio.create_task(db_update_task(current_session_info["session_id"]))
    return {"status": "success", "message": "Video uploaded", "filename": file.filename}

@router.get("/stream")
async def stream_video():
    if current_session_info["tipo_entrada"] == "camara":
        source = 0
        is_camera = True
    elif current_session_info["tipo_entrada"] == "video":
        source = str(DATA_DIR / current_session_info["nombre_archivo"])
        is_camera = False
    else:
        return JSONResponse(status_code=400, content={"error": "No input source selected"})
        
    return StreamingResponse(
        vision_system.generate_frames(source, is_camera=is_camera),
        media_type="multipart/x-mixed-replace; boundary=frame"
    )

@router.get("/stats")
async def get_stats():
    return vision_system.get_stats()

@router.post("/stop")
async def stop_inference():
    stats = vision_system.get_stats()
    vision_system.stop()
    
    if current_session_info["session_id"] is not None:
        update_session(
            session_id=current_session_info["session_id"],
            total_detectados=stats["total"],
            mangos_enfermos=stats["enfermos"],
            mangos_sanos=stats["sanos"],
            duracion_segundos=stats["duracion"]
        )
        session_id = current_session_info["session_id"]
        current_session_info["tipo_entrada"] = None
        current_session_info["nombre_archivo"] = None
        current_session_info["session_id"] = None
        return {"status": "success", "message": "Session saved", "session_id": session_id}
    return {"status": "success", "message": "Stopped without saving (no active session)"}

@router.post("/process_image")
async def process_image(file: UploadFile = File(...)):
    vision_system.stop()
    file_path = DATA_DIR / file.filename
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    annotated_frame, stats = vision_system.process_image(str(file_path))
    
    ret, buffer = cv2.imencode('.jpg', annotated_frame)
    img_str = base64.b64encode(buffer).decode('utf-8')
    
    session_id = save_session(
        tipo_entrada="imagen",
        nombre_archivo=file.filename,
        total_detectados=stats["total"],
        mangos_enfermos=stats["enfermos"],
        mangos_sanos=stats["sanos"],
        duracion_segundos=0.0
    )
    
    return {
        "status": "success", 
        "stats": stats, 
        "session_id": session_id,
        "image": img_str
    }
