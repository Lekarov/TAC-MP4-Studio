import os, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
from app.data_dir import data_directory

class SettingsDirectoryTests(unittest.TestCase):
    def test_explicit_directory(self):
        with patch.dict(os.environ, {"MP4STUDIO_DATA_DIR": "chosen-settings"}):
            self.assertEqual(data_directory(), Path("chosen-settings"))

    def test_unique_legacy_settings_are_preserved(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            old = root / "LegacyPublisher" / "TAC_MP4"
            old.mkdir(parents=True)
            (old / "config.json").write_text("{}")
            with patch.dict(os.environ, {"APPDATA": str(root), "MP4STUDIO_DATA_DIR": ""}):
                self.assertEqual(data_directory(), old)
                current = root / "MP4Studio"
                current.mkdir()
                (current / "config.json").write_text("{}")
                self.assertEqual(data_directory(), current)

    def test_multiple_candidates_are_not_selected_arbitrarily(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for name in ("PublisherOne", "PublisherTwo"):
                old = root / name / "TAC_MP4"
                old.mkdir(parents=True)
                (old / "config.json").write_text("{}")
            with patch.dict(os.environ, {"APPDATA": str(root), "MP4STUDIO_DATA_DIR": ""}):
                self.assertEqual(data_directory(), root / "MP4Studio")
