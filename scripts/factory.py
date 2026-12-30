"""Local offline checks."""
from pathlib import Path
import sys
import unittest

from scripts.check_backlog import check, tracked


def syntax():
    paths = tracked('klippy', 'scripts', 'test/factory')
    sources = sorted(p for p in paths if p.endswith('.py')
                     and p != 'scripts/stepstats.py')
    if not sources:
        raise ValueError('no sources')
    for path in sources:
        compile(Path(path).read_bytes(), path, 'exec')
    return f'{len(sources)} Python sources'


def tests():
    suite = unittest.defaultTestLoader.discover('test/factory')
    result = unittest.TextTestRunner().run(suite)
    if not result.testsRun or not result.wasSuccessful() or result.skipped:
        raise ValueError('incomplete unit tests')
    return f'{result.testsRun} tests'


if __name__ == '__main__':
    if sys.argv[1] != 'ci-fast':
        sys.exit('FAIL unsupported goal')
    print('PASS backlog', check())
    print('PASS syntax', syntax())
    print('PASS unit', tests())
