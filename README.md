# Programming and Tools for AI — Practice

Personal practice repository for the University of Galway module **Programming and Tools for AI**.
It is a place to work through the weekly Python exercises and get comfortable with the
language and its core data structures — nothing here is a library or an application.

## Layout

One folder per week. Each week contains the lecture slides, the exercise stubs, the
published solutions, and a self-check script:

```
W01/
├── lec01.pdf            # lecture slides
├── selfcheck.py         # runs the week's exercises and reports what passes
├── W01/                 # exercises to solve (stubs + doctests)
└── W01_Solutions/       # reference solutions
```

## Weeks

| Week | Topic |
| ---- | ----- |
| W00 | Setup check — run the given file and confirm the toolchain works |
| W01 | Loops, strings, lists — Newton's method, slicing, palindromes, hailstones, Caesar ciphers, GCD |
| W02 | Dictionaries — inverting, merging, tallies, grouping, plus Aaronson's oracle and n-gram prediction |
| W03 | Nested structures & recursion — a bill of materials: flattening, recursive sums, paths, JSON I/O |
| W04 | Hash tables — building `SimpleDict` from scratch: bucket indexing, hashability, collisions, deletion |

Later weeks (graphs, dynamic programming) are already listed in the self-check manifest and
will appear as the module goes on.

## Working on an exercise

Each exercise file is a stub with a docstring and doctests describing the expected behaviour.
Fill in the function body, then run its doctests:

```bash
python -m doctest W01/W01/E02_first_last.py   # silence means everything passed
```

Some files are given code meant to be read or run rather than written:

```bash
python W02/W02/E01_oracle.py --n-gram 5
```

## Checking a whole week

`selfcheck.py` imports every file for a week, verifies the required functions exist, and
runs their doctests:

```bash
python W04/selfcheck.py W04                      # the whole week
python W04/selfcheck.py W04/E02_bucket_index.py  # a single exercise
```

An incomplete week is fine — the script just reports what currently passes.

## Requirements

Python 3 with the standard library only. No third-party packages, no virtualenv needed.
