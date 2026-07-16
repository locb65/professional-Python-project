import pytest

from my_project.main import greet


def test_greet_returns_message() -> None:
    assert greet("Loc") == "Hello, Loc!"


def test_greet_removes_surrounding_spaces() -> None:
    assert greet("  Loc  ") == "Hello, Loc!"


def test_greet_rejects_empty_name() -> None:
    with pytest.raises(ValueError, match="Name cannot be empty."):
        greet("   ")
