"""The REPLACE_ME package."""

from importlib.metadata import version

from .greeting import Greeting, greet

__version__ = version("REPLACE_ME")

__all__ = ["Greeting", "__version__", "greet"]
