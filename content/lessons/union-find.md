---
slug: union-find
title: "Union-find"
topic: spanning-trees
kind: task
summary: "Union-find keeps track of which items are linked into groups. With union by size and path compression, each operation takes nearly constant time."
goal: "Track groups with find and union, make them fast with union by size and path compression, and use union-find to spot a cycle."
requires: [depth-first-search, trees]
aliases: [disjoint-set-union-find-structure, union-by-rank-and-size, find-with-path-compression, inverse-ackermann-complexity, cycle-detection-with-union-find]
tags: [union-find, disjoint-sets, graphs, cycles]
related: [minimum-spanning-trees, depth-first-search, prims-algorithm]
---
## Why you need it

> **Key idea:** the question **"are these two already linked?"** comes up again and again while links are being added.

The café is wiring its five branches into one network, one cable at a time. Before paying for each
cable, the owner asks: are these two branches already connected, through cables laid earlier? A DFS
(lesson 16.3) answers that, but it costs O(V + E) each time, and the question is asked after every
cable. **Union-find** answers it in nearly constant time while links keep being added. Lesson 18.2
needs exactly that.

## Groups as trees

> **Key idea:** each group is a **tree**; its **root** names the group. Two items are linked if they have the **same root**.

Union-find (also called a **disjoint-set** structure) keeps items in groups that never overlap. Each
item points to a **parent** in its group, and the item at the top, pointing to itself, is the group's
**root**, its representative. Two operations do all the work:

- **find(x)** follows parents up to the root. Two items are in the same group exactly when `find`
  gives the same root.
- **union(a, b)** merges two groups by making one root point to the other.

At the start, every branch is its own group of one. Laying a cable between a and b is
`union(a, b)`.

## The two tricks

> **Key idea:** **union by size** keeps trees short; **path compression** flattens them as you search.

Without care, the trees can grow into long chains, and `find` becomes O(n). Two small changes stop
that:

- **Union by size.** Hang the smaller group's root under the larger group's root. An item's depth
  grows only when its group at least doubles, so no tree gets deeper than log₂ n.
- **Path compression.** After `find` has walked up to the root, point every item it passed straight
  at the root. The next `find` from any of them takes one step.

![Path compression](images/path-compression.svg)

```python
# union_find.py
class UnionFind:
    """Groups of items that are linked, with union by size and path compression."""

    def __init__(self, items: list[str]) -> None:
        self.parent = {item: item for item in items}  # each item starts as its own group
        self.size = {item: 1 for item in items}

    def find(self, item: str) -> str:
        """The representative (root) of item's group."""
        root = item
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[item] != root:  # path compression: point straight at the root
            self.parent[item], item = root, self.parent[item]
        return root
```

`union` links the root of the smaller group under the root of the bigger one:

```python
# union_find.py (continued)
    def union(self, a: str, b: str) -> bool:
        """Merge the groups of a and b; False if they were already one group."""
        root_a, root_b = self.find(a), self.find(b)
        if root_a == root_b:
            return False
        if self.size[root_a] < self.size[root_b]:  # union by size: small under big
            root_a, root_b = root_b, root_a
        self.parent[root_b] = root_a
        self.size[root_a] += self.size[root_b]
        return True
```

The second loop in `find` walks the path again. Each step points the current item at the root and
moves on to its old parent, both in one assignment.

## How fast it is

> **Key idea:** with both tricks, each operation costs **O(α(n))**, which is **at most 4** for any real input.

Here is the same structure without either trick, always hanging a's root under b's, raced against
the real one. Linking 5,000 shops in a line builds the worst chain for the naive version:

```python
# naive.py
class NaiveUnionFind:
    """The same idea without either trick."""

    def __init__(self, items: list[str]) -> None:
        self.parent = {item: item for item in items}

    def find(self, item: str) -> str:
        while self.parent[item] != item:
            item = self.parent[item]
        return item

    def union(self, a: str, b: str) -> bool:
        root_a, root_b = self.find(a), self.find(b)
        if root_a == root_b:
            return False
        self.parent[root_a] = root_b  # always hang a's group under b's
        return True
```

```python
# uf_race.py
import time

from naive import NaiveUnionFind
from union_find import UnionFind

items = [f"shop{i}" for i in range(5_000)]
for kind in (NaiveUnionFind, UnionFind):
    groups = kind(items)
    start = time.perf_counter()
    for a, b in zip(items, items[1:]):  # link shop0-shop1, shop1-shop2, ...
        groups.union(a, b)
    for item in items:
        groups.find(item)
    print(f"{kind.__name__:>14}: {time.perf_counter() - start:.3f} s")
```

`python uf_race.py` prints something like:

```text
NaiveUnionFind: 0.371 s
     UnionFind: 0.002 s
```

The naive version builds a chain 5,000 long, and every `find` from near the bottom walks most of
it: O(n²) in total. With both tricks, a sequence of m operations on n items costs O(m α(n)), where
α is the **inverse Ackermann function**. It grows so slowly that α(n) is at most 4 for any n that
could ever fit in a computer, so in practice each operation is constant time.

## Spotting a cycle

> **Key idea:** if `union(a, b)` finds a and b **already** in one group, the new link closes a **cycle**.

```python
>>> from union_find import UnionFind
>>> groups = UnionFind(["harbour", "market", "park"])
>>> groups.union("harbour", "market"), groups.union("market", "park")
(True, True)
>>> groups.union("harbour", "park")  # harbour and park are already linked
False
>>> groups.find("park") == groups.find("harbour")
True
```

Linking harbour to park would add a second route between them, a cycle. Lesson 18.2 skips exactly
those cables. Unlike DFS's cycle check, this works while edges are still arriving, one at a time.

## Try it

Add a `groups()` method to `UnionFind` that returns how many separate groups there are, kept up to
date in O(1): start with one group per item and subtract one on every successful `union`.

Check your work: on the five branches with no cables, `groups()` is 5. After
`union("harbour", "market")`, `union("market", "park")` and `union("harbour", "park")`, it is 3.

## Common mistakes

- **Comparing items instead of roots.** Two items are linked when their `find` results match.
- **Setting `parent[a] = b` directly.** If a isn't a root, that cuts a and everything under it
  out of its old group; always link root to root.
- **Leaving out the tricks.** Without them, a chain makes each `find` O(n).
- **Expecting to split groups.** Union-find can only merge; removing a link means rebuilding.

## Recap

- Union-find keeps items in non-overlapping groups, each a tree whose root names it.
- `find` follows parents to the root; `union` links one root under the other.
- Union by size keeps trees at most log₂ n deep; path compression flattens them further.
- Together they make each operation O(α(n)), effectively constant.
- `union` returning `False` means the new link would close a cycle.

**You now know how to track groups as links are added.** Next, lesson 18.2 uses union-find to wire
the branches with the least cable.
