"""The same walk, collecting instead of adding.

Run the tests:

    python3 -m doctest 03-recursion-nested-data/E04_flatten.py

No output means every test passed.
"""


def flatten(items):
    """Return a flat list of every number in items, in the order they appear.

    Same two cases as nested_sum. The only difference is what you do with
    the answer from below: append adds one item, extend adds all the items
    of another list.

    >>> flatten([1, 2, 3])
    [1, 2, 3]
    >>> flatten([1, [2, 3], [4, [5]]])
    [1, 2, 3, 4, 5]
    >>> flatten([])
    []
    >>> flatten([[], [[]]])
    []
    >>> flatten([[[[7]]]])
    [7]
    """
    flat_items = []
    for item in items:
        if isinstance(item, list):
            flat_items.extend(flatten(item))
        else:
            flat_items.append(item)
    return flat_items
