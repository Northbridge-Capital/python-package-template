"""The immutable pydantic base for the package's value objects."""

from __future__ import annotations

from typing import Self

from pydantic import BaseModel, ConfigDict


class FrozenModel(BaseModel):
    """An immutable pydantic base for every value object, with unknown fields rejected."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    # model_copy(update=...) would skip validation.
    def replaced(self, **changes: object) -> Self:
        """Return a copy with some fields changed, validated like a new instance."""
        current = {name: getattr(self, name) for name in type(self).model_fields}
        return type(self).model_validate({**current, **changes})
