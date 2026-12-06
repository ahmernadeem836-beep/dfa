
from dataclasses import dataclass


@dataclass(frozen=True)
class Regex:
    expression: str

    def __str__(self):
        return self.expression


EMPTY = Regex("∅")
EPSILON = Regex("ε")


def literal(symbol: str) -> Regex:
    if not isinstance(symbol, str) or len(symbol) != 1:
        raise ValueError("A literal must be exactly one character.")

    return Regex(symbol)


def union(left: Regex, right: Regex) -> Regex:
    if left == EMPTY:
        return right

    if right == EMPTY:
        return left

    if left == right:
        return left

    return Regex(f"({left}|{right})")


def concatenate(left: Regex, right: Regex) -> Regex:
    if left == EMPTY or right == EMPTY:
        return EMPTY

    if left == EPSILON:
        return right

    if right == EPSILON:
        return left

    return Regex(f"{left}{right}")


def kleene_star(expression: Regex) -> Regex:
    if expression == EMPTY or expression == EPSILON:
        return EPSILON

    if expression.expression.endswith("*"):
        return expression

    return Regex(f"({expression})*")
