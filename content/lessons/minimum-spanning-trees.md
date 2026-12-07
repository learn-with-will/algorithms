---
slug: minimum-spanning-trees
title: "Minimum spanning trees"
topic: spanning-trees
kind: task
summary: "Linking every branch with the least cable is a minimum spanning tree. Kruskal's algorithm takes the cheapest cables first and skips any that would close a loop."
goal: "Explain spanning trees and the cut property, and find a minimum spanning tree with Kruskal's algorithm using sorting and union-find, in O(E log E)."
requires: [union-find, sorting-in-python]
aliases: [minimum-spanning-tree-properties, kruskals-algorithm-with-union-find]
tags: [graphs, minimum-spanning-tree, kruskal, greedy]
related: [union-find, prims-algorithm, greedy-algorithms]
---
## Why you need it

> **Key idea:** to connect **everything** as cheaply as possible, buy just enough links and no loops.

The café's five branches need a private network so the tills can share orders. Cable between some
pairs of branches can be laid, each at a known cost, and any branch must be able to reach any other,
directly or through others. Buying every cable wastes money, and a loop always contains a cable you
could drop. The cheapest set of cables that links everything is a **minimum spanning tree**, and
Kruskal's algorithm finds it with a sort and a union-find.

## Spanning trees

> **Key idea:** a **spanning tree** reaches every vertex with **V − 1 edges** and no cycle.

A **spanning tree** of a connected graph is a set of its edges that links every vertex and has no
cycle. Linking V vertices takes at least V − 1 edges, and any more than that closes a cycle, so every
spanning tree has exactly V − 1 edges: 4 cables for 5 branches. A graph has many spanning trees. A
**minimum spanning tree** (MST) is one with the smallest total weight.

```python
# branches.py
type Cable = tuple[int, str, str]  # (cost in hundreds of euros, branch, branch)

BRANCHES = ["harbour", "market", "park", "station", "campus"]
CABLES: list[Cable] = [
    (4, "harbour", "market"), (6, "harbour", "park"), (9, "harbour", "campus"),
    (3, "market", "park"), (7, "market", "station"), (5, "park", "station"),
    (8, "park", "campus"), (2, "station", "campus"),
]
```

## The cut property

> **Key idea:** split the vertices into two sides; the **cheapest edge across** the split is always safe to take.

Why can a simple rule find the cheapest network? Split the branches into any two groups, say
{harbour, market} and the rest. The network must use at least one cable crossing between the
groups. Take an MST that doesn't use the cheapest crossing cable: add that cable, and it closes a
loop which crosses the split somewhere else, at a cable that costs at least as much. Drop that one,
and the tree is no dearer. So **the cheapest cable across any split belongs to some minimum spanning
tree**. This is the **cut property**, and both algorithms in this chapter rely on it.

## Kruskal's algorithm

> **Key idea:** go through the edges **cheapest first**; take each one unless its ends are **already linked**.

Kruskal's algorithm (Joseph Kruskal, 1956) sorts the cables by cost and considers them in that order.
A cable whose two branches aren't yet linked joins two separate groups. It's the cheapest cable
across the split between those groups, so the cut property says it's safe to take. A cable whose
branches are already linked would close a loop, so it's skipped. Union-find (lesson 18.1) answers
"already linked?" in effectively O(1):

```python
# kruskal.py
from branches import Cable
from union_find import UnionFind


def kruskal(branches: list[str], cables: list[Cable]) -> list[Cable]:
    """Cheapest cables first, skipping any that would close a loop."""
    linked = UnionFind(branches)
    chosen = []
    for cable in sorted(cables):
        cost, a, b = cable
        if linked.union(a, b):  # False: a and b were already linked
            chosen.append(cable)
    return chosen
```

```python
>>> from branches import BRANCHES, CABLES
>>> from kruskal import kruskal
>>> network = kruskal(BRANCHES, CABLES)
>>> network
[(2, 'station', 'campus'), (3, 'market', 'park'), (4, 'harbour', 'market'), (5, 'park', 'station')]
>>> sum(cost for cost, _, _ in network)
14
```

![Kruskal's choices on the branch network](images/branch-mst.svg)

The harbour–park cable (6) is the first one skipped: by then, harbour → market → park already links
them. Every cable after it is skipped too, because all five branches are already one group.

Sorting the cables costs O(E log E), and the union-find work is almost O(E), so Kruskal's algorithm
is **O(E log E)**. It's a **greedy** algorithm: it takes the best-looking choice at each step and
never reconsiders. Chapter 19 looks at when that's safe.

## Try it

The harbour–campus cable (cost 9) turns out to be already laid, so it's free. Write
`kruskal_with(branches, cables, existing)`, which treats the `existing` cables as linked before
starting and returns only the cables that still need to be bought.

Check your work: `kruskal_with(BRANCHES, CABLES, [(9, "harbour", "campus")])` buys station–campus,
market–park and harbour–market, for a total of 9.

## Common mistakes

- **Taking a cheap cable that closes a loop.** Every cable must join two separate groups.
- **Stopping at the first cable that's skipped.** Later cables may still join new groups; you can
  stop only when V − 1 have been taken.
- **Running it on a graph that isn't connected.** You get a spanning **forest**, one tree per
  connected part, with fewer than V − 1 edges.
- **Confusing it with shortest paths.** An MST makes the whole network cheap, not each route
  (lesson 18.3).

## Recap

- A spanning tree links all V vertices with V − 1 edges and no cycle.
- A minimum spanning tree has the smallest total weight.
- The cut property: the cheapest edge across any split belongs to some MST.
- Kruskal's algorithm takes edges cheapest first, skipping any whose ends union-find says are linked.
- It runs in O(E log E), mostly the sort.

**You now know how to link everything for the least cost.** Next, lesson 18.3 grows the same
network from a single branch with Prim's algorithm.
