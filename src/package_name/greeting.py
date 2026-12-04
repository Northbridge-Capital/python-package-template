"""A sample public model and function that follow the code rules; replace them with your API."""

from __future__ import annotations

from pydantic import Field

from ._model import FrozenModel


class Greeting(FrozenModel):
    """A greeting for one person.

    Attributes
    ----------
    text
        The greeting as it is said.
    """

    name: str = Field(min_length=1, description="Who is greeted.")
    shout: bool = Field(default=False, description="Whether the greeting is upper-cased.")

    @property
    def text(self) -> str:
        """The greeting as it is said."""
        text = f"Hello, {self.name}!"
        return text.upper() if self.shout else text


def greet(name: str, *, shout: bool = False) -> Greeting:
    """Return a greeting.

    Parameters
    ----------
    name
        Who to greet.
    shout
        Whether to upper-case the greeting. Default: ``False``.

    Returns
    -------
    The greeting.
    """
    return Greeting(name=name, shout=shout)
