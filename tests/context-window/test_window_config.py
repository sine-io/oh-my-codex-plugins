# /// script
# requires-python = ">=3.11"
# dependencies = ["tomlkit==0.15.2"]
# ///
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "plugins" / "context-window"))

from window_config import ConfigError, read_config, save_window


class ConfigTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "config.toml"

    def test_presets_and_delete_preserve_other_config(self):
        header = b"# User config\r\n"
        tail = (
            b"model_auto_compact_token_limit = 432100 # manual value\r\n"
            b"[profiles.local]\r\nmodel_context_window = 110000\r\n"
        )
        original = header + b'"model_context_window" = 500_000 # window\r\n' + tail
        self.path.write_bytes(original)
        snapshot = read_config(self.path)
        self.assertEqual(snapshot.value, 500000)
        for value in (272000, 500000, 1050000):
            snapshot = save_window(self.path, snapshot, value)
            self.assertEqual(
                snapshot.raw,
                header + f'"model_context_window" = {value} # window\r\n'.encode() + tail,
            )
        removed = save_window(self.path, snapshot, None)
        self.assertEqual(removed.raw, header + tail)
        self.assertEqual(save_window(self.path, removed, 1050000).value, 1050000)

    def test_conflict_and_bad_input(self):
        original = b"model = 'gpt-6.2-sol'\n"
        self.path.write_bytes(original)
        before = read_config(self.path)
        changed = original + b"# edit made after preview\n"
        self.path.write_bytes(changed)
        with self.assertRaises(ConfigError):
            save_window(self.path, before, 500000)
        self.assertEqual(self.path.read_bytes(), changed)
        for invalid in (b"[bad", b"model_context_window = true", b"model_context_window = -1"):
            self.path.write_bytes(invalid)
            with self.assertRaises(ConfigError):
                read_config(self.path)
            self.assertEqual(self.path.read_bytes(), invalid)

    def test_create_and_bom(self):
        created = save_window(self.path, read_config(self.path), 272000)
        self.assertEqual(created.raw, b"model_context_window = 272000\n")
        self.path.write_bytes(b"\xef\xbb\xbf# keep me\r\n")
        saved = save_window(self.path, read_config(self.path), 500000)
        self.assertTrue(saved.raw.startswith(b"\xef\xbb\xbf# keep me\r\n"))
        self.assertEqual(saved.value, 500000)


if __name__ == "__main__":
    unittest.main()
