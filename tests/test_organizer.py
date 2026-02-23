import pytest
from pathlib import Path
from app.organizer import organize_files

def test_extension_mapping(tmp_path):
    # Setup: Create dummy files
    image_file = tmp_path / "photo.jpg"
    image_file.touch()
    
    doc_file = tmp_path / "report.pdf"
    doc_file.touch()
    
    misc_file = tmp_path / "notes.md"
    misc_file.touch()
    
    # Action: Run organizer
    organize_files(tmp_path, dry_run=False)
    
    # Assert: Verify file moved to Images folder
    assert (tmp_path / "Images" / "photo.jpg").exists()
    assert (tmp_path / "Documents" / "report.pdf").exists()
    assert (tmp_path / "Miscellaneous" / "notes.md").exists()
    assert not image_file.exists()
    assert not doc_file.exists()
    assert not misc_file.exists()

def test_dry_run(tmp_path):
    # Setup: Create dummy file
    image_file = tmp_path / "photo.png"
    image_file.touch()
    
    # Action: Run organizer with dry-run
    organize_files(tmp_path, dry_run=True)
    
    # Assert: File remains in the root
    assert image_file.exists()
    assert not (tmp_path / "Images").exists()

def test_collision_handling(tmp_path):
    # Setup: Create existing folder with the same file name
    (tmp_path / "Images").mkdir()
    (tmp_path / "Images" / "photo.jpg").touch()
    
    # Create new file in root with same name
    image_file = tmp_path / "photo.jpg"
    image_file.touch()
    
    # Action: Run organizer
    organize_files(tmp_path, dry_run=False)
    
    # Assert: Original remains in root (skipped)
    assert image_file.exists()
