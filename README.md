# faceRecognition

Proyecto de **visión por computadora** en Python para **detección y reconocimiento facial**,
usando OpenCV, dlib y la librería `face_recognition`. Incluye scripts para trabajar sobre
imágenes, archivos de video y la webcam en tiempo real.

## Scripts

| Archivo | Descripción |
|---|---|
| `deteccion_imagen.py` | Detecta rostros en una imagen y muestra cada cara recortada. |
| `deteccion_video.py` | Detecta rostros sobre un archivo de video. |
| `deteccion_en_tiempo_real.py` | Detecta rostros en vivo desde la webcam. |
| `reconocimiento_rostros_imagen.py` | Reconoce e identifica personas conocidas en una imagen. |
| `video_reconocimiento.py` | Reconoce personas conocidas en tiempo real desde la webcam. |
| `test.py` / `test_env.py` | Pruebas de entorno y de reconocimiento. |

## Requisitos

```bash
pip install -r requirements.txt
```

> Nota: `dlib` puede requerir herramientas de compilación (CMake / Visual Studio Build Tools en Windows).

## Uso

```bash
python deteccion_imagen.py
python reconocimiento_rostros_imagen.py
python deteccion_en_tiempo_real.py   # requiere webcam
```

Las imágenes de ejemplo están en la carpeta `img/`.

> El video de prueba (`videoprueba/`) y el archivo `.whl` local no se incluyen en el repositorio
> por su tamaño; instalá las dependencias con `requirements.txt`.

---
Proyecto académico desarrollado por Sebastián Grünfeld.
