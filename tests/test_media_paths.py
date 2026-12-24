import hashlib
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

from wechat_cli.core.messages import _resolve_media_path


class TestMediaPaths(unittest.TestCase):
    def test_image_metadata_selects_matching_attachment(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            db_dir = root / "db_storage"
            media_dir = (root / "msg" / "attach" /
                         hashlib.md5("chat@example".encode()).hexdigest() /
                         "2026-12" / "Img")
            db_dir.mkdir()
            media_dir.mkdir(parents=True)
            first = media_dir / "first.dat"
            target = media_dir / "target.dat"
            first.write_bytes(b"one")
            target.write_bytes(b"two")
            content = '<msg><img md5="target" cdnthumbmd5="missing" /></msg>'
            path, exists = _resolve_media_path(
                str(db_dir), content, 3,
                int(datetime(2026, 12, 24, 12).timestamp()),
                "chat@example",
            )
            self.assertTrue(exists)
            self.assertEqual(path, str(target))


if __name__ == "__main__":
    unittest.main()
