"""The accumulator pattern.

Run the tests:

    python3 -m doctest 01-python-fundamentals/E06_cumsum.py

No output means every test passed.
"""


def cumsum(L):
    """Return the cumulative sum of L. A tuple input still returns a list.

    >>> cumsum([1, 2, 3])
    [1, 3, 6]
    >>> cumsum([5, 5, 5])
    [5, 10, 15]
    >>> cumsum([])
    []
    >>> cumsum([5])
    [5]
    >>> cumsum((5, 5, 5))
    [5, 10, 15]
    """
    result = []
    count = 0
    for i in L:
        count += i
        result.append(count)
    return result

