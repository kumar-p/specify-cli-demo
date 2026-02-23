import unittest
import shutil
from pathlib import Path
from app.organizer import organize_files

class TestOrganizer(unittest.TestCase):
    def setUp(self):
        self.tmp_path = Path("tmp_test_dir")
        self.tmp_path.mkdir(exist_ok=True)

    def tearDown(self):
        if self.tmp_path.exists():
            shutil.rmtree(self.tmp_path)

    def test_extension_mapping(self):
        # Setup: Create dummy files
        image_file = self.tmp_path / "photo.jpg"
        image_file.touch()
        
        doc_file = self.tmp_path / "report.pdf"
        doc_file.touch()
        
        misc_file = self.tmp_path / "notes.md"
        misc_file.touch()
        
        # Action: Run organizer
        organize_files(self.tmp_path, dry_run=False)
        
        # Assert: Verify file moved to Images folder
        self.assertTrue((self.tmp_path / "Images" / "photo.jpg").exists())
        self.assertTrue((self.tmp_path / "Documents" / "report.pdf").exists())
        self.assertTrue((self.tmp_path / "Miscellaneous" / "notes.md").exists())
        self.assertFalse(image_file.exists())
        self.assertFalse(doc_file.exists())
        self.assertFalse(misc_file.exists())

    def test_dry_run(self):
        # Setup: Create dummy file
        image_file = self.tmp_path / "photo.png"
        image_file.touch()
        
        # Action: Run organizer with dry-run
        organize_files(self.tmp_path, dry_run=True)
        
        # Assert: File remains in the root
        self.assertTrue(image_file.exists())
        self.assertFalse((self.tmp_path / "Images").exists())

    def test_collision_handling(self):
        # Setup: Create existing folder with the same file name
        (self.tmp_path / "Images").mkdir()
        (self.tmp_path / "Images" / "photo.jpg").touch()
        
        # Create new file in root with same name
        image_file = self.tmp_path / "photo.jpg"
        image_file.touch()
        
        # Action: Run organizer
        organize_files(self.tmp_path, dry_run=False)
        
        # Assert: Original remains in root (skipped)
        self.assertTrue(image_file.exists())

if __name__ == '__main__':
    unittest.main()
