import os
import shutil
import tempfile
from typing import List, Tuple

from lib import get_dir_contents_list, get_all_temp_paths_windows, format_bytes

import typer
from typer import echo, style, colors