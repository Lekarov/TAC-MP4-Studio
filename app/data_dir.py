"""Locate this application's settings without hardcoding a user's publisher name."""
import os
from pathlib import Path

def data_directory():
    override = os.getenv("MP4STUDIO_DATA_DIR", "").strip()
    if override:
        return Path(override)
    parent = Path(os.getenv("APPDATA", str(Path.home())))
    preferred = parent / "MP4Studio"
    if (preferred / "config.json").exists():
        return preferred
    legacy = list(parent.glob("*/TAC_MP4/config.json"))
    if len(legacy) == 1:
        return legacy[0].parent
    return preferred
