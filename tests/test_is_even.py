import pytest

from lessons.is_even import is_even


@pytest.mark.parametrize("num, expected", [(4, True), (7, False), (0, True), (-2, True), (-3, False)])
def test_is_even(num, expected):
    assert is_even(num) is expected
