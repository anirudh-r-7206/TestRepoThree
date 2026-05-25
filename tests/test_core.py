"""Unit tests for the TestRepoThree module."""

import pytest
from test_repo_three import greet, add


class TestGreet:
    def test_greet_returns_greeting(self):
        assert greet("World") == "Hello, World!"

    def test_greet_with_name(self):
        assert greet("Alice") == "Hello, Alice!"

    def test_greet_empty_name_raises(self):
        with pytest.raises(ValueError):
            greet("")


class TestAdd:
    def test_add_integers(self):
        assert add(1, 2) == 3

    def test_add_floats(self):
        assert add(1.5, 2.5) == 4.0

    def test_add_negative(self):
        assert add(-1, 1) == 0

    def test_add_zero(self):
        assert add(0, 0) == 0
