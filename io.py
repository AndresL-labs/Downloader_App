from __future__ import annotations

from pathlib import Path
import subprocess


def ask(prompt: str, default: str | None = None) -> str:
    suffix = f" [{default}]" if default else ""
    value = input(f"{prompt}{suffix}: ").strip()
    if value:
        return value
    return default or ""


def ask_video_url() -> str:
    while True:
        url = ask("Pega el link del video")
        if url.startswith("http://") or url.startswith("https://"):
            return url
        print("URL invalida. Debe iniciar con http:// o https://")


def ask_output_dir() -> Path:
    selected = _pick_dir_with_tkinter()
    if not selected:
        selected = _pick_dir_with_powershell()
    if not selected:
        default_dir = str(Path.home() / "Videos")
        selected = ask("No se pudo abrir explorador. Escribe la carpeta", default_dir)

    if not selected:
        raise ValueError("No se selecciono carpeta de destino.")

    output_dir = Path(selected).expanduser()
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir


def ask_custom_name() -> str:
    raw = ask("Nombre personalizado (vacio = usar titulo original)", "")
    if not raw:
        return ""
    return _sanitize_filename(raw)


def _pick_dir_with_tkinter() -> str:
    try:
        import tkinter as tk
        from tkinter import filedialog
    except Exception:
        return ""

    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    selected = filedialog.askdirectory(
        title="Selecciona la carpeta de destino",
        initialdir=str(Path.home() / "Videos"),
    )
    root.destroy()
    return selected or ""


def _pick_dir_with_powershell() -> str:
    script = (
        "Add-Type -AssemblyName System.Windows.Forms; "
        "$dlg = New-Object System.Windows.Forms.FolderBrowserDialog; "
        "$dlg.Description = 'Selecciona la carpeta de destino'; "
        "$dlg.SelectedPath = [Environment]::GetFolderPath('MyVideos'); "
        "if ($dlg.ShowDialog() -eq [System.Windows.Forms.DialogResult]::OK) { "
        "Write-Output $dlg.SelectedPath }"
    )
    try:
        result = subprocess.run(
            ["powershell", "-NoProfile", "-Command", script],
            check=False,
            capture_output=True,
            text=True,
        )
    except Exception:
        return ""

    return (result.stdout or "").strip()


def _sanitize_filename(name: str) -> str:
    invalid = '<>:"/\\|?*'
    cleaned = "".join("_" if ch in invalid else ch for ch in name).strip()
    cleaned = cleaned.rstrip(".")
    return cleaned[:140] or "video"
