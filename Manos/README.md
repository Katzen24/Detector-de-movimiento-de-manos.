# Detector de Movimiento de Manos con MediaPipe

Este proyecto utiliza visión artificial para detectar y dibujar los puntos de referencia (landmarks) de las manos en tiempo real. Fue desarrollado como parte de mi portafolio para demostrar el dominio de Python, OpenCV y la contenedorización con Docker.

## Tecnologías Utilizadas
* **Python 3.11**: Lenguaje principal.
* **MediaPipe**: Framework para soluciones de ML (Hand Tracking).
* **OpenCV**: Procesamiento de video y visión artificial.
* **Docker**: Para asegurar la portabilidad y reproducibilidad del entorno.

## Ejecución con Docker

Para garantizar que el proyecto funcione en cualquier sistema sin conflictos de versiones, se incluye un archivo Dockerfile.

### Construir la imagen:
```bash
docker build -t detector-manos .