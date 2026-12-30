import unittest

DOC = """| Order | Item | Title | After | Proven by | Size | Issue |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 002-one | Capture | none | cmp matches | S | |
| 2 | 003-two | Compare | 002-one | test passes | M | #2 |

| Path | Item |
| --- | --- |
| src/a | 003-two |

| Check | Requires | Result | First item | Owner action |
| --- | --- | --- | --- | --- |
| Build | cc | PASS | 002-one | Keep |
"""


class Backlog(unittest.TestCase):
    def test_contract(self):
        from scripts.check_backlog import validate
        validate(DOC, {'src/a'})
        for old, new in [('Order | Item', 'Item | Order'), ('S | |', 'S |'),
                         ('003-two', '002-one'), ('none', '003-two'),
                         ('M |', 'X |'), ('cmp matches', ''),
                         ('002-one | Keep', '009-bad | Keep'),
                         ('src/a', 'src/b')]:
            with self.subTest(old=old), self.assertRaises(ValueError):
                validate(DOC.replace(old, new), {'src/a'})
