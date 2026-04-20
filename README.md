# 🥭 SemilleroTI — Detección de Mangos con YOLO

Proyecto de visión artificial para la detección y clasificación de mangos usando el modelo **YOLOv26n** (ultralytics). Desarrollado en el marco del **Semillero de Tecnología e Innovación**.

---

## 📁 Estructura del proyecto

```
SemilleroTI-Mangos/
├── main.py                  # Script principal de inferencia
├── requirements.txt         # Dependencias del proyecto
├── MangosDataset/           # Dataset de imágenes (ignorado por Git)
├── Yolo26n-model/
│   ├── Entrenamiento-1/
│   │   ├── Modelos-pesos/   # Pesos entrenados (best.pt, last.pt)
│   │   ├── Evaluacion/      # Métricas y resultados de evaluación
│   │   └── resultados/      # Gráficas del entrenamiento
│   └── test/                # Imágenes de prueba
└── .venv/                   # Entorno virtual (ignorado por Git)
```

---

## ⚙️ Requisitos

- Python 3.10+
- pip

---

## 🚀 Instalación

```bash
# 1. Crear entorno virtual
python -m venv .venv

# 2. Activar entorno virtual (Windows)
.venv\Scripts\activate

# 3. Instalar dependencias
pip install -r requirements.txt
```

---

## ▶️ Uso

```bash
python main.py
```

El script carga el modelo entrenado (`Yolo26n-model/Entrenamiento-1/Modelos-pesos/best.pt`), analiza la imagen de prueba y muestra los resultados en una ventana emergente. Las detecciones anotadas se guardan automáticamente en `runs/detect/`.

> Para cambiar la imagen analizada, edita la variable `IMG_PATH` en `main.py`.

---

## 🧠 Modelo

| Parámetro       | Valor                        |
|-----------------|------------------------------|
| Arquitectura    | YOLOv26n (ultralytics)        |
| Entrenamiento   | Entrenamiento-1              |
| Pesos usados    | `best.pt`                    |

---

## 👥 Equipo

Semillero de Tecnología e Innovación — 2026
