import argparse
import sys
from pathlib import Path
from .organizer import organize_files

def main():
    parser = argparse.ArgumentParser(description="Organize files in a directory by type.")
    parser.add_argument("directory", help="Target directory to organize", type=str)
    parser.add_argument("--dry-run", help="Show proposed changes without moving files", action="store_true")

    args = parser.parse_args()
    target_path = Path(args.directory).resolve()

    if not target_path.exists():
        print(f"Error: Directory '{args.directory}' does not exist.", file=sys.stderr)
        sys.exit(1)

    if not target_path.is_dir():
        print(f"Error: '{args.directory}' is not a directory.", file=sys.stderr)
        sys.exit(1)

    print(f"Organizing {target_path}...")
    organize_files(target_path, dry_run=args.dry_run)
    print("Organization complete.")

if __name__ == "__main__":
    main()
