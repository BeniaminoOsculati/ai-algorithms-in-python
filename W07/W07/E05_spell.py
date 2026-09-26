"""Composition. Spelling suggestions.

Run the tests:

    python3 -m doctest W07/E05_spell.py

No output means every test passed.

A spellchecker offers the dictionary words closest to what you typed. That is
edit distance, run once for every word in the dictionary. A real word list has
100,000 entries, which is why we wanted the cheap version in E04: once your
`levenshtein_row` works, it drops straight in here.

QUESTION: `suggest` sorts on `(distance, word)` rather than on `distance`
alone. What would change if it sorted on `distance` alone, and is that a
problem with the function or only with the test? Write your answer in the
comment at the bottom.
"""

from E01_editdist import levenshtein

# Given: a small word list, so the doctests need no real dictionary.
WORDS = ["cat", "cart", "car", "cast", "case", "bat", "dog"]


def suggest(word, words, n=3):
    """Return the n words closest to `word`, nearest first.

    >>> suggest("cet", WORDS)
    ['cat', 'bat', 'car']
    >>> suggest("dat", WORDS)
    ['bat', 'cat', 'car']
    >>> suggest("cat", WORDS, n=1)
    ['cat']
    >>> suggest("cat", [])
    []
    """
    scored = []
    for w in words:
        scored.append((levenshtein(word, w), w))
    scored.sort()
    return [w for _, w in scored[:n]]


# ANSWER: with the sort of tuples in python it will order by distance and, on same distances, by alphabetical value of the word.
# In this case we can have the output sorted with those 2 critiria. If we change that it will be a problem with the tests, as
# the expected oreder follows also the alphabetical one but most important with this implementation we've a predictable output,
# even for same distances, that we can't have otherwise