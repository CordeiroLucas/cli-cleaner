# Windows Temporary File Cleaner (win-temp-cleaner)

A Python command-line interface (CLI) tool for scanning and cleaning common Windows temporary directories, built using the `Typer` library. This tool provides options for dry runs, detailed reporting, and uses interactive progress bars for a better user experience.

## Features

- ✅ **Scans** common Windows temporary directories (`%TEMP%`, `C:\Windows\Temp`).
- ✅ **Calculates** total space that can be saved.
- ✅ **Dry Run** mode (`--dry-run` or `-n`) to simulate cleaning without deleting anything.
- ✅ **Interactive Progress Bars** (per directory) showing progress in real-time.
- ✅ **Force Mode** (`--force` or `-f`) to skip confirmation prompts.
- ✅ **Deletes** both files and subfolders recursively.

## Prerequisites

You need Python installed on your system. It is highly recommended to use a virtual environment.

This project uses the [`uv`](github.com) package manager for speed and efficiency.

## Installation

1.  **Install `uv` (if you don't have it):**

    ```bash
    # On Windows, you can use pipx
    pip install pipx
    pipx install uv
    ```

2.  **Clone this repository (or save the script locally):**

    ```bash
    git clone github.com
    cd win-temp-cleaner
    ```

3.  **Set up a virtual environment and install dependencies using `uv`:**

    ```bash
    # Create a virtual environment
    uv venv venv

    # Activate the virtual environment
    # On Windows (Command Prompt):
    .\venv\Scripts\activate

    # Install the required package (Typer includes Rich for UI features)
    uv pip install "typer[all]"
    ```

## Usage

Run the script from your terminal within the activated environment:

```bash
python temp_cleaner.py --help
```
