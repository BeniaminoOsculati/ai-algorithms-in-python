# AI Algorithms in Python — from scratch

Hands-on practice implementing the building blocks of AI and data-driven programs in plain
Python: search, dynamic programming, hash tables, n-gram prediction, vectorised similarity,
and a full nearest-neighbour classification experiment.

The goal is to understand *how* things work by building them by hand first (a dictionary, a
graph search, an edit-distance table), and only then reach for the library version (`dict`,
`heapq`, NumPy, pandas, scikit-learn) and compare the two.

Every function is documented and tested with doctests, so each file shows how it is used.

## Projects

| # | Project | What's inside |
| - | ------- | ------------- |
| 01 | [Python fundamentals](01-python-fundamentals/) | Newton's method for square and cube roots, Euclid's GCD, hailstone (Collatz) sequences, a Caesar cipher and a brute-force cracker that scores candidate decryptions |
| 02 | [Dictionaries & n-gram prediction](02-dictionaries-ngram-prediction/) | Aaronson's oracle, a small n-gram model that learns to predict your "random" keypresses; tallies, grouping, persisting history and a sweep over which `n` predicts best |
| 03 | [Recursion & nested data](03-recursion-nested-data/) | A bill of materials as a tree: recursive sums, flattening, counting parts, building paths, a hand-written `map` (eager and lazy) and JSON round-tripping |
| 04 | [Hash tables](04-hash-tables/) | `SimpleDict`, a dictionary built from scratch: bucket indexing, hashability, finding collisions, deletion, and timing an O(1) `in` against a list-based baseline |
| 05 | [Graph search](05-graph-search/) | A classic river-crossing puzzle and a road map: BFS, reachability, hop distances, Dijkstra's shortest path, and search over an infinite implicit graph |
| 06 | [Dynamic programming](06-dynamic-programming/) | Levenshtein edit distance with traceback (full table and one-row versions), dynamic time warping, Hamming distance, bottom-up Fibonacci, and a spelling suggester |
| 07 | [NumPy image similarity](07-numpy-image-similarity/) | Comparing photos via colour histograms: vectorisation, broadcasting, boolean masks, pairwise-distance heatmaps, and grayscale conversion with matrix products |
| 08 | [ML experiments](08-ml-experiments/) | Predicting penguin sex from body measurements with a hand-written k-NN classifier against scikit-learn baselines, with cross-validation and a factorial design over features, scaling, metric and *k* |

Projects 01–06 use only the standard library. 07 and 08 use the scientific Python stack.

## Getting started

```bash
git clone <this-repo>
cd <this-repo>

# only needed for projects 07 and 08
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Run every test, or only one project:

```bash
python run_tests.py
python run_tests.py 05-graph-search
```

Or a single file (silence means every doctest passed):

```bash
cd 06-dynamic-programming
python -m doctest E05_spell.py
```

Some files are programs you can run as well:

```bash
python 02-dictionaries-ngram-prediction/E01_oracle.py --n-gram 5   # try to out-guess the oracle
python 05-graph-search/E01_river.py --route Galway Roundstone      # shortest route on the map
python 07-numpy-image-similarity/prep_data.py                      # download the photo set first
python 08-ml-experiments/E01_penguins.py                           # run the full experiment
```

## Layout

Each project folder is self-contained. Files are numbered roughly in order of difficulty:
`E01_*` is usually the core program, and later files build on it or explore a variation.
Small datasets live in each project's `data/` folder. The photo set for project 07 is
downloaded on demand.

## Acknowledgements

Several projects start from provided starter code and exercise specifications (marked
`Given:` in the source). The implementations are my own. Datasets: the Palmer Penguins data
(Gorman, Williams & Fraser, 2014) and the Kodak Lossless True Color Image Suite.
