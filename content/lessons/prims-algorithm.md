---
slug: prims-algorithm
title: "Prim's algorithm"
topic: spanning-trees
kind: task
summary: "Prim's algorithm grows one tree, always adding the cheapest edge to a new vertex. Compare it with Kruskal, and see why an MST isn't a shortest-path tree."
goal: "Find a minimum spanning tree with Prim's algorithm and a heap, choose between Kruskal and Prim, and tell a minimum spanning tree from a shortest-path tree."
requires: [minimum-spanning-trees, priority-queues, dijkstras-algorithm]
aliases: [prims-algorithm-vertex-expansion, kruskal-vs-prim-comparison, mst-vs-shortest-paths-differences]
tags: [graphs, minimum-spanning-tree, prim, heaps, greedy]
related: [minimum-spanning-trees, dijkstras-algorithm, greedy-algorithms]
---
## Why you need it

> **Key idea:** Prim's algorithm builds the same cheapest network by **growing one tree** outward.

Kruskal's algorithm (lesson 18.2) builds the network in scattered pieces that merge at the end. Say
the installers start at the harbour branch and want every new cable to plug into a branch that's
already online. Prim's algorithm works that way, and it needs only a heap, not union-find.

## Growing one tree

> **Key idea:** repeatedly add the **cheapest edge** that leaves the tree for a **new vertex**.

Prim's algorithm (Robert Prim, 1957; found earlier by Vojtěch Jarník in 1930) starts with one
branch in the tree. At each step it looks at every cable with one end in the tree and one end
outside, takes the cheapest, and brings the outside branch in. That cable is the cheapest across the
split between "in the tree" and "not yet", so the cut property from lesson 18.2 says it's safe.

A heap (lesson 12.3) keeps the candidate cables in cost order. When a branch joins, its cables go on
the heap. A cable popped later may lead to a branch that joined in the meantime; it's skipped, much
like the stale entries Dijkstra's algorithm skips:

```python
# prim.py
import heapq
from branches import Cable


def prim(branches: list[str], cables: list[Cable], start: str) -> list[Cable]:
    """Grow one tree from start, always adding the cheapest cable that reaches a new branch."""
    nearby: dict[str, list[Cable]] = {branch: [] for branch in branches}
    for cost, a, b in cables:
        nearby[a].append((cost, a, b))
        nearby[b].append((cost, b, a))
    in_tree = {start}
    heap = list(nearby[start])
    heapq.heapify(heap)
    chosen = []
    while heap and len(in_tree) < len(branches):
        cost, a, b = heapq.heappop(heap)
        if b in in_tree:
            continue  # both ends already in the tree
        in_tree.add(b)
        chosen.append((cost, a, b))
        for cable in nearby[b]:
            if cable[2] not in in_tree:
                heapq.heappush(heap, cable)
    return chosen
```

```python
>>> from branches import BRANCHES, CABLES
>>> from prim import prim
>>> network = prim(BRANCHES, CABLES, "harbour")
>>> network
[(4, 'harbour', 'market'), (3, 'market', 'park'), (5, 'park', 'station'), (2, 'station', 'campus')]
>>> sum(cost for cost, _, _ in network)
14
```

The same four cables as Kruskal's algorithm, in a different order: from the harbour, the tree grows
to market, park, station, then campus. Every cable goes on the heap at most twice, once from each
end, so Prim's algorithm runs in **O(E log V)** with a binary heap.

## Kruskal or Prim?

> **Key idea:** both find a minimum spanning tree; pick by **how the graph is stored**.

| | Kruskal | Prim |
|---|---|---|
| Builds | many pieces that merge | one tree that grows |
| Needs | sorted edge list + union-find | adjacency list + heap |
| Time | O(E log E) | O(E log V) |
| Good when | edges come as a list | the graph is an adjacency list, or dense |

O(log E) and O(log V) are the same class, since E is at most V², so log E is at most 2 log V. In
practice, use whichever fits the data you already have. When several cables cost the same, the two
can pick different trees, but the totals always match.

## Not a shortest-path tree

> **Key idea:** a minimum spanning tree minimises the **total** cost; a shortest-path tree minimises **each route** from one start.

Dijkstra's algorithm (lesson 17.1) also grows a tree from one start, and the code looks alike. The
goal is different. Dijkstra adds the vertex with the smallest **distance from the start**; Prim adds
the one with the cheapest **single cable** to the tree.

![Shortest-path tree from the harbour](images/branch-shortest-paths.svg)

From the harbour, the shortest-path tree uses the cables harbour–market (4), harbour–park (6),
market–station (7) and harbour–campus (9), for 26 in total. The minimum spanning tree costs only 14,
but in it the route from the harbour to the campus runs harbour → market → park → station → campus,
for 4 + 3 + 5 + 2 = 14, where the direct cable costs 9. Pick the tree for the question you're asked:
"cheapest network to build" is an MST, "fastest route from here" is shortest paths.

## Try it

Write `join_order(branches, cables, start)`, which uses `prim` and returns the branches in the order
they join the tree, starting with `start`.

Check your work: `join_order(BRANCHES, CABLES, "station")` returns
`['station', 'campus', 'park', 'market', 'harbour']`.

## Common mistakes

- **Not skipping cables to branches already in the tree.** You'd add a cable that closes a loop.
- **Using Prim to answer route questions.** The MST route between two branches can be much longer
  than the shortest path.
- **Expecting one MST when costs tie.** Several trees can share the minimum total; Kruskal and Prim
  may return different ones.
- **Running it on a graph that isn't connected.** Prim's algorithm only reaches the start's
  connected part.

## Recap

- Prim's algorithm grows one tree, always adding the cheapest edge to a new vertex.
- A heap holds the candidate edges; edges to vertices already in the tree are skipped.
- It runs in O(E log V); Kruskal's runs in O(E log E), which is the same class.
- Choose Kruskal for edge lists, Prim for adjacency lists.
- An MST minimises total cost; a shortest-path tree minimises each route from the start.

**You now know two ways to build the cheapest network, and when not to use one.** Next, chapter 19
looks at greedy algorithms in general: when taking the best-looking step works, and when it fails.
