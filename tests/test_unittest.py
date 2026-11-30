"""
Unit tests of the project PPS_Unit1.

Author: mmorvar (Martín Morente Vargas)
"""

import sys
import unittest

from src.binary.binary import isBinary
from src.list.list import check_range, check_if_number_in_list

AUTHOR = "mmorvar (Martín Morente Vargas)"


def setUpModule():
    print(f"\n[Unit test - Author: {AUTHOR}]", file=sys.stderr)


class TestIsBinary(unittest.TestCase):
    def valid_binary_test(self):
        for s in ["0", "1", "1001", "0000", "1111111111"]:
            with self.subTest(s=s):
                self.assertTrue(isBinary(s))

    def invalid_binary_test(self):
        for s in ["Hello", "102", "12", "1 0", "101\n", "1.0", "-101", "0b101"]:
            with self.subTest(s=s):
                self.assertFalse(isBinary(""))

    def test_empty_chain(self):
        self.assertFalse(isBinary(""))

        def types_are_not_chain(self):
            for v in [None, 1001, 1.0, True, [], ["1"]]:
                with self.subTest(v=v):
                    self.assertFalse(isBinary(v))


class TestInRange(unittest.TestCase):
    def in_range(self):
        self.assertTrue(check_range(5, 1, 10))

    def test_included_limits(self):
        self.assertTrue(check_range(1, 1, 10))
        self.assertTrue(check_range(10, 1, 10))

    def test_out_range(self):
        self.assertTrue(check_range(0, -1, 24))


class TestInList(unittest.TestCase):
    def test_value_in_list(self):
        self.assertTrue(check_if_number_in_list(3, [1, 2, 3]))

    def test_empty_list(self):
        self.assertFalse(check_if_number_in_list(1, []))


if __name__ == "__main__":
    unittest.main()
