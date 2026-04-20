import os
from pathlib import Path

# Directorio base del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent

# Rutas importantes
MODELS_DIR = BASE_DIR / "models"
MODEL_PATH = MODELS_DIR / "best.pt"

# Si por alguna razon el modelo no se movió exitosamente, intentamos usar la ruta original de respaldo
if not MODEL_PATH.exists():
    BACKUP_MODEL_PATH = BASE_DIR / "Yolo26n-model" / "Entrenamiento-1" / "Modelos-pesos" / "best.pt"
    if BACKUP_MODEL_PATH.exists():
        MODEL_PATH = BACKUP_MODEL_PATH

DATA_DIR = BASE_DIR / "data"
# Crear carpeta de datos si no existe
DATA_DIR.mkdir(parents=True, exist_ok=True)

# Base de datos SQLite
DB_PATH = BASE_DIR / "mango_detecciones.db"

# Configuración del Tracker y YOLO
CONFIDENCE_THRESHOLD = 0.70
DEVICE = "cpu"  # Restricción explícita a CPU como solicita la documentación
TRACKER_CONFIG = "botsort.yaml"  # Tracker de Ultralytics recomendado para persistencia de IDs
