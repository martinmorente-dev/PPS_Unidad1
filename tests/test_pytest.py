"""
Exercise 5 - Test suite using pytest.

Author: mmorvar (Martín Morente Vargas)
"""

import pytest

from src.binary.binary import isBinary
from src.list.list import check_range, check_if_number_in_list


@pytest.mark.parametrize("s", ["0", "1", "1001", "0000", "1111111111"])
def test_valid_binary_strings(s):
    assert isBinary(s) is True


@pytest.mark.parametrize(
    "s", ["Hola", "102", "12", "1 0", " 101", "101\n", "1.0", "-101", "0b101", ""]
)
def test_invalid_binary_strings(s):
    assert isBinary(s) is False


@pytest.mark.parametrize("value", [None, 1001, 1.0, True, [], ["1"]])
def test_binary_rejects_non_string_types(value):
    assert isBinary(value) is False


@pytest.mark.parametrize(
    "value,minimum,maximum,expected",
    [
        (5, 1, 10, True),  # inside the range
        (1, 1, 10, True),  # lower bound
        (10, 1, 10, True),  # upper bound
        (0, 1, 10, False),  # just outside
        (11, 1, 10, False),
        (3, 3, 3, True),  # single-value range
        (4, 3, 3, False),
        (5, 10, 1, False),  # inverted range
        (-2.5, -5, 0, True),  # negatives and decimals
        (0.0001, -5, 0, False),
    ],
)
def test_is_in_range(value, minimum, maximum, expected):
    assert check_range(value, minimum, maximum) is expected


@pytest.mark.parametrize(
    "value,items,expected",
    [
        (3, [1, 2, 3], True),
        (4, [1, 2, 3], False),
        (1, [], False),
        ("a", ["a", "b"], True),
        ("A", ["a", "b"], False),
        (None, [None], True),
        (None, [0, ""], False),
    ],
)
def test_is_in_list(value, items, expected):
    assert check_if_number_in_list(value, items) is expected


@pytest.mark.parametrize("invalid", [None, 5, "123"])
def test_is_in_list_invalid_type(invalid):
    with pytest.raises(TypeError):
        check_if_number_in_list(1, invalid)
