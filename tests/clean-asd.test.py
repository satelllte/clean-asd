import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = str((Path(__file__).resolve().parent.parent / "clean-asd.py").resolve())

def run_cli(target_dir: Path, dry_run: bool = False) -> subprocess.CompletedProcess:
    cmd = [sys.executable, SCRIPT, "--dir", str(target_dir)]
    if dry_run:
        cmd.append("--dry-run")
    return subprocess.run(cmd, capture_output=True, text=True)

class TestCleanAsd(unittest.TestCase):

    def test_dry_run_reports_and_does_not_delete(self):
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            asd_file = tmp_path / "example.asd"
            asd_file.write_text("asd content")
            other_file = tmp_path / "keep.txt"
            other_file.write_text("keep content")

            res = run_cli(tmp_path, dry_run=True)
            self.assertEqual(res.returncode, 0)
            self.assertTrue("Would delete" in res.stdout or "[DRY RUN]" in res.stdout)
            self.assertTrue(asd_file.exists())
            self.assertTrue(other_file.exists())
            self.assertTrue(
                "Dry run complete" in res.stdout or
                "Dry run complete" in res.stderr or
                "No files were deleted" in res.stdout
            )

    def test_delete_removes_asd_files_but_keeps_other_files(self):
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            subdir = tmp_path / "sub"
            subdir.mkdir()
            asd1 = tmp_path / "a.asd"
            asd2 = subdir / "B.ASD"
            txt = tmp_path / "notes.txt"
            asd1.write_text("")
            asd2.write_text("")
            txt.write_text("do not delete")

            res = run_cli(tmp_path, dry_run=False)
            self.assertEqual(res.returncode, 0)
            self.assertFalse(asd1.exists())
            self.assertFalse(asd2.exists())
            self.assertTrue(txt.exists())
            self.assertIn("Total .asd files deleted", res.stdout)

    def test_nonexistent_directory_exits_with_error(self):
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            missing = tmp_path / "does-not-exist"
            res = subprocess.run(
                [sys.executable, SCRIPT, "--dir", str(missing)],
                capture_output=True, text=True
            )
            self.assertEqual(res.returncode, 1)
            self.assertIn("Error: Directory does not exist", res.stdout)

if __name__ == "__main__":
    unittest.main()
