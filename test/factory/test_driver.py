import sys
from pathlib import Path
import tempfile
import unittest


class Driver(unittest.TestCase):
    def test_build_discards_unconfigured_board(self):
        from unittest.mock import patch
        from scripts.factory import build

        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            config = Path('sim.config')
            (root / config).write_text('CONFIG_MACH_SIMU=y\n')
            # Model make 3.81 treating the first board link as up to date.
            (root / 'src/simu').mkdir(parents=True)
            (root / 'Makefile').write_text(
                'olddefconfig:\n'
                '\tmkdir out && ln -s ../src out/board\n'
                'all:\n'
                '\tmkdir -p out\n'
                '\ttest -L out/board || ln -s ../src/simu out/board\n'
                '\techo elf > out/klipper.elf\n'
                '\techo dict > out/klipper.dict\n')
            with patch('scripts.factory.shutil.which',
                       return_value='/usr/bin/true'):
                work, _, _ = build(root, config)
            self.assertEqual((work / 'out/board').resolve(),
                             (root / 'src/simu').resolve())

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
