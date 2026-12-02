"""Adding arrays whose shapes do not match.

Run the tests:

    python3 -m doctest 07-numpy-image-similarity/E03_broadcast.py

No output means every test passed.

Numpy stretches a length-1 axis to fit, so a column of 4 and a row of 4 add
up to a 4 by 4 table. Nothing is copied: the stretching is a fiction Numpy
maintains while it reads the values.

Each function below should be one line of Numpy, with no loop.

QUESTION: in combine, c can be added just as it comes, but b cannot. Why
does one of them need reshaping and the other does not?
Answer in the comment at the bottom.
"""
import numpy as np


def combine(A, b, c, d):
    """Build the table z, where

        z[i, j] = A[i, j] + b[i] + c[j] + d

    A is 2-D with n rows and m columns, b has n entries, c has m entries,
    and d is a single number.

    >>> A = np.zeros((4, 4))
    >>> b = np.array([10.0, 20.0, 30.0, 40.0])
    >>> c = np.array([1.0, 2.0, 3.0, 4.0])
    >>> combine(A, b, c, 100.0)
    array([[111., 112., 113., 114.],
           [121., 122., 123., 124.],
           [131., 132., 133., 134.],
           [141., 142., 143., 144.]])
    >>> A = np.array([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])
    >>> combine(A, np.array([0.0, 10.0]), np.array([0.0, 0.0, 100.0]), 1.0)
    array([[  2.,   3., 104.],
           [ 15.,  16., 117.]])
    """
    return A + b.reshape(-1, 1) + c + d


def times_table(n):
    """Return the n by n multiplication table.

    Make a row 1, 2, ..., n and a column of the same numbers, and multiply.

    >>> times_table(3)
    array([[1, 2, 3],
           [2, 4, 6],
           [3, 6, 9]])
    >>> int(times_table(5)[4, 4])
    25
    """
    return np.arange(1, n + 1).reshape(-1, 1) * np.arange(1, n + 1)


# ANSWER: b has to be computed as a column, b has n entries but gets lined up against A's last axis so:
# A: (n,m)
# b:   (n,) -> if n and m differ it gets error
# with the reshape of b it turns into (n,1) which works for the example above for the stretching mechanism
# for c it works well because numpy is shaping from the right, so shape (m,) is considered (1, m) and so:
# A: (n,m)
# c:   (m) -> A's last axis, m == m so it works 
