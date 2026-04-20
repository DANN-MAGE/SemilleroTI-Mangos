# 🥭 SemilleroTI — Detección de Mangos con YOLO y API FastAPI

Proyecto de visión artificial para la detección temprana de enfermedades en mangos utilizando el modelo **YOLOv26n** (Ultralytics) y una interfaz web soportada por **FastAPI**. Desarrollado en el marco del **Semillero de Tecnología e Innovación**.

---

## 📁 Estructura del Proyecto

```text
SemilleroTI-Mangos/
├── api/                     # Rutas y configuración de la API FastAPI
│   ├── main.py              # Punto de entrada del servidor
│   └── routers/             # Endpoints (inferencia, historial)
├── core/                    # Configuraciones principales y Base de datos
│   ├── config.py            # Rutas y variables globales
│   └── database.py          # Conexión y gestión de SQLite
├── docs/                    # Documentación técnica
├── models/                  # Modelos entrenados (best.pt)
├── static/                  # Interfaz gráfica (HTML, CSS, JS)
├── data/                    # Imágenes subidas y procesadas
├── mango_detecciones.db     # Base de datos local SQLite (generada automáticamente)
├── requirements.txt         # Dependencias del proyecto
└── README.md                # Este archivo
```

---

## ⚙️ Requisitos

- Python 3.10+
- pip

---

## 🚀 Instalación y Ejecución

**1. Crear y activar el entorno virtual:**
```powershell
python -m venv .venv
.venv\Scripts\activate
```

**2. Instalar dependencias:**
```powershell
pip install -r requirements.txt
```

**3. Lanzar el servidor:**
Estando en la carpeta raíz del proyecto, ejecuta Uvicorn usando el módulo de Python:
```powershell
python -m uvicorn api.main:app --reload
```

**4. Usar la aplicación:**
Abre tu navegador web y dirígete a: **[http://localhost:8000](http://localhost:8000)**

*(La API expone la documentación interactiva en `http://localhost:8000/docs`)*

---

## 🧠 Arquitectura

El sistema ha sido actualizado a la versión **v1.5** para integrar una arquitectura Web moderna que facilita el diagnóstico remoto o en dispositivos centralizados.

| Capa | Tecnología | Función |
|---|---|---|
| **IA / Visión** | YOLOv26n (Ultralytics) | Detección de mangos (sanos/enfermos) |
| **Backend** | FastAPI + Python | Gestión de subida de imágenes e inferencia |
| **Base de Datos** | SQLite | Registro persistente del historial de diagnósticos |
| **Frontend** | HTML5, CSS, Vanilla JS | Interfaz gráfica amigable y responsiva |

> Para detalles sobre la investigación, el modelo y la justificación técnica, consulta la **Documentación Técnica Principal** dentro de la carpeta `docs/`.

---

## 👥 Equipo

Semillero de Tecnología e Innovación — 2026  
Universidad Libre Seccional Barranquilla
