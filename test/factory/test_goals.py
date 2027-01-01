from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


class Goals(unittest.TestCase):
    def test_isolation(self):
        with tempfile.TemporaryDirectory() as root:
            shutil.copy('Makefile', root)
            for goal, reason in [('PYTHON=false', 'ci-fast'),
                                 ('all', 'Cannot mix')]:
                result = subprocess.run(
                    ['make', 'ci-fast', goal], cwd=root, text=True,
                    capture_output=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(reason, result.stdout + result.stderr)
                self.assertEqual(list(Path(root).iterdir()),
                                 [Path(root, 'Makefile')])

    def test_escape(self):
        from scripts.factory import source
        with tempfile.TemporaryDirectory() as root:
            Path(root, 'outside').symlink_to(Path.cwd())
            with self.assertRaises(ValueError):
                source('outside/Makefile', Path(root))
