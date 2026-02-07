import os
from pathlib import Path
import shutil


def sorting_files(path):
    path = Path(path)
    for file in path.iterdir():
        suffix = file.suffix.lower().strip('.')
        if not suffix:
            suffix = "Rest"

        destination = path / suffix
        destination.mkdir(exist_ok=True)

        shutil.move(str(file), str(destination / file.name))
