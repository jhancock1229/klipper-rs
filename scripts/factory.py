"""Local offline checks."""
from pathlib import Path
import sys
import unittest

from scripts.check_backlog import check, tracked


def source(name, root=Path.cwd()):
    path = root / name
    if not path.resolve().is_relative_to(root.resolve()):
        raise ValueError(f'path escapes checkout: {name}')
    if not path.is_file():
        raise FileNotFoundError(name)
    return path


def syntax():
    paths = tracked('klippy', 'scripts', 'test/factory')
    sources = sorted(p for p in paths if p.endswith('.py')
                     and p != 'scripts/stepstats.py')
    if not sources:
        raise ValueError('no sources')
    for path in sources:
        compile(source(path).read_bytes(), path, 'exec')
    return f'{len(sources)} Python sources'


def tests():
    suite = unittest.defaultTestLoader.discover('test/factory')
    result = unittest.TextTestRunner().run(suite)
    if not result.testsRun or not result.wasSuccessful() or result.skipped:
        raise ValueError('incomplete unit tests')
    return f'{result.testsRun} tests'


def packet(smoke=False, expected=8):
    from klippy.msgproto import MessageParser
    parser = MessageParser()
    frame = [8, 16, 1, 0, 40, 94, 159, 126]
    length = parser.check_packet(frame)
    fields = parser.parse(frame)
    if length != expected or fields != {
            '#name': 'identify', 'offset': 0, 'count': 40}:
        raise ValueError((length, fields))
    result = f'identify offset=0 count=40 length={length}'
    if smoke:
        frame[4] ^= 1
        if parser.check_packet(frame) != -1:
            raise ValueError('corrupt packet accepted')
        result += ', corrupted copy rejected'
    return result


if __name__ == '__main__':
    if sys.argv[1] in ('run', 'smoke'):
        print('PASS', sys.argv[1], packet(sys.argv[1] == 'smoke'))
        sys.exit(0)
    if sys.argv[1] != 'ci-fast':
        sys.exit('FAIL unsupported goal')
    print('PASS backlog', check())
    print('PASS syntax', syntax())
    print('PASS unit', tests())
