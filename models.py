from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class DownloadMode:
    label: str
    format_selector: str
    audio_only: bool = False


@dataclass(frozen=True)
class DownloadRequest:
    url: str
    output_dir: Path
    mode: DownloadMode
    custom_name: str = ""
