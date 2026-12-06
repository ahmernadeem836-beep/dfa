
from src.dfa.alphabet_partition import build_alphabet_partition
from src.dfa.character_set import CharacterSet


def test_overlapping_character_sets():
    result = build_alphabet_partition([
        CharacterSet("abc"),
        CharacterSet("bcd"),
    ])

    assert result == [
        ("a",),
        ("b", "c"),
        ("d",),
    ]


def test_literal_and_character_set_overlap():
    result = build_alphabet_partition([
        "a",
        CharacterSet("abc"),
    ])

    assert result == [
        ("a",),
        ("b", "c"),
    ]


def test_negated_character_set_requires_alphabet():
    charset = CharacterSet("a", negated=True)

    try:
        build_alphabet_partition([charset])
        assert False, "Expected ValueError"
    except ValueError:
        pass


def test_negated_character_set_with_alphabet():
    charset = CharacterSet("a", negated=True)

    result = build_alphabet_partition(
        [charset],
        alphabet=["a", "b", "c"],
    )

    assert result == [("b", "c")]
