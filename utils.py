from pathlib import Path
import os
import glob

ALLOWED_AUDIO_EXTS = ["wav", "mp3"]

def is_audio_file(filename: str):
    extension = Path(filename).suffix
    return extension.replace('.', '') in ALLOWED_AUDIO_EXTS

def extract_filename(filename: str):
    extension = Path(filename).suffix
    return os.path.basename(filename).replace(extension, "")


def get_audio_files_recursive(directory: str):
    results = []
    for ext in ALLOWED_AUDIO_EXTS:
        files = glob.glob(os.path.join(directory, "**", f"*.{ext}"), recursive=True)
        if len(files) > 0:
            results.extend(files)

    return results