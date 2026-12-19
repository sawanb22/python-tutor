import pytest

from lessons.lesson_02 import is_palindrome


@pytest.mark.parametrize("text, expected", [
    ("Madam", True),
    ("Never Odd Or Even", True),
    ("  A\tb a\n", True),
    ("Python", False),
    ("ab c", False),
    ("", True),
])
def test_palindrome(text, expected):
    assert is_palindrome(text) is expected
