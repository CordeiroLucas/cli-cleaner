import os
import tempfile
from typing import List, Tuple

def get_all_temp_paths_windows() -> List[str]:
    """Identifies common user-specific and system-wide temporary directories on Windows."""
    temp_dirs = set()
    paths = [os.getenv('TEMP'), os.getenv('SystemRoot') + r'\Temp', tempfile.gettempdir()]

    for path in paths:
        if path and os.path.isdir(path):
            temp_dirs.add(os.path.normpath(path))
    return list(temp_dirs)

def get_dir_contents_list(base_dir: str) -> Tuple[List[str], int, int]:
    """Scans one directory recursively and returns items to delete, total size, and count."""
    items_to_delete = []
    total_size = 0
    total_count = 0

    try:
        for root, dirs, files in os.walk(base_dir):
            for name in files:
                full_path = os.path.join(root, name)
                if os.path.isfile(full_path):
                    try:
                        size = os.path.getsize(full_path)
                        items_to_delete.append(full_path)
                        total_size += size
                        total_count += 1
                    except (PermissionError, FileNotFoundError, OSError):
                        pass
            # Add directories to the list (after their files are counted/processed by os.walk)
            for name in dirs:
                full_path = os.path.join(root, name)
                items_to_delete.append(full_path)
                total_count += 1
    except (PermissionError, FileNotFoundError, OSError):
        pass # Handle potential errors at the root level

    return items_to_delete, total_size, total_count

def format_bytes(bytes_size: int) -> str:
    """Formats bytes into a human-readable string (KB, MB, GB)."""
    if bytes_size < 1024: return f"{bytes_size} Bytes"
    if bytes_size < 1024**2: return f"{bytes_size / 1024:.2f} KB"
    if bytes_size < 1024**3: return f"{bytes_size / (1024**2):.2f} MB"
    return f"{bytes_size / (1024**3):.2f} GB"
