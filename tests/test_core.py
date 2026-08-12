import pytest

from src.main import add_numbers, greet


def test_greet_normal():
    assert greet("Alice") == "Hello, Alice"


def test_greet_whitespace():
    assert greet("  Bob  ") == "Hello, Bob"


def test_greet_empty():
    assert greet("") == "Hello, World"


def test_greet_none_raises():
    with pytest.raises(TypeError):
        greet(None)


def test_add_integers():
    assert add_numbers(2, 3) == 5


def test_add_floats():
    assert add_numbers(2.5, 0.5) == 3.0


def test_add_invalid_type_raises():
    with pytest.raises(TypeError):
        add_numbers("a", 1)
