from __future__ import annotations

import yt_dlp

from .models import DownloadRequest
from .options import build_ydl_options


def download_video(request: DownloadRequest) -> None:
    options = build_ydl_options(request.output_dir, request.mode, request.custom_name)
    with yt_dlp.YoutubeDL(options) as ydl:
        ydl.download([request.url])
