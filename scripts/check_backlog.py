"""Validate Factory View data without interpreting proof text."""
from pathlib import Path
import re
import subprocess


def tracked(*roots):
    data = subprocess.check_output(['git', 'ls-files', '-z', '--', *roots])
    return set(data.decode().split('\0')) - {''}


def require(value, context):
    if not value:
        raise ValueError(context)


def tables(doc):
    rows = []
    for line in doc.splitlines() + ['']:
        if line.startswith('|'):
            require(line.endswith('|'), line)
            rows.append([x.strip() for x in line[1:-1].split('|')])
        elif rows:
            yield rows
            rows = []


def validate(doc, paths):
    items, index, matrix = tables(doc)
    for rows, header in [
            (items, 'Order|Item|Title|After|Proven by|Size|Issue'),
            (index, 'Path|Item'),
            (matrix, 'Check|Requires|Result|First item|Owner action')]:
        require(rows[0] == header.split('|') and len(rows) >= 3, header)
        require(rows[1] == ['---'] * len(rows[0]), rows[1])
        for row in rows[2:]:
            require(len(row) == len(rows[0]), row)
            require(all(row[:-1]) and (rows is items or row[-1]), row)

    ids = set()

    def links(value):
        require(all(i.strip() in ids for i in value.split(',')), value)

    for n, row in enumerate(items[2:], 1):
        order, key, title, after, proof, size, issue = row
        require(order == str(n) and key not in ids, row)
        require(re.fullmatch(r'[0-9]{3}-[a-z0-9]+(-[a-z0-9]+)*', key), key)
        require(size in ('S', 'M', 'L'), row)
        require(not issue or re.fullmatch(r'#[1-9][0-9]*', issue), row)
        if after != 'none':
            links(after)
        ids.add(key)
    seen = set()
    for path, refs in index[2:]:
        links(refs)
        require(path not in seen, path)
        seen.add(path)
    require(seen == paths, sorted(seen ^ paths))
    for row in matrix[2:]:
        require(row[3] in ids, row)
    return f'{len(ids)} items, {len(paths)} paths, zero unmapped'


def check():
    return validate(Path('docs/backlog.md').read_text(),
                    tracked('klippy', 'src'))


if __name__ == '__main__':
    print(check())
