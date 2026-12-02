"""Edit distance in one row.

Run the tests:

    python3 -m doctest 06-dynamic-programming/E04_one_row.py

No output means every test passed.

The reference program showed that `D[i][j]` needs only two cells from the row above and
the one immediately to its left. So the whole table is never needed: two lists
are enough, the row we finished and the row we are building.

Your `levenshtein_row` must return exactly what `E01`'s `levenshtein` returns.

**Do not build a table.** The point of the exercise is the space, and a grid of
`(len(a)+1) x (len(b)+1)` cells gives the right answers while missing that
entirely. Nothing here checks. You are on your honour, and the interview is
where it gets asked about.
"""

from E01_editdist import levenshtein
def levenshtein_row(a, b):
    """Edit distance, holding only two rows at a time.

    >>> levenshtein_row("kitten", "sitting")
    3
    >>> levenshtein_row("ACGTACGTAC", "CGTACGTACA")
    2
    >>> levenshtein_row("", "abc")
    3
    >>> levenshtein_row("abc", "abc")
    0
    >>> levenshtein_row("", "")
    0

    It must agree with the full-table version everywhere:

    >>> pairs = [("kitten", "sitting"), ("flaw", "lawn"), ("", "abc")]
    >>> all(levenshtein_row(a, b) == levenshtein(a, b) for a, b in pairs)
    True
    """
    prev = list(range(0, len(b)+1))
    for i in range(1, len(a)+1):
        curr = [i]
        for j in range(1, len(b)+1):
            cost = 0 if a[i - 1] == b[j - 1] else 1
            curr.append(min(prev[j] + 1,
                            curr[j - 1] + 1,
                            prev[j - 1] + cost))
        prev = curr
    return prev[-1]
