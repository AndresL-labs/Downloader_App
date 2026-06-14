from __future__ import annotations

import shutil

from .downloader import download_video
from .io import ask, ask_custom_name, ask_output_dir, ask_video_url
from .modes import PRESET_MODES
from .models import DownloadMode, DownloadRequest


def _ask_download_mode() -> DownloadMode:
    print("\nModo de descarga:")
    for key, mode in PRESET_MODES.items():
        print(f"{key}) {mode.label}")
    print("4) Formato manual (ID de formato yt-dlp -F)")

    while True:
        choice = ask("Elige una opcion", "1")
        if choice in PRESET_MODES:
            return PRESET_MODES[choice]
        if choice == "4":
            selector = ask("Ingresa el ID o expresion de formato")
            if selector:
                return DownloadMode(
                    label="Formato manual",
                    format_selector=selector,
                )
            print("Debes ingresar un formato valido.")
            continue
        print("Opcion no valida. Prueba de nuevo.")


def run() -> int:
    print("=== Descargador universal de videos (yt-dlp) ===")
    print("Compatible con YouTube, TikTok, Instagram, Facebook y mas.\n")
    ffmpeg_available = shutil.which("ffmpeg") is not None
    if not ffmpeg_available:
        print("Aviso: ffmpeg no esta instalado. Se descargara en formato unico (sin merge).")
        print("El modo solo audio MP3 requiere ffmpeg.")
        print("Para mejor calidad, instala ffmpeg y vuelve a ejecutar.\n")

    try:
        request = DownloadRequest(
            url=ask_video_url(),
            output_dir=ask_output_dir(),
            mode=_ask_download_mode(),
            custom_name=ask_custom_name(),
        )
    except ValueError as exc:
        print(f"\nCancelado: {exc}")
        return 1

    print("\nIniciando descarga...")
    print(f"Destino: {request.output_dir}")
    print(f"Modo: {request.mode.label}")

    if request.mode.audio_only and not ffmpeg_available:
        print("\nNo se puede convertir a MP3 porque ffmpeg no esta instalado.")
        print("Instala ffmpeg o elige un modo de video.")
        return 1

    try:
        download_video(request)
    except Exception as exc:
        print(f"\nNo se pudo descargar: {exc}")
        print("Sugerencia: ejecuta 'yt-dlp -F <URL>' para ver formatos disponibles.")
        return 1

    print("\nDescarga completada con exito.")
    return 0
