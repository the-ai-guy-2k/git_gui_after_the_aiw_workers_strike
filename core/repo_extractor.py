import os
import zipfile
from pathlib import Path


def _is_safe_member_path(base_dir: str, member_path: str) -> bool:
    target = os.path.realpath(os.path.join(base_dir, member_path))
    base = os.path.realpath(base_dir)
    return target == base or target.startswith(base + os.sep)


def _unique_extract_dir(extract_root: str, base_name: str) -> str:
    candidate = os.path.join(extract_root, base_name)
    if not os.path.exists(candidate):
        return candidate

    counter = 1
    while True:
        candidate = os.path.join(extract_root, f"{base_name}_{counter}")
        if not os.path.exists(candidate):
            return candidate
        counter += 1


def extract_repository_zip(zip_path: str, extract_root: str) -> str:
    """
    Extract an uploaded repository ZIP safely into extract_root.

    Returns the absolute path to the extracted repository directory.
    """
    zip_path = os.path.abspath(zip_path)
    extract_root = os.path.abspath(extract_root)
    os.makedirs(extract_root, exist_ok=True)

    base_name = Path(zip_path).stem or "repository"
    dest_dir = _unique_extract_dir(extract_root, base_name)
    os.makedirs(dest_dir, exist_ok=True)

    with zipfile.ZipFile(zip_path, "r") as archive:
        for member in archive.namelist():
            if not _is_safe_member_path(dest_dir, member):
                raise ValueError("Unsafe path detected in ZIP archive.")
        archive.extractall(dest_dir)

    return dest_dir
