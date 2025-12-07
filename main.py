import shutil
from services import get_dir_contents_list, get_all_temp_paths_windows, format_bytes
import typer
from typer import echo, style, colors

# Initialize the Typer app
app = typer.Typer(
    name="win-temp-cleaner",
    add_completion=False,
    help="A CLI tool to list and optionally clean Windows temporary directories.",
    rich_markup_mode="rich"
)

@app.command()
def clean(
    dry_run: bool = typer.Option(
        True, "--dry-run/--no-dry-run", "-n/-N", 
        help="Simulate the cleanup without deleting files (default: dry run).",
        show_default=True
    ),
    force: bool = typer.Option(
        False, "--force", "-f", 
        help="Force deletion without confirmation prompt."
    )
):
    """Scans specified temporary directories, shows a progress bar for each, and removes contents."""
    
    total_session_freed_bytes = 0
    all_temp_directories = get_all_temp_paths_windows()

    mode_message = "DRY RUN MODE" if dry_run else "ACTIVE DELETION MODE"
    echo(style(f"\n--- {mode_message} ---", fg=colors.YELLOW if dry_run else colors.RED, bold=True))
    echo(f"Found {len(all_temp_directories)} unique temporary directories to check.")

    if not force and not dry_run:
        confirm = typer.confirm("Are you sure you want to proceed with deletion across all directories?")
        if not confirm:
            echo("Operation aborted by user.")
            raise typer.Abort()

    echo(all_temp_directories)
    # Iterate through each main temp directory found
    for temp_dir in all_temp_directories:
        items_in_dir, size_in_dir, count_in_dir = get_dir_contents_list(temp_dir)
        total_session_freed_bytes += size_in_dir
        
        echo(style(f"\nScanning/Processing: {temp_dir} ({format_bytes(size_in_dir)} total)", fg=colors.CYAN))

        if count_in_dir == 0:
            echo("  Directory is empty, skipping.")
            continue
            
        # Create a progress bar specifically for the items in THIS directory
        with typer.progressbar(items_in_dir, label=f"Processing {count_in_dir} items") as progress:
            for item_path in progress:
                if not dry_run:
                    try:
                        if os.path.isfile(item_path):
                            os.remove(item_path)
                        elif os.path.isdir(item_path):
                            shutil.rmtree(item_path)
                    except (PermissionError, OSError, FileNotFoundError):
                        # Suppress individual errors during progress bar run
                        pass

    # Final Summary
    formatted_total = format_bytes(total_session_freed_bytes)
    echo(style(f"\nEspaço liberável detectado: {formatted_total}", fg=colors.GREEN, bold=True))
    echo(style("Fim Programa.", fg=colors.GREEN, bold=True))

if __name__ == "__main__":
    app()
