"""sorted with a key, and the classic sort bug.

Run the tests:

    python3 -m doctest 03-recursion-nested-data/E02_sort_by_key.py

No output means every test passed.

QUESTION: why does xs = xs.sort() throw away your list? Write your answer
in the comment at the bottom.
"""


def sort_by_mass(pairs):
    """Sort a list of (name, mass) tuples by mass, lightest first.

    Return a new list. The argument must not be changed.

    >>> sort_by_mass([("frame", 2200), ("spoke", 5), ("tyre", 320)])
    [('spoke', 5), ('tyre', 320), ('frame', 2200)]
    >>> sort_by_mass([])
    []

    >>> parts = [("frame", 2200), ("spoke", 5)]
    >>> sort_by_mass(parts)
    [('spoke', 5), ('frame', 2200)]
    >>> parts
    [('frame', 2200), ('spoke', 5)]
    """
    return sorted(pairs, key=lambda el: el[1])


def heaviest(pairs):
    """Return the name of the heaviest part.

    Use max with the same key, rather than sorting and taking the last one.

    >>> heaviest([("frame", 2200), ("spoke", 5), ("tyre", 320)])
    'frame'
    >>> heaviest([("spoke", 5)])
    'spoke'
    """
    return max(pairs, key=lambda el: el[1])[0]


# ANSWER: because the .sort() works in place and returns None as value, so we're saving None in xs variables
