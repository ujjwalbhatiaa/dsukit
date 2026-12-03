# dsukit

Disjoint-set union (union-find) in pure Python, with a small command-line tool. No dependencies.

## Use

```python
from dsukit import DisjointSet

ds = DisjointSet()
ds.union("a", "b")
ds.union("b", "c")
ds.connected("a", "c")   # True
len(ds)                  # number of sets
ds.groups()              # [['a', 'b', 'c']]
```

Command line: give it a file with one edge per line (two items separated by a space; `#` starts a comment).

```
python dsukit.py edges.txt
```

## How it works

- `find` walks to the root and then compresses the path.
- `union` attaches the smaller set under the larger one (union by size).
- Items are added the first time they appear.
- Unknown items raise `KeyError` from `find`; `connected` returns False for them.

## Test

```
python -m unittest test_dsukit
```
