
from .character_set import CharacterSet


def build_alphabet_partition(labels, alphabet=None):
    """
    Build disjoint character groups based on transition-label membership.

    Each group contains characters that match exactly the same labels.
    """

    labels = list(labels)
    universe = set(alphabet) if alphabet is not None else set()

    for label in labels:
        if isinstance(label, str):
            if len(label) != 1:
                raise ValueError("Literal symbols must be single characters.")
            universe.add(label)

        elif isinstance(label, CharacterSet):
            if label.negated and alphabet is None:
                raise ValueError(
                    "Negated character sets require an explicit alphabet."
                )

            if not label.negated:
                universe.update(label.characters)

        else:
            raise ValueError(f"Unsupported transition label: {label!r}")

    groups = {}

    for char in sorted(universe):
        signature = tuple(
            char == label if isinstance(label, str)
            else label.matches(char)
            for label in labels
        )

        if any(signature):
            groups.setdefault(signature, []).append(char)

    return [tuple(chars) for chars in groups.values()]
