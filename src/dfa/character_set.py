
from dataclasses import dataclass


@dataclass(frozen=True)
class CharacterSet:
    """Represents a set of characters accepted by a transition."""

    characters: frozenset[str]
    negated: bool = False

    def __init__(self, characters, negated=False):
        normalized = frozenset(characters)

        if not all(
            isinstance(char, str) and len(char) == 1
            for char in normalized
        ):
            raise ValueError("CharacterSet accepts single characters only.")

        object.__setattr__(self, "characters", normalized)
        object.__setattr__(self, "negated", negated)

    def matches(self, char: str) -> bool:
        """Check whether a character belongs to this character set."""
        if not isinstance(char, str) or len(char) != 1:
            return False

        found = char in self.characters
        return not found if self.negated else found

    def __contains__(self, char: str) -> bool:
        return self.matches(char)

