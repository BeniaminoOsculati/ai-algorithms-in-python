"""Each algorithm on the other one's data.

Run the tests:

    python3 -m doctest 06-dynamic-programming/E06_wrong_tool.py

No output means every test passed.

Levenshtein is for symbols and DTW is for numbers. Nothing stops you running
either on the other kind of data, and what goes wrong is worth understanding:
each algorithm has an assumption built into it, and the assumption only shows
itself when it is false.

Write both functions, then answer the questions from what the doctests show.

QUESTION 1: `levenshtein` compares items with `==`, and two measured floats are
almost never exactly equal. What does the distance degenerate to? Does `tol`
really fix it?

QUESTION 2: `dtw_symbols("bookkeeper", "bokeper")` is 0.0, meaning DTW calls
the misspelling a perfect match. Explain why, and say whether DTW could ever be
used for spellchecking. Write your answers in the comments at the bottom.
"""

INF = float("inf")


def levenshtein_tol(a, b, tol):
    """Edit distance on numbers, counting two values equal if within tol.

    >>> levenshtein_tol([1.0, 2.0, 3.0], [1.0, 2.0, 3.0], 0.0)
    0
    >>> levenshtein_tol([1.0, 2.0, 3.0], [1.05, 2.0, 3.0], 0.0)
    1
    >>> levenshtein_tol([1.0, 2.0, 3.0], [1.05, 2.0, 3.0], 0.1)
    0
    >>> levenshtein_tol([1.0, 2.0, 3.0], [1.0, 1.0, 2.0, 3.0], 0.1)
    1
    >>> levenshtein_tol([1.0], [999.0], 0.1)
    1
    """
    D = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) + 1):
        D[i][0] = i
    for j in range(len(b) + 1):
        D[0][j] = j
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            cost = (0 if abs(a[i-1] - b[j-1]) <= tol else 1)
            D[i][j] = min(D[i - 1][j] + 1, 
                        D[i][j - 1] + 1, 
                        D[i - 1][j - 1] + cost)
    return D[-1][-1]


def dtw_symbols(a, b):
    """DTW on symbols, costing 0 for a match and 1 for a mismatch.

    >>> dtw_symbols("abc", "abc")
    0.0
    >>> dtw_symbols("abc", "xyz")
    3.0
    >>> dtw_symbols("aab", "ab")
    0.0
    >>> dtw_symbols("bookkeeper", "bokeper")
    0.0
    """
    D = [[INF] * (len(b) + 1) for _ in range(len(a) + 1)]
    D[0][0] = 0.0
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            cost = (0 if a[i-1] == b[j-1] else 1)
            D[i][j] = cost + min(D[i - 1][j], 
                                D[i][j - 1], 
                                D[i - 1][j - 1])
    return D[-1][-1]


# ANSWER 1: With tol = 0, any two different numbers are treated as equally wrong.
# So 1.0 vs 1.05 gets the same score as 1.0 vs 999.0.
# Every pair of different numbers costs 1, so the distance just counts mismatched positions and ignores the values
# Adding tol helps a bit, but it still creates a simple pass/fail check. 
# DTW's abs(x - y) is better because it uses the actual size of the difference.

# ANSWER 2: DTW cannot properly detect extra or missing repeated letters.
# DTW has no delete step: it can match the same letter again for free.
# "bookkeeper" and "bokeper" match with a distance of exactly 0.
# That makes DTW a poor choice for spell checking, because repeated letters are common
# mistakes you want to catch. Its flexibility is useful for time series, but not for words.