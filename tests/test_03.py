import pytest
from lessons.lesson_03 import main


@pytest.mark.parametrize("bill, people, expected", [
    ("100", "3", "Each person pays: 33.33"),
    ("10.50", "3", "Each person pays: 3.50"),
    ("0", "2", "Each person pays: 0.00"),
    ("100", "0", "Enter at least one person."),
    ("0", "0", "Enter at least one person."),
    ("100", "-2", "Enter at least one person."),
])
def test_share(monkeypatch, capsys, bill, people, expected):
    answers = iter([bill, people])
    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))
    main()
    assert capsys.readouterr().out.strip() == expected
