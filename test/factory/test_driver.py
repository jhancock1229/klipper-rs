import sys
from pathlib import Path
import tempfile
import unittest


class Driver(unittest.TestCase):
    def test_policy(self):
        from scripts.factory import Report, command, tools
        report = Report(emit=lambda *args, **kwargs: None)
        report.run('ok', lambda: command([sys.executable, '-V']))
        self.assertEqual((report.exit(False), report.exit(True)), (0, 0))
        report.run('absent', lambda: tools('missing-compiler-001'))
        self.assertEqual((report.exit(False), report.exit(True)), (0, 1))
        report.run('broken', lambda: command(['false']))
        report.run('later', lambda: 'ran')
        self.assertEqual(report.counts, [2, 1, 1])
        self.assertEqual((report.exit(False), report.exit(True)), (1, 1))

    def test_artifacts(self):
        from scripts.factory import required, discover, dictionary, Block
        with tempfile.TemporaryDirectory() as d:
            path = Path(d, 'old.dict')
            path.write_text('stale')
            with self.assertRaises(Block):
                dictionary(path.name, {})
            with self.assertRaises(ValueError):
                required(Path(d, 'missing.elf'))
            with self.assertRaises(ValueError):
                discover(set(), 'test/configs', '.config')

    def test_unsafe_config_name(self):
        from scripts.factory import discover
        with self.assertRaises(ValueError):
            discover({'test/configs/$(touch bad).config'},
                     'test/configs', '.config')

    def test_missing_fixture_continues(self):
        from scripts.factory import snapshot
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                snapshot(Path(d), {'absent.test', 'scripts/test_klippy.py'})
            self.assertTrue(Path(d, 'scripts/test_klippy.py').exists())
