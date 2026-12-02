"""Keep your keypresses, so you can experiment on them later.

Run the tests:

    python3 -m doctest 02-dictionaries-ngram-prediction/E08_save_history.py

No output means every test passed.

The reference program saved the *model* (the n-gram counts). This saves the *data* (what
you actually typed), which is more useful: from the data you can rebuild any
model you like, but from a model you cannot get the data back.

One line per session, so playing again adds to the file rather than replacing
it. E09_ngram_sweep.py reads what this writes.

Note each test below cleans up its own file at the end. Doctests run in
alphabetical order by function name, not the order they appear in the file, so
no test may depend on another having run first.
"""

from pathlib import Path

DATA = Path(__file__).parent / "data"


def history_path(player_id):
    """Return the file this player's sessions are saved in.

    >>> history_path("12345678").name
    'history_12345678.txt'

    It sits next to this source file, not next to wherever you ran python:

    >>> history_path("12345678").parent.name
    'data'
    """
    return  DATA / f"history_{player_id}.txt"


def save_history(history, player_id):
    """Append one session to this player's file, as a single line.

    Use mode "a", not "w": a second session must not delete the first.

    >>> save_history("fdfd", "testA")
    >>> save_history("ddff", "testA")
    >>> print(open(history_path("testA")).read(), end="")
    fdfd
    ddff
    >>> history_path("testA").unlink()
    """
    with open(history_path(player_id), "a") as f:
        f.write(f"{history}\n")


def load_histories(player_id):
    """Return this player's sessions, oldest first, as a list of strings.

    Each line of the file is one session. Strip the newline off the end.

    >>> save_history("fdfd", "testB")
    >>> save_history("ddff", "testB")
    >>> load_histories("testB")
    ['fdfd', 'ddff']
    >>> history_path("testB").unlink()

    A player who has never played has no file, and so no sessions. That is
    not an error:

    >>> load_histories("nobody_at_all")
    []
    """
    path = history_path(player_id)
    if not path.exists():
        return []
    with open(path) as f:
        return [line.strip() for line in f]


def total_keys(player_id):
    """How many keypresses this player has contributed, over all sessions.

    >>> save_history("fdfd", "testC")
    >>> save_history("ddffdd", "testC")
    >>> total_keys("testC")
    10
    >>> history_path("testC").unlink()

    >>> total_keys("nobody_at_all")
    0
    """
    sum = 0
    for session in load_histories(player_id):
        sum += len(session)
    return sum
