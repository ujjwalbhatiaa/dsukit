import os
import tempfile
import unittest

import dsukit
from dsukit import DisjointSet


class DisjointSetTests(unittest.TestCase):
    def test_new_items_are_separate(self):
        ds = DisjointSet([1, 2, 3])
        self.assertEqual(len(ds), 3)
        self.assertFalse(ds.connected(1, 2))

    def test_union_merges(self):
        ds = DisjointSet()
        self.assertTrue(ds.union("a", "b"))
        self.assertFalse(ds.union("b", "a"))
        self.assertTrue(ds.connected("a", "b"))
        self.assertEqual(len(ds), 1)

    def test_transitive(self):
        ds = DisjointSet()
        ds.union(1, 2)
        ds.union(3, 4)
        ds.union(2, 3)
        self.assertTrue(ds.connected(1, 4))
        self.assertEqual(ds.size_of(1), 4)

    def test_unknown_item(self):
        ds = DisjointSet([1])
        self.assertFalse(ds.connected(1, 99))
        with self.assertRaises(KeyError):
            ds.find(99)

    def test_add_twice(self):
        ds = DisjointSet()
        self.assertTrue(ds.add(1))
        self.assertFalse(ds.add(1))
        self.assertEqual(len(ds), 1)

    def test_groups_sorted(self):
        ds = DisjointSet()
        ds.union(5, 6)
        ds.union(1, 2)
        ds.add(9)
        self.assertEqual(ds.groups(), [[1, 2], [5, 6], [9]])

    def test_long_chain(self):
        ds = DisjointSet()
        for i in range(2000):
            ds.union(i, i + 1)
        self.assertEqual(len(ds), 1)
        self.assertTrue(ds.connected(0, 2000))

    def test_components_helper(self):
        self.assertEqual(
            dsukit.components([("a", "b"), ("c", "d"), ("b", "e")]),
            [["a", "b", "e"], ["c", "d"]],
        )

    def test_cli(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "edges.txt")
            with open(p, "w") as fh:
                fh.write("# graph\na b\nc d\nb e\nz\n")
            self.assertEqual(dsukit.main(["dsukit.py", p]), 0)
            self.assertEqual(dsukit.main(["dsukit.py", os.path.join(d, "none")]), 1)


if __name__ == "__main__":
    unittest.main()
