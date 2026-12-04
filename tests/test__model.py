"""The frozen model base: immutable, strict about fields, and validated copies."""

import pytest
from pydantic import ValidationError

from package_name import Greeting


def test_a_model_is_frozen() -> None:
    with pytest.raises(ValidationError):
        Greeting(name="Ada").name = "Grace"


def test_unknown_fields_are_rejected() -> None:
    with pytest.raises(ValidationError):
        Greeting(name="Ada", volume=11)  # type: ignore[call-arg]


def test_replaced_changes_a_copy_and_keeps_the_original() -> None:
    original = Greeting(name="Ada")
    assert original.replaced(shout=True).text == "HELLO, ADA!"
    assert original.shout is False


def test_replaced_validates_the_copy() -> None:
    with pytest.raises(ValidationError):
        Greeting(name="Ada").replaced(name="")
