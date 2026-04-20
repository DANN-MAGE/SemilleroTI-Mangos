import sqlite3
from typing import Dict, List, Optional
from datetime import datetime
from core.config import DB_PATH

def init_db():
    """
    Inicializa la base de datos SQLite y crea la tabla sesiones_deteccion si no existe.
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sesiones_deteccion (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha_hora TEXT NOT NULL,
            tipo_entrada TEXT NOT NULL,
            nombre_archivo TEXT,
            total_mangos_detectados INTEGER DEFAULT 0,
            mangos_enfermos INTEGER DEFAULT 0,
            mangos_sanos INTEGER DEFAULT 0,
            duracion_segundos REAL DEFAULT 0.0
        )
    ''')
    conn.commit()
    conn.close()

def save_session(
    tipo_entrada: str,
    nombre_archivo: Optional[str],
    total_detectados: int,
    mangos_enfermos: int,
    mangos_sanos: int,
    duracion_segundos: float
) -> int:
    """
    Guarda el resumen de una sesión de detección en la base de datos.
    Retorna el ID de la sesión insertada.
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    fecha_hora = datetime.now().isoformat()
    
    cursor.execute('''
        INSERT INTO sesiones_deteccion 
        (fecha_hora, tipo_entrada, nombre_archivo, total_mangos_detectados, mangos_enfermos, mangos_sanos, duracion_segundos)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (fecha_hora, tipo_entrada, nombre_archivo, total_detectados, mangos_enfermos, mangos_sanos, duracion_segundos))
    
    session_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return session_id

def update_session(
    session_id: int,
    total_detectados: int,
    mangos_enfermos: int,
    mangos_sanos: int,
    duracion_segundos: float
):
    """
    Actualiza el resumen de una sesión de detección existente en la base de datos.
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        UPDATE sesiones_deteccion 
        SET total_mangos_detectados = ?, mangos_enfermos = ?, mangos_sanos = ?, duracion_segundos = ?
        WHERE id = ?
    ''', (total_detectados, mangos_enfermos, mangos_sanos, duracion_segundos, session_id))
    
    conn.commit()
    conn.close()

def get_recent_sessions(limit: int = 10) -> List[Dict]:
    """
    Obtiene las sesiones más recientes de la base de datos.
    """
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Para retornar diccionarios en lugar de tuplas
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT * FROM sesiones_deteccion 
        ORDER BY fecha_hora DESC 
        LIMIT ?
    ''', (limit,))
    
    rows = cursor.fetchall()
    conn.close()
    
    return [dict(row) for row in rows]

def delete_last_session():
    """
    Elimina el último registro insertado en la base de datos.
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        DELETE FROM sesiones_deteccion 
        WHERE id = (SELECT id FROM sesiones_deteccion ORDER BY id DESC LIMIT 1)
    ''')
    conn.commit()
    conn.close()

def delete_all_sessions():
    """
    Elimina todos los registros de la base de datos.
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('DELETE FROM sesiones_deteccion')
    conn.commit()
    conn.close()
