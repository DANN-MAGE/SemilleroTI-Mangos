import cv2
import time
from ultralytics import YOLO
from core.config import MODEL_PATH, CONFIDENCE_THRESHOLD, DEVICE, TRACKER_CONFIG

class MangoVisionGenerator:
    """
    Clase encargada de manejar la lógica de visión artificial y streaming de video.
    Aplica el principio de responsabilidad única separando la inferencia de la API.
    """
    def __init__(self):
        try:
            self.model = YOLO(MODEL_PATH)
            print(f"Modelo cargado exitosamente desde: {MODEL_PATH}")
        except Exception as e:
            print(f"Error cargando modelo desde {MODEL_PATH}: {e}")
            print("El sistema iniciará sin modelo, pero no podrá detectar mangos.")
            self.model = None
            
        self.enfermos_ids = set()
        self.sanos_ids = set()
        self.is_running = False
        self.cap = None
        self.start_time = None
        
    def reset_stats(self):
        self.enfermos_ids.clear()
        self.sanos_ids.clear()
        self.start_time = time.time()
        
    def get_stats(self):
        return {
            "sanos": len(self.sanos_ids),
            "enfermos": len(self.enfermos_ids),
            "total": len(self.sanos_ids) + len(self.enfermos_ids),
            "duracion": time.time() - self.start_time if self.start_time else 0.0
        }

    def process_image(self, image_path):
        """Procesa una única imagen y retorna la imagen anotada y los resultados"""
        if not self.model:
            frame = cv2.imread(image_path)
            return frame, {"sanos": 0, "enfermos": 0, "total": 0}
            
        self.reset_stats()
        frame = cv2.imread(image_path)
        
        results = self.model.predict(
            source=frame, 
            conf=CONFIDENCE_THRESHOLD,
            device=DEVICE,
            verbose=False
        )
        
        sanos = 0
        enfermos = 0
        
        if len(results) > 0 and results[0].boxes is not None:
            boxes = results[0].boxes
            for cls_id in boxes.cls.tolist():
                cls_name = self.model.names[int(cls_id)]
                if cls_name.lower() in ['sano', 'saludable']:
                    sanos += 1
                elif cls_name.lower() == 'enfermo':
                    enfermos += 1
                    
        annotated_frame = results[0].plot()
        return annotated_frame, {"sanos": sanos, "enfermos": enfermos, "total": sanos + enfermos}

    def generate_frames(self, source, is_camera=False):
        """Generador para el streaming Multipart/X-Mixed-Replace de video o cámara"""
        self.is_running = True
        self.reset_stats()
        
        if is_camera:
            self.cap = cv2.VideoCapture(int(source) if str(source).isdigit() else source)
        else:
            self.cap = cv2.VideoCapture(source)
            
        if not self.cap.isOpened():
            self.is_running = False
            return
            
        while self.is_running:
            ret, frame = self.cap.read()
            if not ret:
                break
                
            if self.model:
                # Tracking persistente (evita contar el mismo objeto más de una vez)
                results = self.model.track(
                    source=frame, 
                    conf=CONFIDENCE_THRESHOLD,
                    persist=True,
                    tracker=TRACKER_CONFIG,
                    device=DEVICE,
                    verbose=False
                )
                
                # Extraemos y contamos ids únicos
                if len(results) > 0 and results[0].boxes is not None:
                    boxes = results[0].boxes
                    if boxes.id is not None:
                        for idx, track_id in enumerate(boxes.id.int().tolist()):
                            cls_id = int(boxes.cls[idx].item())
                            cls_name = self.model.names[cls_id]
                            
                            if cls_name.lower() in ['sano', 'saludable']:
                                self.sanos_ids.add(track_id)
                            elif cls_name.lower() == 'enfermo':
                                self.enfermos_ids.add(track_id)
                
                annotated_frame = results[0].plot()
            else:
                annotated_frame = frame
                
            # Codificar a JPEG para streaming HTTP
            ret, buffer = cv2.imencode('.jpg', annotated_frame)
            if ret:
                frame_bytes = buffer.tobytes()
                yield (b'--frame\r\n'
                       b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
                
            # Limitamos ligeramente para no saturar el stream y simular tiempo real
            time.sleep(0.03) 
            
        self.stop()
            
    def stop(self):
        """Detiene el generador y libera recursos"""
        self.is_running = False
        if self.cap:
            self.cap.release()
            self.cap = None

# Instancia global para ser usada por la API
vision_system = MangoVisionGenerator()
