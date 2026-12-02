"""A dict comprehension.

Run the tests:

    python3 -m doctest 02-dictionaries-ngram-prediction/E03_invert_dict.py

No output means every test passed.

QUESTION: the last doctest below loses a pair. Why? Write your answer in
the comment at the bottom.
"""


def invert_dict(d):
    """Return a new dict with every key-value pair the other way round.

    Use a dict comprehension: {new_key: new_value for k, v in d.items()}.

    >>> invert_dict({"a": 1, "dog": 3, "giraffe": 7})
    {1: 'a', 3: 'dog', 7: 'giraffe'}
    >>> invert_dict({})
    {}

    Inverting twice gets you back where you started:

    >>> invert_dict(invert_dict({"a": 1}))
    {'a': 1}

    But not always:

    >>> invert_dict({"a": 1, "b": 1})
    {1: 'b'}
    """
    return {value: key for key, value in d.items()}


# ANSWER: in the last example the value is the same for the 2 entries,
# once the first key value is inverted we're adding again another value
# to the same key, this cause an over write on the original value.
# As result we have only the last value