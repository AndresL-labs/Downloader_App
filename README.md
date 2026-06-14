# Downloader App

Aplicacion de consola para descargar videos o audio usando `yt-dlp`.

## Requisitos

- Python 3.11 o superior
- `ffmpeg` recomendado para combinar video y audio en la mejor calidad

## Instalacion

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Uso

Desde la carpeta padre del proyecto:

```bash
python -m downloader_app
```

La aplicacion permite elegir la URL, la carpeta de destino, el modo de descarga y un nombre personalizado opcional.

## Notas

- Sin `ffmpeg`, la descarga de video usa el mejor formato unico disponible.
- El modo solo audio MP3 requiere `ffmpeg` para convertir el archivo descargado.
- Para ver formatos manuales disponibles puedes ejecutar `yt-dlp -F <URL>`.
