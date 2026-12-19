import pytest

from lessons.lesson_01 import count_positive


@pytest.mark.parametrize("numbers, expected", [
    ([3, -1, 0, 7, 2], 3),
    ([], 0),
    ([0, -4], 0),
    ([5, 5], 2),
    ([-1, 1], 1),
])
def test_count_positive(numbers, expected):
    assert count_positive(numbers) == expected
