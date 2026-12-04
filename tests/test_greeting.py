"""The sample greeting."""

import pytest
from pydantic import ValidationError

import package_name


def test_greet() -> None:
    assert package_name.greet("Ada").text == "Hello, Ada!"


def test_greet_can_shout() -> None:
    assert package_name.greet("Ada", shout=True).text == "HELLO, ADA!"


def test_a_greeting_needs_a_name() -> None:
    with pytest.raises(ValidationError):
        package_name.greet("")
