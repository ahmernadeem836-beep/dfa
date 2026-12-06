
from src.dfa.regex_expression import (
    Regex,
    EMPTY,
    EPSILON,
    literal,
    union,
    concatenate,
    kleene_star,
)


def test_literal():
    assert str(literal("a")) == "a"


def test_union():
    a = literal("a")
    b = literal("b")

    assert str(union(a, b)) == "(a|b)"


def test_union_with_empty_language():
    a = literal("a")

    assert union(a, EMPTY) == a
    assert union(EMPTY, a) == a


def test_concatenation():
    a = literal("a")
    b = literal("b")

    assert str(concatenate(a, b)) == "ab"


def test_concatenation_with_epsilon():
    a = literal("a")

    assert concatenate(a, EPSILON) == a
    assert concatenate(EPSILON, a) == a


def test_concatenation_with_empty_language():
    a = literal("a")

    assert concatenate(a, EMPTY) == EMPTY


def test_kleene_star():
    a = literal("a")

    assert str(kleene_star(a)) == "(a)*"


def test_kleene_star_of_epsilon():
    assert kleene_star(EPSILON) == EPSILON


def test_kleene_star_of_empty_language():
    assert kleene_star(EMPTY) == EPSILON
