from typing import Iterable


def argmin(elements: Iterable) -> int:
    """Returns first index of smallest element."""
    return min(enumerate(elements), key=lambda x: x[1])[0]


def argmax(elements: Iterable) -> int:
    """Returns first index of largest element."""
    return max(enumerate(elements), key=lambda x: x[1])[0]
