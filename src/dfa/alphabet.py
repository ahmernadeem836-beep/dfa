
from dataclasses import dataclass


@dataclass(frozen=True)
class Alphabet:
    """
    Represents the input alphabet of a finite automaton.

    Symbols are stored as immutable, unique strings.
    """

    symbols: frozenset[str]

    def __init__(self, symbols):
        normalized = frozenset(symbols)

        if not all(isinstance(symbol, str) and symbol for symbol in normalized):
            raise ValueError("Every alphabet symbol must be a non-empty string.")

        object.__setattr__(self, "symbols", normalized)

    def contains(self, symbol: str) -> bool:
        """Check whether a symbol belongs to this alphabet."""
        return symbol in self.symbols

    def __contains__(self, symbol: str) -> bool:
        return self.contains(symbol)

    def __len__(self) -> int:
        return len(self.symbols)

    def __iter__(self):
        return iter(sorted(self.symbols))
