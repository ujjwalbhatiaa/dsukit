"""dsukit: disjoint-set union (union-find) in pure Python, with a small CLI.

Path compression plus union by size. Items can be any hashable value and are
added on first use. The CLI reads an edge list (two items per line) and
prints the connected components.
"""
import sys


class DisjointSet:
    def __init__(self, items=()):
        self._parent = {}
        self._size = {}
        self._count = 0
        for item in items:
            self.add(item)

    def add(self, item):
        """Add item as its own set. Return True if it was new."""
        if item in self._parent:
            return False
        self._parent[item] = item
        self._size[item] = 1
        self._count += 1
        return True

    def find(self, item):
        """Return the representative of item's set. Raises KeyError if unknown."""
        root = item
        while self._parent[root] != root:
            root = self._parent[root]
        while self._parent[item] != root:
            self._parent[item], item = root, self._parent[item]
        return root

    def union(self, a, b):
        """Merge the sets of a and b. Return True if they were separate."""
        self.add(a)
        self.add(b)
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self._size[ra] < self._size[rb]:
            ra, rb = rb, ra
        self._parent[rb] = ra
        self._size[ra] += self._size[rb]
        self._count -= 1
        return True

    def connected(self, a, b):
        if a not in self._parent or b not in self._parent:
            return False
        return self.find(a) == self.find(b)

    def size_of(self, item):
        return self._size[self.find(item)]

    def __len__(self):
        """Number of disjoint sets."""
        return self._count

    def groups(self):
        """Return a list of sorted lists, ordered by their first item."""
        out = {}
        for item in self._parent:
            out.setdefault(self.find(item), []).append(item)
        return sorted((sorted(g) for g in out.values()), key=lambda g: g[0])


def components(edges):
    ds = DisjointSet()
    for a, b in edges:
        ds.union(a, b)
    return ds.groups()


def main(argv):
    if len(argv) != 2:
        print("usage: python dsukit.py EDGELIST", file=sys.stderr)
        return 1
    edges = []
    try:
        with open(argv[1]) as fh:
            for n, line in enumerate(fh, 1):
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                parts = line.split()
                if len(parts) == 1:
                    edges.append((parts[0], parts[0]))
                elif len(parts) == 2:
                    edges.append((parts[0], parts[1]))
                else:
                    print("line %d: expected 1 or 2 items" % n, file=sys.stderr)
                    return 1
    except OSError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    groups = components(edges)
    for g in groups:
        print(" ".join(g))
    print("%d component(s)" % len(groups))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
