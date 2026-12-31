"""Local offline checks."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import os
import re
import shutil
import subprocess
import tempfile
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


class Block(Exception):
    """An unavailable prerequisite, never a failed command."""


class Report:
    def __init__(self, emit=print):
        self.emit = emit
        self.counts = [0, 0, 0]

    def run(self, name, action):
        try:
            detail = action()
            status = 0
        except Block as exc:
            status, detail = 2, str(exc)
        except Exception as exc:
            status, detail = 1, str(exc)
        self.counts[status] += 1
        self.emit(('PASS', 'FAIL', 'BLOCKED')[status], name, detail,
                  flush=True)
        return status == 0

    def exit(self, strict):
        passed, failed, blocked = self.counts
        return int(not passed or failed > 0 or (strict and blocked > 0))


def tools(*names):
    missing = [n for n in names if not shutil.which(n)]
    if missing:
        raise Block('missing ' + ', '.join(missing))


def command(args, cwd=None, env=None):
    result = subprocess.run(args, cwd=cwd, env=env, capture_output=True,
                            text=True, errors='replace')
    if result.returncode:
        raise ValueError(f'{args[0]} exited {result.returncode}: '
                         + (result.stdout + result.stderr)[-1200:])
    return 'exit 0'


def required(path):
    if path.is_symlink() or not path.is_file() or not path.stat().st_size:
        raise ValueError(f'missing or empty output {path.name}')
    return path


def discover(paths, folder, suffix):
    found = sorted(Path(p) for p in paths if Path(p).parent == Path(folder)
                   and p.endswith(suffix))
    if not found:
        raise ValueError('empty discovery in ' + folder)
    for path in found:
        if not re.fullmatch(r'[A-Za-z0-9_][A-Za-z0-9_.-]*', path.name):
            raise ValueError(f'unsafe fixture name {path}')
    return found


def dictionary(name, fresh):
    if name not in fresh:
        raise Block('missing fresh ' + name)
    return required(fresh[name])


def compile_object(cc, filename):
    tools(cc)
    with tempfile.TemporaryDirectory() as d:
        obj = Path(d, 'probe.o')
        command([cc, '-c', str(source(filename)), '-o', str(obj)])
        required(obj)
    return filename


def snapshot(root, paths):
    errors = []
    for name in sorted(paths):
        try:
            path = source(name)
        except (OSError, ValueError) as exc:
            errors.append(str(exc))
            continue
        dest = root / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(path, dest)
    if errors:
        raise ValueError(', '.join(errors))
    return f'{len(paths)} tracked inputs'


PREFIX = {'AR100': 'or1k-elf-', 'PRU': 'pru-', 'AVR': 'avr-',
          'LINUX': '', 'SIMU': ''}


def build(root, config):
    data = required(root / config).read_text()
    for line in data.splitlines():
        if line and not line.startswith('#') and not re.fullmatch(
                r'CONFIG_\w+=(?:y|n|[0-9]+)', line):
            raise ValueError('unsafe config assignment')
    arch = re.findall(r'^CONFIG_MACH_(\w+)=y$', data, re.M)
    if not arch:
        raise ValueError('missing architecture')
    prefix = PREFIX.get(arch[0], 'arm-none-eabi-')
    bindirs = [Path.cwd() / 'ci_build' / folder / 'bin'
               for folder in ('pru-elf', 'or1k-elf')]
    search = os.pathsep.join([str(d) for d in bindirs] + [os.environ['PATH']])
    programs = ['make', 'python3'] + [prefix + name for name in
                'gcc as ld objcopy objdump strip cpp readelf'.split()]
    missing = [p for p in programs if not shutil.which(p, path=search)]
    if missing:
        raise Block('missing ' + ', '.join(missing))
    if 'RPXXXX' in arch:
        tools('g++')
    if 'LINUX' in arch and sys.platform != 'linux':
        raise Block('Linux headers and runtime')
    work = root / config.stem
    work.mkdir()
    for name in ('Makefile', 'lib', 'scripts', 'src', 'klippy'):
        (work / name).symlink_to(root / name)
    shutil.copy(root / config, work / '.config')
    env = dict(os.environ)
    for key in ('CC', 'MAKEFLAGS', 'MAKEOVERRIDES', 'MFLAGS', 'MAKEFILES'):
        env.pop(key, None)
    for tool in ('readelf', 'objdump'):
        (work / tool).symlink_to(shutil.which(prefix + tool, path=search))
    env['PATH'] = str(work) + os.pathsep + search
    make = ['make', '-j4', 'CPP=' + prefix + 'cpp']
    command(make + ['olddefconfig'], work, env)
    # Make 3.81 can reuse a board link created before .config was complete
    # when both timestamps fall in the same second.
    shutil.rmtree(work / 'out', ignore_errors=True)
    command(make + ['all'], work, env)
    required(work / 'out/klipper.elf')
    required(work / 'out/klipper.dict')
    return work, env, prefix


def firmware(report, root, configs):
    fresh = {}

    def attempt(cfg):
        try:
            return build(root, cfg)
        except Exception as exc:
            return exc

    with ThreadPoolExecutor(max_workers=4) as pool:
        for cfg, result in zip(configs, pool.map(attempt, configs)):
            def artifact():
                if isinstance(result, Exception):
                    raise result
                return 'ELF and dictionary generated'

            ok = report.run('build ' + cfg.name, artifact)

            def consume(kind):
                if not ok:
                    raise Block('requires build ' + cfg.name)
                work, env, prefix = result
                if kind == 'dictionary':
                    name = cfg.stem + '.dict'
                    dest = root / 'dict' / name
                    shutil.copy(work / 'out/klipper.dict', dest)
                    fresh[name] = required(dest)
                    return name
                for elf in sorted((work / 'out').glob('*.elf')):
                    required(elf)
                    if kind == 'size':
                        if not shutil.which(prefix + 'size', path=env['PATH']):
                            raise Block('missing ' + prefix + 'size')
                        command([prefix + 'size', str(elf)], work, env)
                    else:
                        command(['objdump', '-t', str(elf)], work, env)
                        command(['scripts/check-software-div.sh', '.config',
                                 str(elf)], work, env)
                return 'all ELF files'

            for kind in ('dictionary', 'size', 'division'):
                report.run(kind + ' ' + cfg.name, lambda: consume(kind))
    return fresh


def inputs(root, case):
    names = set()
    configs = 0
    for line in required(root / case).read_text().splitlines():
        parts = line.partition('#')[0].split()
        if not parts:
            continue
        if parts[0] in ('CONFIG', 'GCODE'):
            path = case.parent / parts[1]
            fixture = source(path, root)
            if parts[0] == 'CONFIG':
                for line in fixture.read_text().splitlines():
                    if re.match(r'(?i)^\s*\[include\s', line):
                        raise ValueError(f'unreviewed include in {path}')
                    option = re.match(
                        r'(?i)^\s*(?:path|filename)\s*[:=]\s*(.*)', line)
                    if option:
                        target = (root / option[1]).resolve()
                        if not target.is_relative_to(root):
                            raise ValueError(f'escaping path in {path}')
            configs += parts[0] == 'CONFIG'
        elif parts[0] == 'DICTIONARY':
            for token in parts[1:]:
                if not re.fullmatch(r'(?:\w+=)?[\w-]+\.dict', token):
                    raise ValueError('invalid dictionary ' + token)
                names.add(token.split('=')[-1])
    if not configs or not names:
        raise ValueError('incomplete batch case')
    return names


def host(report, root, cases, fresh):
    for major, folder in [(3, 'python-env'), (2, 'python2-env')]:
        interpreter = Path.cwd() / 'ci_build' / folder / 'bin/python'

        def imports():
            if not interpreter.is_file():
                raise Block(f'{folder}/bin/python and '
                            'scripts/klippy-requirements.txt')
            command([interpreter, '-c', 'import sys; sys.exit('
                     f'sys.version_info[0] != {major})'], root)
            probe = subprocess.run([
                interpreter, '-c',
                ('from importlib.util import find_spec; ' if major == 3
                 else 'from pkgutil import find_loader as find_spec; ')
                + 'print(" ".join(n for n in '
                '"greenlet cffi jinja2 markupsafe serial can".split() '
                'if find_spec(n) is None))'],
                cwd=root, check=True, text=True, capture_output=True)
            if probe.stdout.strip():
                raise Block('scripts/klippy-requirements.txt missing '
                            + probe.stdout.strip())
            command([interpreter, 'klippy/klippy.py', '--import-test'], root)
            return 'all modules'

        ready = report.run('import ' + folder, imports)
        for case in cases:
            def batch():
                names = inputs(root, case)
                missing = sorted(names - fresh.keys())
                if not ready:
                    missing.append(folder + ' import')
                if missing:
                    raise Block('requires ' + ', '.join(missing))
                for name in names:
                    dictionary(name, fresh)
                return command([interpreter, 'scripts/test_klippy.py',
                                '-d', 'dict', case], root)

            report.run(folder + ' ' + case.name, batch)


def broad(report):
    report.run('cc', lambda: compile_object('cc', 'klippy/chelper/trapq.c'))
    report.run('ARM', lambda: compile_object(
        'arm-none-eabi-gcc', 'src/generic/crc16_ccitt.c'))
    paths = tracked('Makefile', 'lib', 'scripts', 'src', 'klippy',
                    'test', 'config', 'docs')
    with tempfile.TemporaryDirectory() as d:
        root = Path(d).resolve()
        report.run('snapshot', lambda: snapshot(root, paths))
        report.run('whitespace', lambda: command(
            ['scripts/check_whitespace.sh'], root))
        (root / 'dict').mkdir()
        configs, cases = [], []
        for folder, ext, result in [('test/configs', '.config', configs),
                                    ('test/klippy', '.test', cases)]:
            def find():
                result.extend(discover(paths, folder, ext))
                return len(result)
            report.run('discover ' + folder, find)
        fresh = firmware(report, root, configs)
        host(report, root, cases, fresh)


def main(goal):
    report = Report()
    print('Scope', goal, 'offline simulation and file-only checks')
    if goal.startswith('ci'):
        report.run('backlog', check)
        report.run('syntax', syntax)
        report.run('unit', tests)
    if goal in ('run', 'ci', 'ci-full'):
        report.run('run', packet)
    if goal in ('smoke', 'ci', 'ci-full'):
        report.run('smoke', lambda: packet(True))
    if goal in ('ci', 'ci-full'):
        try:
            broad(report)
        except Exception as exc:
            report.counts[1] += 1
            print('FAIL driver', exc)
    print('PASS %d FAIL %d BLOCKED %d' % tuple(report.counts))
    return report.exit(goal != 'ci')


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
