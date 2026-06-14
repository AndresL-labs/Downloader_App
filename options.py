from __future__ import annotations

from pathlib import Path
import shutil

from .models import DownloadMode


def build_ydl_options(output_dir: Path, mode: DownloadMode, custom_name: str = "") -> dict:
    ffmpeg_available = shutil.which("ffmpeg") is not None
    format_selector = mode.format_selector
    if not ffmpeg_available and not mode.audio_only:
        format_selector = "best"

    output_template = (
        str(output_dir / f"{custom_name}.%(ext)s")
        if custom_name
        else str(output_dir / "%(title).140B-%(id)s.%(ext)s")
    )

    opts: dict = {
        "format": format_selector,
        "outtmpl": output_template,
        "noplaylist": True,
        "retries": 10,
        "fragment_retries": 10,
        "concurrent_fragment_downloads": 4,
        "merge_output_format": "mp4",
        "quiet": False,
    }

    if mode.audio_only:
        opts["postprocessors"] = [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ]

    return opts
