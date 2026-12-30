import unittest


class Packet(unittest.TestCase):
    def test_wrong_length(self):
        from scripts.factory import packet
        with self.assertRaises(ValueError):
            packet(expected=9)

    def test_corruption(self):
        from scripts.factory import packet
        self.assertIn('rejected', packet(smoke=True))
