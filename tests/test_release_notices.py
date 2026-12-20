import importlib.util
import tempfile
import unittest
from email.message import Message
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("collect_release_notices", ROOT / "tools" / "collect_release_notices.py")
notices = importlib.util.module_from_spec(spec)
spec.loader.exec_module(notices)


class FakeDistribution:
    version = "1.0"

    def __init__(self, root):
        self.root = root
        self.metadata = Message()
        self.metadata["Name"] = "Example"
        self.metadata["License-Expression"] = "MIT"
        self.files = [PurePosixPath("example.dist-info/licenses/LICENSE"),
                      PurePosixPath("example/private.txt"),
                      PurePosixPath("../LICENSE")]

    def locate_file(self, entry):
        return self.root / entry


class ReleaseNoticeTests(unittest.TestCase):
    def test_stages_original_license_and_inventory_without_other_files(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            src = root / "example.dist-info" / "licenses" / "LICENSE"
            src.parent.mkdir(parents=True)
            src.write_text("Example licence text", encoding="utf-8")
            (root / "example").mkdir()
            (root / "example" / "private.txt").write_text("not a notice", encoding="utf-8")
            (root / "LICENSE.txt").write_text("Python licence", encoding="utf-8")
            dst = root / "output"
            notices.stage_notices(dst, [FakeDistribution(root)], root)
            self.assertEqual((dst / "Example-1.0" / "example.dist-info" / "licenses" / "LICENSE").read_text(encoding="utf-8"), "Example licence text")
            self.assertTrue((dst / "PYTHON-LICENSE.txt").is_file())
            self.assertIn("Example==1.0 | MIT", (dst / "DEPENDENCY_INVENTORY.txt").read_text(encoding="utf-8"))
            self.assertFalse(list(dst.rglob("private.txt")))
            self.assertIsNone(notices.notice_path(PurePosixPath("../LICENSE")))


if __name__ == "__main__":
    unittest.main()
