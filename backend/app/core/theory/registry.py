"""Theory reference registry primitives.

The registry is intentionally metadata-only at this stage. Engineering
equations should cite these records later, but formulas do not belong here.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class TheoryReference:
    """Metadata for a theory source or design reference."""

    key: str
    title: str
    source: str
    edition: str | None = None
    notes: str | None = None


class TheoryRegistry:
    """In-memory registry for theory reference metadata."""

    def __init__(self) -> None:
        self._references: dict[str, TheoryReference] = {}

    def register(self, reference: TheoryReference) -> None:
        """Register or replace a reference by key."""
        self._references[reference.key] = reference

    def get(self, key: str) -> TheoryReference | None:
        """Return a reference by key if it has been registered."""
        return self._references.get(key)

    def keys(self) -> tuple[str, ...]:
        """Return registered reference keys in deterministic order."""
        return tuple(sorted(self._references))
