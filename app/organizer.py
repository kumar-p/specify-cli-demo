import shutil
import logging
from pathlib import Path

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(message)s')
logger = logging.getLogger(__name__)

EXTENSION_MAP = {
    '.jpg': 'Images',
    '.jpeg': 'Images',
    '.png': 'Images',
    '.gif': 'Images',
    '.pdf': 'Documents',
    '.docx': 'Documents',
    '.txt': 'Documents',
}

def organize_files(target_dir: Path, dry_run: bool = False):
    """Categorizes files into subdirectories based on extensions."""
    if not target_dir.is_dir():
        logger.error(f"Error: {target_dir} is not a valid directory.")
        return

    for item in target_dir.iterdir():
        # Skip directories and the output folders themselves
        if item.is_dir() or item.name.startswith('.'):
            continue

        folder_name = EXTENSION_MAP.get(item.suffix.lower(), 'Miscellaneous')
        dest_dir = target_dir / folder_name
        dest_path = dest_dir / item.name

        action_prefix = "[DRY RUN] " if dry_run else ""
        logger.info(f"{action_prefix}Moving {item.name} to {folder_name}")

        if not dry_run:
            try:
                dest_dir.mkdir(parents=True, exist_ok=True)
                # Handle filename collisions
                if dest_path.exists():
                   logger.warning(f"Warning: {dest_path.name} already exists in {folder_name}. Skipping.")
                   continue
                   
                shutil.move(str(item), str(dest_path))
            except PermissionError:
                logger.error(f"Error: Permission denied when moving {item.name}.")
            except Exception as e:
                logger.error(f"Error: Failed to move {item.name}: {e}")
