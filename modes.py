from __future__ import annotations

from .models import DownloadMode


PRESET_MODES: dict[str, DownloadMode] = {
    "1": DownloadMode(
        label="Mejor calidad (video + audio)",
        format_selector="bestvideo*+bestaudio/best",
    ),
    "2": DownloadMode(
        label="Calidad media (hasta 1080p)",
        format_selector="bestvideo[height<=1080]+bestaudio/best[height<=1080]/best",
    ),
    "3": DownloadMode(
        label="Solo audio (mp3)",
        format_selector="bestaudio/best",
        audio_only=True,
    ),
}
