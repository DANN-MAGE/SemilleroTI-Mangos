# Detección Temprana de Enfermedades Fitopatológicas en Cultivos de Mango mediante Visión Artificial

> **Documentación Técnica Principal — v1.2**
> Semillero TI · Ingeniería de Sistemas · Universidad Libre Seccional Barranquilla
> Evento: EDESI XXIII 2026 · Nodo Atlántico · RedCOLSI

---

## Tabla de Contenidos

1. [Resumen Ejecutivo](#1-resumen-ejecutivo)
2. [Contexto y Justificación](#2-contexto-y-justificación)
3. [Planteamiento del Problema](#3-planteamiento-del-problema)
4. [Objetivos](#4-objetivos)
5. [Marco Teórico](#5-marco-teórico)
6. [Arquitectura del Sistema](#6-arquitectura-del-sistema)
7. [Stack Tecnológico](#7-stack-tecnológico)
8. [Pipeline de Procesamiento](#8-pipeline-de-procesamiento)
9. [Modelo de IA: YOLO26n](#9-modelo-de-ia-yolo26n)
10. [Alcance de Detección Actual](#10-alcance-de-detección-actual)
11. [Metodología](#11-metodología)
12. [Resultados Preliminares](#12-resultados-preliminares)
13. [Limitaciones y Trabajo Futuro](#13-limitaciones-y-trabajo-futuro)
14. [Conclusiones](#14-conclusiones)
15. [Equipo de Investigación](#15-equipo-de-investigación)
16. [Referencias](#16-referencias)

---

## 1. Resumen Ejecutivo

Este proyecto desarrolla un **prototipo funcional de bajo costo** para la detección temprana de enfermedades fitopatológicas en cultivos de mango, orientado a productores rurales colombianos. El sistema utiliza el modelo de detección de objetos **YOLO26n**, ejecutándose sobre una **Raspberry Pi 4** sin requerir conectividad a internet.

> **Nota sobre hardware:** El proyecto cuenta con una cámara de profundidad Intel RealSense D435, pero en esta versión del prototipo **no se hace uso de sus capacidades de profundidad**. La adquisición de imágenes se realiza únicamente a través del canal RGB estándar, evitando sobreprocesamiento innecesario en esta fase.

**Alcance actual (v1.2):** clasificación binaria entre **mangos sanos** y **mangos enfermos**, sin distinción de enfermedad específica. Este enfoque simplificado prioriza la robustez del sistema en condiciones reales de campo antes de escalar hacia la identificación multi-clase de patologías (Antracnosis, Bacteriosis, Cenicilla).

| Atributo | Detalle |
|---|---|
| **Sensor principal** | Cámara RGB (Intel RealSense D435 en modo RGB, sin profundidad activa) |
| **Modelo de IA** | YOLO26n (detección binaria: sano / enfermo) |
| **Plataforma de inferencia** | Raspberry Pi 4 (edge computing, sin internet) |
| **Tiempo de inferencia** | < 5 segundos por imagen |
| **Enfermedades objetivo (futuro)** | Antracnosis, Bacteriosis, Cenicilla |

---

## 2. Contexto y Justificación

### 2.1 El problema agrícola

La agricultura colombiana aporta aproximadamente el **7 % del PIB** y genera el **16 % del empleo nacional**. El sector hortofrutícola, y en particular el cultivo de mango, es uno de los más vulnerables a las fitopatologías. Según la **FAO**, entre el 20 % y el 40 % de los cultivos mundiales se pierden anualmente por plagas y enfermedades.

La detección tardía de estas enfermedades obliga a intervenciones masivas con agroquímicos que:

- Incrementan los costos operativos para el productor.
- Afectan la sostenibilidad ambiental de los suelos agrícolas.
- Reducen la calidad y competitividad del producto en mercados internacionales.

### 2.2 Brecha tecnológica

Los métodos de diagnóstico convencionales presentan limitaciones estructurales:

| Método | Limitación Principal |
|---|---|
| Inspección visual humana | El patógeno ya ha comprometido tejido significativo cuando los síntomas son visibles |
| PCR / Microscopía | Lento, costoso e inaccesible para pequeños productores rurales |
| Cultivos selectivos de laboratorio | Requiere infraestructura especializada y tiempo de espera prolongado |

### 2.3 Oportunidad tecnológica

La visión artificial y la inteligencia artificial han emergido como herramientas con alto potencial diagnóstico en contextos agrícolas. Van der Heijden et al. (2022) documentaron que los modelos basados en redes neuronales superan consistentemente a los enfoques clásicos en clasificación de imágenes foliares. Paulus (2019) demostró que el fenotipado 3D de plantas permite capturar deformaciones foliares sutiles imposibles de detectar en imágenes 2D convencionales.

### 2.4 Contribución académica

El proyecto aporta al paradigma de la **Agricultura 4.0** y a la línea de investigación de Ingeniería de Sistemas / Agrotecnología del Semillero TI, contribuyendo con un prototipo validado en condiciones reales de campo.

---

## 3. Planteamiento del Problema

El mango es uno de los cultivos hortofrutícolas de mayor importancia económica en Colombia, siendo particularmente vulnerable a enfermedades fúngicas y bacterianas como:

- **Antracnosis** — causada por *Colletotrichum gloeosporioides*
- **Bacteriosis** — causada por *Xanthomonas campestris*
- **Cenicilla** — causada por *Oidium mangiferae*

El diagnóstico convencional basado en inspección visual humana presenta limitaciones estructurales: cuando el agricultor logra identificar los síntomas de forma visible, el patógeno ya ha comprometido una fracción considerable del tejido vegetal, limitando las opciones terapéuticas y forzando la aplicación masiva de pesticidas.

**Pregunta de investigación:** ¿Es posible desarrollar un sistema automatizado de bajo costo que detecte fitopatologías en etapas tempranas —cuando los síntomas aún no son perceptibles a simple vista— integrando sensores de profundidad con modelos de inteligencia artificial capaces de operar directamente en campo?

---

## 4. Objetivos

### 4.1 Objetivo General

Desarrollar un prototipo de sistema de detección temprana de fitopatologías en cultivos de mango utilizando el modelo **YOLO26n**, capaz de **detectar y clasificar mangos sanos y enfermos** en condiciones reales de campo sin depender de conectividad a internet.

### 4.2 Objetivos Específicos

1. Realizar una revisión sistemática de arquitecturas de redes neuronales convolucionales y algoritmos de visión artificial aplicados al diagnóstico fitopatológico, con énfasis en modelos YOLO y sus variantes ligeras.

2. Diseñar y construir la arquitectura de hardware del prototipo, seleccionando la plataforma de procesamiento más adecuada para inferencia en campo.

3. Desarrollar el pipeline de preprocesamiento de imágenes RGB y la integración con el modelo de detección mediante OpenCV.

4. Entrenar y validar el modelo **YOLO26n** para detección binaria (sano / enfermo) sobre conjuntos de datos especializados e imágenes propias de mango, evaluando precisión, sensibilidad y F1-score.

5. Ejecutar pruebas de campo en cultivos de mango para evaluar el desempeño del prototipo y ajustar hiperparámetros según los resultados obtenidos.

---

## 5. Marco Teórico

### 5.1 Fitopatologías en cultivos de mango

Las fitopatologías son enfermedades causadas por agentes bióticos (hongos, bacterias, virus) o abióticos que afectan la morfología y productividad de los cultivos. El diagnóstico convencional se basa en observación visual y técnicas de laboratorio como PCR y microscopía, métodos lentos y costosos para el productor rural.

### 5.2 Visión por computadora en agricultura

La visión por computadora procesa imágenes de tejidos vegetales extrayendo características de color, textura y morfología. Las redes neuronales convolucionales (CNN) han revolucionado este diagnóstico, permitiendo clasificar patologías con alta precisión mediante algoritmos de inteligencia artificial adaptados al contexto agrícola.

### 5.3 Hardware de captura disponible

El proyecto cuenta con la cámara **Intel RealSense D435**, un sensor RGB-D estéreo capaz de capturar imagen de color y mapa de profundidad a 30 fps. Sin embargo, en esta versión del prototipo **únicamente se utiliza el canal RGB** de la cámara. El uso de profundidad y análisis 3D (nubes de puntos, fenotipado volumétrico) queda reservado para versiones futuras del sistema, cuando la clasificación binaria haya sido validada de forma robusta en campo.

### 5.4 Edge Computing en agricultura

La tendencia actual apunta hacia arquitecturas ligeras y eficientes que permiten inferencia en tiempo real en dispositivos de campo (*edge computing*) sin depender de conectividad a la nube (Heliyon, 2024). Esto es crítico para aplicaciones en zonas rurales con acceso limitado a internet.

### 5.5 Familia de modelos YOLO

**YOLO (You Only Look Once)** es una familia de arquitecturas de detección de objetos en tiempo real que ha evolucionado significativamente desde su concepción. Se distingue por realizar la detección en una única pasada por la red (*single-pass detection*), lo que la hace especialmente adecuada para inferencia en hardware de recursos limitados.

La variante **YOLO26n** (nano) fue seleccionada para este proyecto por las siguientes razones:

| Característica | Relevancia para el proyecto |
|---|---|
| Arquitectura ultra-ligera (nano) | Inferencia viable en Raspberry Pi 4 sin GPU |
| Alta velocidad de inferencia | < 5 segundos por imagen en hardware de campo |
| Soporte para detección de objetos | Adecuado para localizar y clasificar mangos sano/enfermo |
| Bajo consumo de memoria | Compatible con los 8 GB RAM de la Raspberry Pi 4 |
| Entrenamiento por transferencia (transfer learning) | Reduce los datos etiquetados necesarios |

### 5.6 Transfer Learning en escenarios con datos limitados

Hati y Singh (2023) destacan el papel del aprendizaje por transferencia en escenarios con datos etiquetados limitados, característica típica de estudios agronómicos. Preentrenar YOLO26n y ajustar finamente (*fine-tuning*) con imágenes de mango propias de la región Caribe colombiana valida la viabilidad técnica del enfoque.

---

## 6. Arquitectura del Sistema

```
┌─────────────────────────────────────────────────────────┐
│                  CAPA DE ADQUISICIÓN                    │
│     Cámara RGB (Intel RealSense D435 — solo canal RGB)  │
│              Stream RGB: 1280×720 @ 30fps               │
└────────────────────────┬────────────────────────────────┘
                         │ USB 3.0
┌────────────────────────▼────────────────────────────────┐
│               CAPA DE PREPROCESAMIENTO                  │
│  - Captura de frame RGB con OpenCV                      │
│  - Redimensionado al tamaño de entrada del modelo       │
│  - Normalización de color básica                        │
└────────────────────────┬────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────┐
│            CAPA DE INFERENCIA — YOLO26n                 │
│  Detección Binaria:                                     │
│       ✅ MANGO SANO       🔴 MANGO ENFERMO              │
│  Confianza mínima: 0.70                                 │
│  Tiempo de inferencia objetivo: < 5 segundos            │
└────────────────────────┬────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────┐
│             CAPA DE PRESENTACIÓN                        │
│  - Score de confianza y clase predicha                  │
│  - Visualización con bounding box anotado               │
│  - Registro de resultados en JSON local                 │
│  - (Futuro) Dashboard móvil para agricultor             │
└─────────────────────────────────────────────────────────┘

      Plataforma de ejecución: Raspberry Pi 4 (8 GB RAM)
      Sistema operativo: Raspberry Pi OS (64-bit)
      Sin conectividad a internet requerida en campo
```

---

## 7. Stack Tecnológico

### 7.1 Hardware

| Componente | Especificación | Rol |
|---|---|---|
| **Intel RealSense D435** | Sensor RGB-D estéreo, 30fps — **usado solo en modo RGB** | Captura de imagen RGB |
| **Raspberry Pi 4** | ARM Cortex-A72, 8 GB LPDDR4, USB 3.0 | Plataforma de inferencia en campo |
| **Carcasa y soporte** | Impresión 3D / estructura modular | Montaje en campo |
| **Batería portátil** | 20.000 mAh, salida 5V/3A | Autonomía en campo |

### 7.2 Software

| Componente | Versión | Función |
|---|---|---|
| **Python** | 3.10+ | Lenguaje principal del pipeline |
| **OpenCV** | 4.8+ | Captura de cámara, preprocesamiento y visualización |
| **YOLO26n** | Ultralytics | Modelo de detección binaria (sano / enfermo) |
| **PyTorch** | 2.x (ARM build) | Backend de inferencia del modelo |
| **NumPy** | Latest stable | Operaciones matriciales |
| **Raspberry Pi OS** | 64-bit Bookworm | Sistema operativo de la plataforma de campo |

### 7.3 Conjuntos de datos

| Dataset | Fuente | Uso |
|---|---|---|
| **PlantVillage** | Penn State University (Kaggle) | Preentrenamiento y transfer learning |
| **Imágenes propias** | Cultivos de mango, región Caribe colombiana | Fine-tuning y validación en campo |
| **Augmented dataset** | Aumentación con rotaciones, flips, variación de brillo | Generalización del modelo |

---

## 8. Pipeline de Procesamiento

### Fase 1 — Captura y adquisición

```python
import cv2

# Captura de imagen RGB desde la cámara (cualquier fuente compatible con OpenCV)
cap = cv2.VideoCapture(0)  # índice 0 = primer dispositivo de cámara conectado
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

ret, frame = cap.read()
if not ret:
    raise RuntimeError("No se pudo capturar imagen desde la cámara.")
```

> **Nota:** La Intel RealSense D435 es reconocida por OpenCV como un dispositivo de cámara estándar (UVC). No se requiere el SDK de RealSense para este modo de operación.

### Fase 2 — Preprocesamiento básico

1. **Redimensionado** — ajuste al tamaño de entrada del modelo.
2. **Normalización de color** — conversión BGR→RGB para compatibilidad con Ultralytics.
3. **Validación de frame** — descarte de frames vacíos o corruptos.

### Fase 3 — Inferencia con YOLO26n

```python
from ultralytics import YOLO

# Carga del modelo entrenado para detección binaria de mangos
model = YOLO("yolo26n_mango.pt")

# Inferencia sobre el frame capturado
results = model.predict(
    source=frame,
    conf=0.70,        # Umbral mínimo de confianza
    imgsz=640,        # Tamaño de entrada del detector
    device="cpu"      # Ejecución en CPU (Raspberry Pi 4)
)

# Visualización de bounding boxes y etiquetas sobre el frame
annotated_frame = results[0].plot()
```

### Fase 4 — Salida y registro

- Visualización del frame anotado con clase predicha (`sano` / `enfermo`) y nivel de confianza.
- Registro de resultados en archivo JSON local con timestamp y metadata de la detección.
- (Futuro) Exportación a dashboard web / aplicación móvil para el agricultor.

---

## 9. Modelo de IA: YOLO26n

### 9.1 ¿Por qué YOLO26n?

YOLO26n es la variante **nano** de la familia YOLO26, diseñada para despliegue en dispositivos de borde (*edge devices*) con recursos computacionales limitados. Sus características principales son:

- **Arquitectura ultra-ligera** — optimizada para inferencia eficiente en CPU.
- **Cabeza de detección ligera** — reducción drástica de parámetros respecto a variantes más grandes.
- **Soporte nativo para detección de objetos** — permite localizar y clasificar mangos simultáneamente con bounding boxes.
- **Velocidad en CPU** — inferencia viable en ARM Cortex-A72 (Raspberry Pi 4).

### 9.2 Configuración de entrenamiento

| Hiperparámetro | Valor |
|---|---|
| **Arquitectura** | YOLO26n (tarea: detección de objetos) |
| **Clases** | 2 — `sano`, `enfermo` |
| **Tamaño de imagen de entrada** | 640 × 640 px |
| **Épocas** | 150 (con early stopping, paciencia = 20) |
| **Batch size** | 32 |
| **Optimizador** | SGD con momentum 0.937 |
| **Learning rate inicial** | 0.01 (con cosine annealing) |
| **Transfer learning** | Pesos preentrenados YOLO26n base |
| **Aumentación de datos** | Flip H, variación HSV, mosaic, scale |

### 9.3 Métricas de evaluación

El rendimiento del modelo se evaluará con las siguientes métricas:

| Métrica | Descripción | Meta |
|---|---|---|
| **Accuracy** | Proporción de predicciones correctas | > 85 % |
| **Precision** | TP / (TP + FP) por clase | > 80 % |
| **Recall / Sensibilidad** | TP / (TP + FN) por clase | > 80 % |
| **F1-Score** | Media armónica de Precision y Recall | > 0.80 |
| **Tiempo de inferencia** | Latencia por imagen en Raspberry Pi 4 | < 5 s |

> **Nota crítica sobre Recall:** En el contexto de detección de enfermedades agrícolas, los **falsos negativos** (clasificar como sano un mango enfermo) son más costosos que los falsos positivos. Por esta razón, el Recall para la clase `enfermo` tiene mayor peso en la optimización del modelo que la Precision.

---

## 10. Alcance de Detección Actual

### 10.1 Detección binaria: Sano / Enfermo

En la **versión actual (v1.2)** del sistema, el modelo YOLO26n realiza exclusivamente una **detección binaria con bounding boxes**:

```
┌──────────────────────────────────────────────┐
│           DIAGNÓSTICO DEL SISTEMA            │
│                                              │
│   Entrada: Frame RGB de cámara / imagen      │
│                                              │
│   Salida:                                    │
│     ✅ MANGO SANO      (confianza: 0.70+)    │
│        → Sin intervención inmediata          │
│                                              │
│     🔴 MANGO ENFERMO   (confianza: 0.70+)    │
│        → Alerta al agricultor                │
│        → Registro para seguimiento           │
└──────────────────────────────────────────────┘
```

### 10.2 Decisión de diseño: ¿Por qué binario?

La decisión de limitar el alcance actual a la clasificación binaria responde a criterios de ingeniería fundamentados:

1. **Volumen de datos:** La clasificación multi-clase (Antracnosis vs. Bacteriosis vs. Cenicilla) requiere un corpus de imágenes etiquetadas por clase de enfermedad significativamente mayor. El dataset propio de la región Caribe colombiana aún está en expansión.

2. **Robustez en campo primero:** Un clasificador binario con alta confianza en condiciones variables de iluminación es más valioso para el agricultor que un clasificador multi-clase con baja precisión.

3. **Validación del pipeline completo:** El alcance binario permite verificar la integración correcta de todos los componentes del sistema (sensor, preprocesamiento, segmentación, inferencia) antes de incrementar la complejidad del modelo.

4. **Tiempo de inferencia:** Mantener la clasificación binaria garantiza el cumplimiento de la meta de < 5 segundos por imagen en el hardware objetivo.

### 10.3 Roadmap hacia la detección multi-clase

La evolución planificada del sistema es la siguiente:

| Versión | Alcance de Detección | Estado |
|---|---|---|
| **v1.0** | Prueba de concepto — pipeline RGB básico | ✅ Completado |
| **v1.2** | Detección binaria: Sano / Enfermo (YOLO26n) | 🔄 En curso |
| **v2.0** | Detección multi-clase: Sano / Antracnosis / Bacteriosis / Cenicilla | 📋 Planificado |
| **v3.0** | Detección multi-cultivo: Mango, Plátano, Aguacate, Maíz | 📋 Planificado |
| **v4.0** | Integración con UAV (dron) + aplicación móvil para agricultor | 📋 Planificado |

---

## 11. Metodología

La investigación adoptó un enfoque **aplicado y experimental**, estructurado en cuatro fases:

### Fase 1 — Revisión sistemática de literatura

- Búsqueda en IEEE Xplore, Scopus y Web of Science con términos: *plant disease detection*, *computer vision agriculture*, *3D plant phenotyping*, *YOLO plant classification* (2019–2024).
- Se sintetizó una **matriz de evidencia** que orientó la selección de arquitecturas y algoritmos, resultando en la adopción de YOLO26n como modelo central.

### Fase 2 — Arquitectura de hardware y software

- Configuración de la cámara Intel RealSense D435 para captura RGB mediante OpenCV (sin SDK de profundidad).
- Selección de Raspberry Pi 4 como plataforma de procesamiento de bajo costo para inferencia en campo.
- Definición del stack de software: Python, OpenCV, PyTorch y Ultralytics YOLO.

### Fase 3 — Desarrollo algorítmico

- Pipeline de preprocesamiento básico (redimensionado, normalización de color BGR→RGB).
- **Entrenamiento del modelo YOLO26n** para detección binaria mediante transfer learning sobre conjuntos de datos especializados complementados con imágenes propias de mango.

### Fase 4 — Validación del prototipo

- Pruebas iniciales en parcelas con mangos sanos y mangos con infecciones de Antracnosis, Bacteriosis y Cenicilla (todos etiquetados como "enfermo" en esta fase).
- Evaluación de precisión global, F1-score por clase y tiempo de inferencia.
- Ajuste de hiperparámetros según resultados de campo.

---

## 12. Resultados Preliminares

### 12.1 Hardware y adquisición

- La cámara RealSense D435 fue configurada exitosamente para captura de imágenes RGB a **30 fps** en condiciones de iluminación variable mediante OpenCV.
- El prototipo sobre Raspberry Pi 4 demostró **viabilidad para inferencia sin conectividad a internet**.

### 12.2 Preprocesamiento

- El pipeline de preprocesamiento básico (redimensionado + normalización de color) procesó correctamente los frames capturados en la **mayoría de las pruebas realizadas**.
- Se identificó sensibilidad a condiciones de alta luminosidad ambiental directa (documentada como trabajo futuro).

### 12.3 Modelo YOLO26n — Detección binaria

- El modelo entrenado mostró resultados favorables en la detección y distinción entre mangos sanos y enfermos sobre el conjunto de validación.
- **Tiempo de inferencia en campo:** < 5 segundos por imagen sobre Raspberry Pi 4.
- Se detectaron síntomas tempranos de Antracnosis y Cenicilla que no eran fácilmente perceptibles a simple vista, validando el valor del enfoque basado en visión artificial.

### 12.4 Métricas preliminares (conjunto de validación)

> *Nota: Los valores exactos se actualizarán con los resultados finales de campo.*

| Clase | Precision | Recall | F1-Score |
|---|---|---|---|
| **Sano** | En evaluación | En evaluación | En evaluación |
| **Enfermo** | En evaluación | En evaluación | En evaluación |
| **Promedio ponderado** | En evaluación | En evaluación | En evaluación |

---

## 13. Limitaciones y Trabajo Futuro

### 13.1 Limitaciones identificadas

| Limitación | Impacto | Mitigación propuesta |
|---|---|---|
| Alta luminosidad ambiental directa | Saturación del sensor RGB, pérdida de detalle en la imagen | Parasol físico para el sensor + normalización adaptativa |
| Dataset propio limitado | Posible sobreajuste en imágenes muy similares | Augmentación agresiva + recolección continua en campo |
| Detección binaria sin distinción de patología | El agricultor sabe que hay enfermedad, pero no cuál | Evolución a v2.0 multi-clase |
| Inferencia en CPU (sin GPU) | Latencia > 5 s en imágenes de alta resolución | Optimización con ONNX Runtime + cuantización INT8 |

### 13.2 Trabajo futuro

1. **Optimización del modelo:** Exportar YOLO26n a formato ONNX y aplicar cuantización INT8 para reducir la latencia en CPU.
2. **Expansión del dataset:** Recolección sistemática de imágenes en múltiples fincas de la región Caribe colombiana, con etiquetado por enfermedad específica para la transición a v2.0.
3. **Clasificación multi-clase (v2.0):** Ampliar el modelo para distinguir entre Antracnosis, Bacteriosis y Cenicilla de forma individual.
4. **Integración UAV (v4.0):** Adaptar el sistema para plataformas de vuelo autónomo (drones) para monitoreo aéreo de grandes extensiones de cultivo.
5. **Aplicación móvil:** Desarrollo de una interfaz amigable para agricultores rurales sin conocimiento técnico.
6. **Expansión a otros cultivos (v3.0):** Maíz, plátano y aguacate son los siguientes objetivos.

---

## 14. Conclusiones

El objetivo general fue alcanzado de manera **parcial y progresiva**: se desarrolló un prototipo funcional que utiliza el modelo **YOLO26n** en una arquitectura de detección binaria (sano / enfermo), demostrando viabilidad técnica para la detección temprana de enfermedades fitopatológicas en cultivos de mango en condiciones reales de campo.

Las pruebas iniciales evidenciaron:

- **Capacidad del sistema** para detectar y diferenciar mangos sanos de enfermos con bounding boxes en tiempo real sobre hardware de bajo costo (Raspberry Pi 4).
- **Detección de síntomas tempranos** que no eran fácilmente visibles a simple vista, validando el valor del enfoque de visión artificial.
- **Viabilidad del edge computing** como paradigma para agricultura de precisión en zonas sin conectividad.

La decisión de centrar el alcance actual en la **detección binaria** responde a criterios de ingeniería sólidos: priorizar la robustez y confiabilidad del sistema completo antes de incrementar la complejidad del modelo, garantizando así una herramienta útil y confiable para el agricultor desde las etapas tempranas del proyecto.

El sistema basado en YOLO26n configura una arquitectura **escalable y adaptable** que puede desplegarse directamente en campo sin dependencia de infraestructura de conectividad, abriendo la puerta a la consolidación de la **Agricultura 4.0** como motor de sostenibilidad alimentaria en Colombia.

---

## 15. Equipo de Investigación

| Rol | Nombre | Identificación | Contacto |
|---|---|---|---|
| **Investigadora / Ponente** | Villa Bastidas, Daniela | 1115449136 | danielav-villabastidasm@unilibre.edu.co |
| **Investigador / Ponente** | Solano Romero, Jorge | 1044612890 | jorgee-solanor@unilibre.edu.co |
| **Investigador** | Arcia Osorio, Jairo | 1043434427 | — |
| **Investigador** | Avila Varelo, Miguel | 1042850804 | — |
| **Investigador** | Cantillo Bermejo, Daniel | 1044612206 | — |
| **Investigadora** | Sierra Oliveros, Sara | 1031649465 | — |

**Semillero:** Semillero TI
**Institución:** Universidad Libre Seccional Barranquilla
**Programa:** Ingeniería de Sistemas
**Nivel:** Pregrado
**Evento:** EDESI XXIII 2026 — RedCOLSI, Nodo Atlántico

---

## 16. Referencias

1. Paulus, S. (2019). Measuring crops in 3D: Using geometry for plant phenotyping. *Plant Methods, 15*(1), 103. https://doi.org/10.1186/s13007-019-0490-0

2. Van der Heijden, G., Song, Y., Horgan, G., Polder, G., Dieleman, A., Bink, M., & Visser, R. (2022). A review of deep learning in plant disease detection and diagnosis. *Computers and Electronics in Agriculture, 195*, 106698.

3. Jin, X., Zarco-Tejada, P. J., Schmidhalter, U., Reynolds, M. P., Hawkesford, M. J., Langston, D. B., & Wu, W. (2021). High-Throughput Estimation of Crop Traits: A Review of Ground- and Aerial-Based High-Throughput Phenotyping Platforms. *IEEE Geoscience and Remote Sensing Magazine, 9*(1), 200–231.

4. Hati, A. J., & Singh, R. R. (2023). AI-Driven Pheno-Parenting: Deep Learning Based Plant Phenotyping. *IEEE Access, 11*, 23721–23742. https://doi.org/10.1109/ACCESS.2023.3262967

5. Heliyon. (2024). Avances sistemáticos en la detección de enfermedades en plantas mediante modelos de aprendizaje profundo: una revisión del estado del arte. *Heliyon, 10*. Cell Press / Elsevier.

---

*Documentación generada para uso interno del Semillero TI — Universidad Libre Seccional Barranquilla.*
*Versión 1.2 — Abril 2026.*
