---
slug: bellman-ford
title: "Bellman–Ford"
topic: shortest-path-algorithms
kind: task
summary: "One negative edge and Dijkstra gives wrong costs. Bellman–Ford relaxes every edge V − 1 times, O(VE), and a round that still improves reveals a negative cycle."
goal: "Explain why Dijkstra fails on negative edges, find cheapest paths with Bellman–Ford in O(VE), and detect a negative cycle."
requires: [dijkstras-algorithm]
aliases: [why-dijkstra-fails-on-negative-weights, bellman-ford-algorithm, negative-cycle-detection]
tags: [graphs, shortest-paths, bellman-ford, negative-weights]
related: [dijkstras-algorithm, dynamic-programming, topological-sort]
---
## Why you need it

> **Key idea:** costs aren't always positive; one **negative** edge breaks Dijkstra's key promise.

Minutes can't be negative, but money can. The café now tracks what each delivery leg **costs**:
the rider's pay for that leg. One leg, from ben's street to ana's, passes a partner bakery that pays
the café €4 to carry its bread, so that leg costs −4. Legs are one way now (the bakery pays only for
that direction), so the map is a directed graph. Dijkstra's algorithm gives a wrong answer here;
**Bellman–Ford** gives the right one, and even spots costs that could fall forever.

## Dijkstra goes wrong

> **Key idea:** Dijkstra **finishes** a place before it has seen the negative edge that would make it cheaper.

![A directed graph with one negative leg](images/negative-edge.svg)

```python
>>> from dijkstra import dijkstra
>>> legs = {"cafe": {"ana": 2, "ben": 5}, "ben": {"ana": -4}, "ana": {"cai": 3}, "cai": {}}
>>> dijkstra(legs, "cafe")[0]
{'cafe': 0, 'ana': 2, 'ben': 5, 'cai': 5}
```

Trace it. Dijkstra pops the café (0) and records ana at 2 and ben at 5. It pops ana at 2 and marks
it **done**, recording cai at 5. Then it pops ben at 5 and sees the −4 leg: ana could cost 1, but ana
is already done, so the leg is ignored. The true cheapest costs are ana 1 (café → ben → ana) and
cai 4. Dijkstra's promise, "the smallest cost in the heap can't get smaller", relied on every edge
being 0 or more.

## Relax everything, again and again

> **Key idea:** relax **every** edge in a round; after **V − 1** rounds, every cheapest cost is right.

Bellman–Ford (Richard Bellman and Lester Ford, 1950s) doesn't pick a clever order. Each round, it
relaxes every edge in the graph. After round 1, every place whose cheapest path has 1 edge has its
right cost; after round 2, every place whose cheapest path has 2 edges; and so on. A cheapest path
never visits a place twice, so it has at most V − 1 edges, and V − 1 rounds are enough:

```python
# bellman_ford.py
import math

type Edge = tuple[str, str, int]  # (from, to, cost), one way only


def bellman_ford(places: list[str], edges: list[Edge], start: str) -> dict[str, float]:
    """Cheapest cost from start to every place; works with negative edges."""
    cost = {place: math.inf for place in places}
    cost[start] = 0
    for _ in range(len(places) - 1):  # a cheapest path uses at most V - 1 edges
        changed = False
        for a, b, w in edges:
            if cost[a] + w < cost[b]:
                cost[b] = cost[a] + w
                changed = True
        if not changed:
            break  # nothing improved: every cost is final
    for a, b, w in edges:
        if cost[a] + w < cost[b]:
            raise ValueError("negative cycle: costs can fall forever")
    return cost
```

`math.inf` stands for "not reached yet": `math.inf + w` is still infinite, so unreached places
can't spread fake costs. That's why the costs are `float`s.

```python
>>> from bellman_ford import bellman_ford
>>> legs = [("cafe", "ana", 2), ("cafe", "ben", 5), ("ben", "ana", -4), ("ana", "cai", 3)]
>>> bellman_ford(["cafe", "ana", "ben", "cai", "gus"], legs, "cafe")
{'cafe': 0, 'ana': 1, 'ben': 5, 'cai': 4, 'gus': inf}
```

Each round looks at all E edges, and there are at most V − 1 rounds: **O(V × E)**, much slower than
Dijkstra's O((V + E) log V). The early stop helps a lot in practice, but use Bellman–Ford only when
some edges really are negative.

## Negative cycles

> **Key idea:** if a **V-th** round can still improve a cost, some cycle has a negative total.

Suppose the leg from ana back to ben costs 2. Then ben → ana → ben costs −4 + 2 = −2, and going round
again makes every cost on it lower, forever. There is no cheapest path at all. After V − 1 rounds,
correct costs can't improve, so one more pass over the edges finds out: if anything still improves,
there's a **negative cycle**:

```python
>>> from bellman_ford import bellman_ford
>>> legs = [("cafe", "ana", 2), ("cafe", "ben", 5), ("ben", "ana", -4), ("ana", "cai", 3), ("ana", "ben", 2)]
>>> bellman_ford(["cafe", "ana", "ben", "cai"], legs, "cafe")
Traceback (most recent call last):
  ...
ValueError: negative cycle: costs can fall forever
```

That's the classic use beyond routing: in currency exchange, a negative cycle in the (logarithmic)
rates means a round of trades that ends with more money than it started with.

## Try it

Add parent tracking to `bellman_ford()`: record where each improved cost came from, and return both
the costs and the parents. Then rebuild the cheapest route to cai with lesson 16.2's `route()`.

Check your work: the route to cai is `['cafe', 'ben', 'ana', 'cai']`, costing 4, even though it uses
one more leg than the route Dijkstra chose.

## Common mistakes

- **Using Dijkstra "because it's faster".** With a negative edge it returns wrong costs without any
  error.
- **Running fewer than V − 1 rounds.** A cheapest path with many edges may not have settled yet.
- **Skipping the final check.** A negative cycle then gives meaningless costs instead of an error.
- **Negative edges in an undirected graph.** An undirected edge of −4 is a negative cycle by itself:
  there and back costs −8.

## Recap

- Dijkstra finishes places too early when an edge is negative, and its answer is wrong.
- Bellman–Ford relaxes every edge in each of up to V − 1 rounds: O(VE).
- After round k, every place whose cheapest path has k edges has its right cost.
- If a further round still improves a cost, there's a negative cycle and no cheapest path.
- Use Dijkstra for non-negative weights; Bellman–Ford when some weights are negative.

**You now know how to find cheapest paths with negative costs, and chapter 17 is done.** Next,
lesson 18.1 answers "are these two branches already linked?" with union-find.
