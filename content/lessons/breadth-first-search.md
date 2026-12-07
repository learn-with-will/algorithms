---
slug: breadth-first-search
title: "Breadth-first search"
topic: graph-basics
kind: task
summary: "Breadth-first search explores a graph in rings with a queue: 1 street away, then 2, and so on. It finds the fewest-streets route to every place in O(V + E)."
goal: "Search a graph level by level with a deque, find the fewest-edges route to every reachable vertex, and rebuild a route from parent links."
requires: [graphs, queues]
aliases: [breadth-first-search-bfs, unweighted-shortest-paths-with-bfs]
tags: [graphs, bfs, queues, shortest-paths]
related: [depth-first-search, dijkstras-algorithm, trees]
---
## Why you need it

> **Key idea:** to find the **fewest streets** to every customer, explore outwards in **rings**.

A new rider wants the route to each customer with the fewest turns, so the fewest streets. You
could try every route, but routes multiply fast. **Breadth-first search** (BFS) explores the map in
rings: first every place one street from the café, then every place two streets away, and so on.
The first time it reaches a place, it has found a route with the fewest streets, and the whole map
takes O(V + E).

## Level by level

> **Key idea:** a **queue** makes sure every place at distance d is handled before any at distance d + 1.

BFS keeps a queue of places to explore (lesson 5.2). It takes the place at the front, looks at its
neighbours, and adds any it hasn't seen before to the back. Places one street away go in first, so
they come out first; the places they discover are two streets away and wait behind them. It's the
same idea as walking a tree in level order (lesson 13.1), with one addition: a graph has cycles, so
BFS must remember which places it has already seen.

![BFS from the café, level by level](images/bfs-levels.svg)

## BFS in Python

> **Key idea:** record each place's **parent**, the place it was first reached from; that doubles as the "seen" set.

```python
# bfs.py
from collections import deque

from delivery_map import Graph


def bfs(graph: Graph, start: str) -> dict[str, str | None]:
    """Visit places level by level; return each reached place's parent on a fewest-streets route."""
    parent: dict[str, str | None] = {start: None}
    queue = deque([start])
    while queue:
        place = queue.popleft()
        for neighbour in graph[place]:
            if neighbour not in parent:  # first time seen: one street further than place
                parent[neighbour] = place
                queue.append(neighbour)
    return parent
```

Each place enters the queue once, and each street is looked at once from each end, so BFS takes
**O(V + E)** time. A place is marked as seen when it joins the queue, not when it leaves; otherwise
it could join the queue twice.

## Rebuilding the route

> **Key idea:** follow **parent links** back from the goal to the start, then reverse.

The parent links form a tree rooted at the café: each place points one step back towards it.
Following them from any place gives the route backwards:

```python
# bfs.py (continued)


def route(parent: dict[str, str | None], goal: str) -> list[str]:
    """Follow parent links back from goal to the start, then reverse."""
    path: list[str] = []
    place: str | None = goal
    while place is not None:
        path.append(place)
        place = parent[place]
    return path[::-1]
```

```python
>>> from bfs import bfs, route
>>> from delivery_map import STREETS, build
>>> parent = bfs(build(STREETS), "cafe")
>>> route(parent, "eli")
['cafe', 'ana', 'cai', 'eli']
>>> {place: len(route(parent, place)) - 1 for place in parent}
{'cafe': 0, 'ana': 1, 'ben': 1, 'cai': 2, 'dee': 2, 'eli': 3}
>>> "gus" in parent
False
```

Gus never appears: no street links his side of the river to the café, so BFS also tells you what
**can't** be reached.

## Fewest streets isn't fastest

> **Key idea:** BFS ignores the **weights**; it counts edges, not minutes.

BFS sends the rider to ana straight down the 7-minute street, because that's one street. Going
café → ben → ana takes two streets but only 2 + 3 = 5 minutes. On a graph where every edge costs
the same, fewest edges is cheapest, and BFS is the right tool. With weights, you need Dijkstra's
algorithm (lesson 17.1), which is BFS with a priority queue in place of the plain queue.

## Try it

Write `distances(graph, start)`, which returns a dict from each reachable place to its number of
streets from `start`. Do it in the BFS loop itself, setting a neighbour's distance to its parent's
plus one, rather than rebuilding every route.

Check your work: `distances(city, "cafe")["eli"]` is 3, `distances(city, "eli")["ben"]` is 2, and
`"hal" in distances(city, "cafe")` is `False`.

## Common mistakes

- **Marking places as seen when they leave the queue.** A place can then be added several times.
- **Using a list with `pop(0)` as the queue.** Each `pop(0)` is O(n); use `deque.popleft()`.
- **Expecting BFS to find the fastest route.** It finds the fewest edges; weights need Dijkstra.
- **Forgetting unreachable places.** They're simply missing from the result; check before you use
  one.

## Recap

- BFS explores a graph level by level, using a queue.
- The first time it reaches a place, it has found a route with the fewest edges.
- Parent links record how each place was reached and rebuild any route backwards.
- It takes O(V + E) and also shows which places can't be reached.
- It counts edges, not weights; for weighted graphs, use Dijkstra's algorithm.

**You now know how to find routes with the fewest streets.** Next, lesson 16.3 explores the map the
other way: as deep as possible first.
