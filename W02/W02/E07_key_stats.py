"""Composition. How un-random is a sequence of keypresses? SOLUTION.

Run the tests:

    python3 -m doctest W02/E07_key_stats.py

No output means every test passed.

The oracle beats you because your typing has structure. These two functions
measure two kinds of structure directly, without any model at all.

QUESTION: for a genuinely random sequence, what would you expect switch_rate
to be? Write your answer in the comment at the bottom.
"""


def longest_run(history):
    """Return the length of the longest run of one repeated key.

    A run is a stretch of the same character. In "ffdff" the runs are
    "ff", "d", "ff", so the longest is 2.

    >>> longest_run("ffdff")
    2
    >>> longest_run("fffff")
    5
    >>> longest_run("fdfdfd")
    1
    >>> longest_run("f")
    1

    An empty history has no runs at all:

    >>> longest_run("")
    0
    """
    if not history:
        return 0
    best = 1
    count = 1
    for i in range(1, len(history)):
        if history[i] == history[i - 1]:
            count += 1
        else:
            count = 1
        best = max(best, count)
    return best


def switch_rate(history):
    """Return the fraction of keypresses that differed from the one before.

    Count the places where the key changed, and divide by the number of
    places where it could have changed, which is one less than the length.

    >>> switch_rate("fdfdfd")     # changes every time
    1.0
    >>> switch_rate("ffffff")     # never changes
    0.0
    >>> switch_rate("ffdd")       # one change out of three chances
    0.3333333333333333
    >>> round(switch_rate("fdfdff"), 2)
    0.8

    A sequence with no pairs in it has no chances to change, so there is
    nothing to average and we say 0.0 rather than dividing by zero:

    >>> switch_rate("f")
    0.0
    >>> switch_rate("")
    0.0
    """
    if len(history) < 2:
            return 0.0
    count = 0
    for i in range(1, len(history)):
        if history[i] != history[i - 1]:
            count += 1
    return count / (len(history) - 1)


# ANSWER: 0.5 as with a long run they'll become independent
# this means that with 2 options you've 1/2 as possibility
