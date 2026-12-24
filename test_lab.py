import unittest
from lab import *


class LabTests(unittest.TestCase):
    def test_internal_and_outer_gaps(self):
        from contextlib import closing
        with closing(fixture([2, 2, 3, 7, 11])) as db:
            self.assertEqual(gaps(db, 1, 10), [(1, 1), (4, 6), (8, 10)])
    def test_empty_large_range(self):
        from contextlib import closing
        with closing(fixture()) as db:
            self.assertEqual(gaps(db, 0, 10**9), [(0, 10**9)])
    def test_no_gap(self):
        from contextlib import closing
        with closing(fixture([-1, 0, 1])) as db:
            self.assertEqual(gaps(db, -1, 1), [])
    def test_bad_bounds(self):
        from contextlib import closing
        with closing(fixture()) as db, self.assertRaises(ValueError):
            gaps(db, 10, 1)
